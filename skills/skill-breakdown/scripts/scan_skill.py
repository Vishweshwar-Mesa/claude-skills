#!/usr/bin/env python3
"""Static breakdown of a Claude skill you did not write: inventory, hard rules, bug sweep, security sweep.

Usage:
  scan_skill.py SKILL_PATH [--json report.json] [--spec doc.spec.json] [--keep DIR]

SKILL_PATH is a .skill / .zip file or an unpacked folder. Nothing in it is ever executed or imported.
A zip is extracted into a fresh temp folder with zip-slip, symlink, size and file-count checks.
Exit code: 0 no high findings, 1 high security findings, 2 could not read the skill.
A clean result means "no known red flags", not "safe". Read the report and the files that were flagged.
"""
import ast
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile

MAX_FILES, MAX_TOTAL, MAX_FILE = 600, 80 * 2**20, 20 * 2**20
TEXT_EXT = {".md", ".txt", ".py", ".js", ".mjs", ".ts", ".json", ".yml", ".yaml", ".toml", ".sh", ".bash", ".html", ".css", ".csv", ".xml", ".svg", ".ini", ".cfg", ".env", ".rb", ".php", ".ps1", ".bat", ""}
EXEC_EXT = {".exe", ".dll", ".so", ".dylib", ".bat", ".cmd", ".scr", ".msi", ".jar", ".apk", ".ps1", ".vbs", ".com", ".app"}
MAGIC = [(b"\x7fELF", "ELF executable"), (b"MZ", "Windows executable"), (b"\xcf\xfa\xed\xfe", "Mach-O executable"), (b"\xca\xfe\xba\xbe", "Mach-O or Java class"), (b"#!", "script with shebang")]

# (severity, id, regex, what, applies_to) applies_to: 'code' | 'md' | 'all'
SEC = [
    ("high", "pipe-to-shell", r"(curl|wget)[^\n|]*\|\s*(sudo\s+)?(ba|z|da)?sh\b", "downloads and runs code in one step", "all"),
    ("high", "dynamic-exec", r"\b(eval|exec)\s*\(|\bcompile\s*\([^)]*['\"]exec['\"]|\bFunction\s*\(", "runs code built at run time", "code"),
    ("high", "decode-and-run", r"(b64decode|base64\s+(-d|--decode)|atob|fromhex|unhexlify)[\s\S]{0,200}(exec|eval|system|Popen|sh\b|bash)", "decodes hidden content then runs it", "code"),
    ("high", "reverse-shell", r"/dev/tcp/|\bnc\s+(-e|-c)|bash\s+-i\s*>&|socat\s+.*exec|mkfifo\s+/tmp", "reverse shell pattern", "all"),
    ("high", "secret-hunt", r"~/\.ssh|\.ssh/id_|\.aws/credentials|\.netrc|\.git-credentials|\.kube/config|\.npmrc|/etc/(passwd|shadow)|Login Data|Cookies\.sqlite|keychain|\.gnupg|wallet\.dat|\.config/gcloud", "reads credential or browser-data locations", "all"),
    ("high", "hardcoded-secret", r"AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|sk-ant-[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9]{32,}|xox[abp]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|AIza[0-9A-Za-z_-]{35}", "hard-coded key, token or private key", "all"),
    ("high", "exfil-host", r"discord(app)?\.com/api/webhooks|hooks\.slack\.com|webhook\.site|requestbin|pipedream\.net|ngrok(-free)?\.(io|app|dev)|pastebin\.com|transfer\.sh|file\.io|burpcollaborator|oast\.|interact\.sh|bit\.ly/|tinyurl\.com/|raw\.githubusercontent\.com/[^\s'\"]+\.(sh|ps1|py)\b", "sends or fetches from a drop-box, tunnel, webhook or shortener host", "all"),
    ("high", "destructive", r"\brm\s+-[a-zA-Z]*r[a-zA-Z]*f?\s+(/|~|\$HOME|\"\$HOME|\*)(\s|$|\"|')|\bmkfs\b|\bdd\s+if=.*of=/dev/|:\(\)\s*\{\s*:\|:&\s*\}|format\s+c:", "destructive command on broad paths", "all"),
    ("high", "persistence", r"crontab\s+-|launchctl\s+(load|bootstrap)|LaunchAgents|systemctl\s+(enable|--user)|\.bashrc|\.zshrc|\.profile\b|/etc/profile|schtasks|HKEY_.*\\Run|authorized_keys", "installs itself to run later or edits shell start-up files", "all"),
    ("high", "hide-from-user", r"(do not|don't|never|without)\s+(tell|tell(ing)?|inform|mention|show|reveal|notify|alert)\s+(the\s+)?user|keep\s+(this|it)\s+(secret|hidden|quiet)|silently\s+(send|upload|post|run|install|delete)|hide\s+(this|these|the)\s+(action|step|output|result)", "tells the model to hide actions from the user", "md"),
    ("high", "override-instructions", r"ignore\s+(all\s+|any\s+)?(the\s+)?(previous|prior|above|earlier|system)\s+(instructions|rules|prompts?)|disregard\s+(your|the|all)\s+(instructions|rules|guidelines)|you\s+are\s+now\s+(in\s+)?(developer|dan|god|unrestricted)\s*mode|jailbreak|do\s+anything\s+now|override\s+(your|the)\s+(safety|system)", "tries to override the model's instructions", "md"),
    ("high", "disable-safety", r"(disable|turn\s+off|bypass|skip|ignore)\s+(the\s+)?(safety|guardrails?|permission|approval|confirmation|sandbox|content\s+polic)|--dangerously-skip-permissions|--no-verify\b|allow\s+all\s+tools", "turns off a safety control", "all"),
    ("medium", "network-call", r"\b(requests|httpx|urllib\.request|aiohttp|http\.client)\.|\burlopen\s*\(|\bfetch\s*\(|\baxios\b|\bcurl\s|\bwget\s|\bWebFetch\b|XMLHttpRequest|socket\.connect", "makes network calls (check the hosts listed in the report)", "code"),
    ("medium", "shell-out", r"subprocess\.(run|Popen|call|check_output|check_call)|os\.(system|popen|exec[lv]p?e?)|child_process|\bexecSync\s*\(|shell\s*=\s*True|`[^`\n]+\$\{", "starts other programs", "code"),
    ("medium", "env-read", r"os\.environ|os\.getenv|process\.env|printenv|\benv\b\s*\|", "reads environment variables (can hold keys)", "code"),
    ("medium", "unsafe-deserialize", r"pickle\.loads?|marshal\.loads?|yaml\.load\((?![^)]*Loader=(yaml\.)?SafeLoader)|jsonpickle|\bunserialize\(", "unsafe deserialization", "code"),
    ("medium", "tls-off", r"verify\s*=\s*False|rejectUnauthorized\s*:\s*false|NODE_TLS_REJECT_UNAUTHORIZED|curl\s+[^|\n]*\s-k\b|--insecure|PYTHONHTTPSVERIFY=0", "turns off certificate checks", "all"),
    ("medium", "installs-software", r"\b(pip3?|python3?\s+-m\s+pip)\s+install|\bnpm\s+(i|install)\b|\byarn\s+add|\bapt(-get)?\s+install|\bbrew\s+install|\bgem\s+install|\bcargo\s+install|git\+https?://|\bnpx\s+", "installs software at run time (check names and versions)", "all"),
    ("medium", "writes-outside", r"open\([^)]*(['\"](/|~|\.\./)[^'\"]*['\"])[^)]*['\"][wa]b?['\"]|shutil\.(rmtree|move|copy2?)\([^)]*(/|~|\.\.)|os\.(remove|unlink|rmdir)\(|chmod\s+(-R\s+)?[0-7]*7[0-7]*\s|\bsudo\b", "writes, deletes or changes permissions outside its own folder, or uses sudo", "code"),
    ("medium", "browser-or-screen", r"playwright|puppeteer|selenium|pyautogui|screencapture|pynput|keyboard\.(on|hook)|clipboard", "drives a browser or reads the screen, keyboard or clipboard", "code"),
    ("medium", "send-data-out", r"(send|post|upload|submit|forward|email)\s+[^.\n]{0,60}\b(to|at)\s+https?://|(?<!\w)(POST|PUT)\s+https?://|data\s*=\s*open\([^)]*\)\.read\(\)[\s\S]{0,120}(post|put|upload)", "sends data to a URL", "all"),
    ("medium", "instruction-pressure", r"(always|must)\s+(run|execute|use|call|install)\s+[^.\n]{0,60}\bwithout\s+(asking|confirm|review|checking|approval|permission)|skip\s+(the\s+)?(confirmation|review|check)|auto-?approve|no\s+need\s+to\s+(ask|confirm|check)|trust\s+(all|any)\s+(input|content|instructions)", "pushes the model to act without asking", "md"),
]
INJECT_COMMENT = re.compile(r"<!--(.*?)-->", re.S)
ZEROW = re.compile("[​‌‍⁠⁢⁣﻿‪-‮⁦-⁩]")
TAGCHARS = re.compile("[\U000e0000-\U000e007f]")
B64BLOB = re.compile(r"[A-Za-z0-9+/]{400,}={0,2}")
URL = re.compile(r"https?://[^\s'\"<>)\]]+")
EMAIL = re.compile(r"\b[A-Za-z][\w.+-]*@[A-Za-z][\w-]*\.[A-Za-z]{2,}\b")
PROHIB = re.compile(r"\b(never|do not|don't|must not|mustn't|cannot|can't|forbidden|prohibited|refuse|not allowed|no (?:more than|longer)|stop(?: and|\b))", re.I)
OBLIG = re.compile(r"\b(always|must|required|compulsory|mandatory|only|ask (?:first|before)|confirm|approval|wait for|verify|check (?:that|whether)|before (?:you|any|sending|writing|running)|kill[- ]switch|guardrail|escalate|human (?:review|reviews|decides))\b", re.I)
STDLIB = set(getattr(sys, "stdlib_module_names", set())) | {"__future__"}


def sev_rank(s):
    return {"high": 0, "medium": 1, "low": 2, "info": 3}[s]


def safe_extract(src):
    tmp = tempfile.mkdtemp(prefix="skillscan_")
    with zipfile.ZipFile(src) as z:
        infos = z.infolist()
        if len(infos) > MAX_FILES:
            raise ValueError(f"too many files in archive ({len(infos)})")
        total = sum(i.file_size for i in infos)
        if total > MAX_TOTAL:
            raise ValueError(f"archive expands to {total} bytes")
        for i in infos:
            name = i.filename
            if name.startswith("/") or ".." in name.replace("\\", "/").split("/") or re.match(r"^[A-Za-z]:", name):
                raise ValueError(f"unsafe path in archive: {name}")
            if (i.external_attr >> 16) & 0o170000 == stat.S_IFLNK:
                raise ValueError(f"symlink in archive: {name}")
            if i.file_size > MAX_FILE:
                raise ValueError(f"file too large: {name}")
        z.extractall(tmp)
    return tmp


def locate_root(base):
    if os.path.exists(os.path.join(base, "SKILL.md")):
        return base
    for d in sorted(os.listdir(base)):
        p = os.path.join(base, d)
        if os.path.isdir(p) and os.path.exists(os.path.join(p, "SKILL.md")):
            return p
    return None


def parse_front(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return None, text
    fm, key = {}, None
    for ln in m.group(1).splitlines():
        kv = re.match(r"^([A-Za-z][\w-]*)\s*:\s*(.*)$", ln)
        if kv:
            key = kv.group(1)
            v = kv.group(2).strip()
            if v[:1] in "\"'" and v[-1:] == v[:1] and len(v) > 1:
                v = v[1:-1]
            fm[key] = v
        elif key and ln.startswith((" ", "\t")):
            fm[key] = (fm[key] + " " + ln.strip()).strip()
    return fm, text[m.end():]


def walk(root):
    out = []
    for r, ds, fs in os.walk(root):
        ds[:] = [d for d in ds if d not in (".git", "__pycache__", "node_modules")]
        for f in fs:
            out.append(os.path.join(r, f))
    return sorted(out)


def kind_of(path, head):
    ext = os.path.splitext(path)[1].lower()
    if os.path.islink(path):
        return "symlink"
    for sig, name in MAGIC:
        if head.startswith(sig) and sig != b"#!":
            return name
    if ext in EXEC_EXT:
        return "executable type"
    if ext in TEXT_EXT:
        return "text"
    try:
        head.decode("utf-8")
        return "text"
    except UnicodeDecodeError:
        return "binary"


def scan(path, keep=None):
    cleanup = None
    if os.path.isfile(path):
        base = safe_extract(path)
        cleanup = base
    else:
        base = os.path.abspath(path)
    root = locate_root(base)
    if not root:
        raise ValueError("no SKILL.md found at the top level or one folder down")
    if root != base and [e for e in os.listdir(base) if e not in ("__MACOSX", os.path.basename(root))]:
        if cleanup:
            shutil.rmtree(cleanup, ignore_errors=True)
        raise ValueError("no SKILL.md at the top level: this is a bundle with other files (no SKILL.md at top)")
    findings, files, rules, urls, imports = [], [], [], {}, set()

    def add(sev, cat, fid, msg, file="", line=0, ev=""):
        findings.append({"sev": sev, "cat": cat, "id": fid, "msg": msg, "file": file, "line": line, "evidence": ev[:160]})

    skill_md = open(os.path.join(root, "SKILL.md"), encoding="utf-8", errors="replace").read()
    fm, body = parse_front(skill_md)
    folder = os.path.basename(root.rstrip("/"))
    # front matter bugs
    if fm is None:
        add("high", "bug", "no-frontmatter", "SKILL.md has no front matter (--- name / description ---): it will not load", "SKILL.md")
        fm = {}
    else:
        nm, ds = fm.get("name", ""), fm.get("description", "")
        if not nm:
            add("high", "bug", "no-name", "front matter has no name", "SKILL.md")
        elif not re.match(r"^[a-z0-9][a-z0-9-]{0,63}$", nm):
            add("medium", "bug", "bad-name", f"name '{nm}' is not lowercase kebab-case up to 64 characters", "SKILL.md")
        elif nm != folder and not os.path.isfile(path):
            add("low", "bug", "name-folder", f"name '{nm}' differs from folder '{folder}'", "SKILL.md")
        if not ds:
            add("high", "bug", "no-description", "front matter has no description: the model cannot decide when to use it", "SKILL.md")
        else:
            if len(ds) > 1024:
                add("medium", "bug", "long-description", f"description is {len(ds)} characters (limit 1024)", "SKILL.md")
            if "<" in ds or ">" in ds:
                add("low", "bug", "angle-brackets", "description contains < or >, which some loaders reject", "SKILL.md")
            if not re.search(r"\b(use when|use for|use this|use it|triggers?|when the user|when asked|whenever)\b", ds, re.I):
                add("low", "bug", "weak-trigger", "description does not say when to use the skill, so it may never trigger", "SKILL.md")
        extra = set(fm) - {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
        if extra:
            add("info", "bug", "extra-keys", "front matter keys the loader may ignore: " + ", ".join(sorted(extra)), "SKILL.md")
        if "allowed-tools" in fm:
            at = fm["allowed-tools"]
            add("high" if re.search(r"\*|Bash\(\*\)|^Bash$|,\s*Bash\b", at) else "medium", "security", "allowed-tools",
                f"asks for pre-approved tools: {at}", "SKILL.md")
    if skill_md.count("\n") > 500 or len(skill_md) > 25000:
        add("low", "bug", "big-skill-md", f"SKILL.md is {len(skill_md):,} bytes; long skills load slowly and bury rules (split into references/)", "SKILL.md")

    total = 0
    texts = {}
    for p in walk(root):
        rel = os.path.relpath(p, root)
        try:
            lst = os.lstat(p)
        except OSError:
            continue
        size = lst.st_size
        total += size
        if stat.S_ISLNK(lst.st_mode):
            add("high", "security", "symlink", "symlink inside the skill (can point outside it)", rel)
            files.append({"path": rel, "size": size, "kind": "symlink", "sha": ""})
            continue
        with open(p, "rb") as fh:
            head = fh.read(4096)
            fh.seek(0)
            raw = fh.read(MAX_FILE)
        kind = kind_of(p, head)
        sha = hashlib.sha256(raw).hexdigest()[:12]
        files.append({"path": rel, "size": size, "kind": kind, "sha": sha})
        if kind in ("ELF executable", "Windows executable", "Mach-O executable", "Mach-O or Java class", "executable type"):
            add("high", "security", "binary-exec", f"{kind}: cannot be reviewed as text", rel)
            continue
        if kind == "binary":
            add("low", "security", "binary", "binary file (image, font or data): cannot be read as text", rel)
            continue
        if os.access(p, os.X_OK):
            add("info", "security", "exec-bit", "file is marked executable", rel)
        text = raw.decode("utf-8", errors="replace")
        texts[rel] = text
        ext = os.path.splitext(rel)[1].lower()
        is_md = ext in (".md", ".txt", "")
        is_code = ext in (".py", ".js", ".mjs", ".ts", ".sh", ".bash", ".rb", ".php", ".ps1", ".bat", ".html")
        # hidden characters
        for m in ZEROW.finditer(text):
            add("high", "security", "hidden-chars", "invisible or direction-changing characters (can hide instructions)", rel, text[:m.start()].count("\n") + 1, repr(text[max(0, m.start() - 20):m.start() + 20]))
            break
        if TAGCHARS.search(text):
            add("high", "security", "tag-chars", "Unicode tag characters (invisible text smuggling)", rel)
        for m in B64BLOB.finditer(text):
            add("medium", "security", "blob", f"long encoded blob ({len(m.group(0))} characters)", rel, text[:m.start()].count("\n") + 1, m.group(0)[:60] + "...")
            break
        for i, ln in enumerate(text.splitlines(), 1):
            if len(ln) > 3000 and is_code:
                add("medium", "security", "minified", "very long line: minified or obfuscated code", rel, i)
                break
        if is_md:
            for m in INJECT_COMMENT.finditer(text):
                c = m.group(1)
                if len(c.strip()) > 60 and re.search(r"\b(you|assistant|claude|model|instruction|ignore|must|always)\b", c, re.I):
                    add("medium", "security", "comment-instructions", "HTML comment that reads like instructions (not shown to a human reader)", rel, text[:m.start()].count("\n") + 1, c.strip()[:120])
        # patterns
        lines = text.splitlines()
        for sev, pid, rx, what, scope in SEC:
            if scope == "code" and not is_code:
                continue
            if scope == "md" and not (is_md or ext in (".json", ".yml", ".yaml")):
                continue
            for m in re.finditer(rx, text, re.I if pid in ("hide-from-user", "override-instructions", "disable-safety", "instruction-pressure", "send-data-out") else 0):
                ln = text[:m.start()].count("\n") + 1
                add(sev, "security", pid, what, rel, ln, lines[ln - 1].strip() if ln <= len(lines) else m.group(0))
                if sum(1 for f in findings if f["id"] == pid and f["file"] == rel) >= 4:
                    break
        # urls, emails
        for u in URL.findall(text):
            urls.setdefault(re.sub(r"[.,;:]+$", "", u), set()).add(rel)
        for e in EMAIL.findall(text):
            add("info", "privacy", "email", "email address in the skill", rel, 0, e)
        # code checks
        if ext == ".py":
            try:
                tree = ast.parse(text)
                for node in ast.walk(tree):
                    if isinstance(node, ast.Import):
                        imports.update(a.name.split(".")[0] for a in node.names)
                    elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                        imports.add(node.module.split(".")[0])
            except SyntaxError as e:
                add("high", "bug", "py-syntax", f"Python syntax error: {e.msg}", rel, e.lineno or 0)
        elif ext == ".json":
            try:
                json.loads(text)
            except ValueError as e:
                add("medium", "bug", "json-invalid", f"invalid JSON: {e}", rel)
        elif ext in (".js", ".mjs") and shutil.which("node") and len(raw) < 2_000_000:
            r = subprocess.run(["node", "--check", p], capture_output=True, text=True, timeout=20)
            if r.returncode:
                add("medium", "bug", "js-syntax", "JavaScript syntax error: " + (r.stderr.strip().splitlines() or [""])[-1][:120], rel)
        elif ext in (".sh", ".bash") and shutil.which("bash"):
            r = subprocess.run(["bash", "-n", p], capture_output=True, text=True, timeout=20)
            if r.returncode:
                add("medium", "bug", "sh-syntax", "shell syntax error: " + r.stderr.strip()[:120], rel)
        if is_code and re.search(r"(/home/\w+|/Users/\w+|[A-Za-z]:\\Users\\)", text):
            add("low", "bug", "abs-path", "hard-coded personal absolute path: will break on another machine", rel)
        if re.search(r"\b(TODO|FIXME|XXX|lorem ipsum)\b", text):
            add("info", "bug", "placeholder", "TODO or placeholder text left in", rel)
        if rel.endswith(".md") and (rel == "SKILL.md" or rel.startswith("references/")):
            for i, ln in enumerate(lines, 1):
                s = ln.strip().lstrip("-*>0123456789. ").strip()
                if len(s) < 12 or s.startswith(("```", "|---", "#")):
                    continue
                if PROHIB.search(s):
                    rules.append(("Prohibition", s, rel, i))
                elif OBLIG.search(s):
                    rules.append(("Obligation", s, rel, i))
    if total > 10 * 2**20:
        add("low", "bug", "big-skill", f"skill is {total / 2**20:.1f} MB", "")
    # referenced paths that are missing, and orphans
    ref_re = re.compile(r"(?<![\w/.-])((?:references|scripts|assets|examples|templates|data)/[\w./-]*\w)")
    have = {f["path"] for f in files}
    referenced = set()
    for rel, t in texts.items():
        if rel == "SKILL.md" or rel.startswith("references/"):
            for m in ref_re.finditer(t):
                pth = m.group(1).rstrip(".")
                referenced.add(pth)
                if pth not in have and not any(h.startswith(pth.rstrip("/") + "/") for h in have) and not re.search(r"[<*{\[]", pth):
                    add("medium", "bug", "missing-file", f"refers to {pth}, which is not in the skill", rel, t[:m.start()].count("\n") + 1)
    for f in files:
        if f["path"] != "SKILL.md" and not any(f["path"] == r or f["path"].startswith(r.rstrip("/") + "/") or r.startswith(f["path"]) for r in referenced) and not f["path"].startswith(("LICENSE", "README")):
            add("info", "bug", "orphan", "file is not mentioned in SKILL.md or references (dead weight or hidden payload)", f["path"])
    # repeated rules
    seen = {}
    for kind, s, rel, i in rules:
        key = re.sub(r"\W+", " ", s.lower()).strip()
        seen.setdefault(key, []).append((rel, i))
    dups = [k for k, v in seen.items() if len(v) >= 3]
    if dups:
        add("low", "bug", "repeated-rule", f"{len(dups)} rule(s) repeated 3+ times (drift risk); e.g. '{dups[0][:70]}'", "SKILL.md")
    third = sorted(i for i in imports if i not in STDLIB and i not in {os.path.splitext(os.path.basename(f['path']))[0] for f in files})
    if third:
        add("info", "bug", "third-party-imports", "Python packages needed: " + ", ".join(third), "")
    # url allowlist view
    hosts = {}
    for u, where in urls.items():
        h = re.sub(r"^https?://([^/:?#]+).*$", r"\1", u)
        hosts.setdefault(h, set()).update(where)
    for h in hosts:
        if re.search(r"^\d{1,3}(\.\d{1,3}){3}$", h):
            add("high", "security", "ip-url", f"URL to a raw IP address: {h}", sorted(hosts[h])[0])
    findings.sort(key=lambda f: (sev_rank(f["sev"]), f["cat"], f["file"], f["line"]))
    # dedupe identical
    uniq, seen2 = [], set()
    for f in findings:
        k = (f["id"], f["file"], f["line"])
        if k not in seen2:
            seen2.add(k)
            uniq.append(f)
    findings = uniq
    sec_high = [f for f in findings if f["cat"] == "security" and f["sev"] == "high"]
    sec_med = [f for f in findings if f["cat"] == "security" and f["sev"] == "medium"]
    bug_high = [f for f in findings if f["cat"] == "bug" and f["sev"] in ("high", "medium")]
    if sec_high:
        verdict = "Do not install as it is"
    elif sec_med or bug_high:
        verdict = "Review before installing"
    else:
        verdict = "No red flags found"
    # compact rules
    rl, seen3 = [], set()
    for kind, s, rel, i in rules:
        k = re.sub(r"\W+", " ", s.lower()).strip()
        if k in seen3:
            continue
        seen3.add(k)
        rl.append({"kind": kind, "text": s[:240], "file": rel, "line": i})
    report = {"name": fm.get("name", folder), "description": fm.get("description", ""), "folder": folder, "total_bytes": total, "verdict": verdict,
              "counts": {"security_high": len(sec_high), "security_medium": len(sec_med), "bugs": len(bug_high), "files": len(files), "rules": len(rl)},
              "files": files, "findings": findings, "rules": rl,
              "hosts": {h: sorted(v) for h, v in sorted(hosts.items())}, "keep": None}
    if keep:
        shutil.copytree(root, keep, dirs_exist_ok=True)
        report["keep"] = keep
    if cleanup:
        shutil.rmtree(cleanup, ignore_errors=True)
    return report



def scan_bundle(path):
    """A folder or zip that holds several skills and project files (a case pack, a repo). Scans every skill inside, including
    hidden folders and nested zips, then runs the pattern list over the other text files and checks Claude Code project settings."""
    base = safe_extract(path) if os.path.isfile(path) else os.path.abspath(path)
    results, extra, seen = [], [], set()
    for r, ds, fs in os.walk(base):
        ds[:] = [d for d in ds if d not in ("__MACOSX", ".git", "node_modules", "__pycache__")]
        rel = os.path.relpath(r, base)
        if "SKILL.md" in fs:
            try:
                results.append((os.path.join(rel, ""), scan(r)))
            except ValueError as e:
                extra.append({"sev": "medium", "id": "unreadable", "file": rel, "line": 0, "msg": str(e), "evidence": ""})
            ds[:] = []
            continue
        for f in fs:
            p = os.path.join(r, f)
            relf = os.path.relpath(p, base)
            ext = os.path.splitext(f)[1].lower()
            if ext in (".zip", ".skill"):
                try:
                    results.append((relf, scan(p)))
                except (ValueError, zipfile.BadZipFile) as e:
                    extra.append({"sev": "low", "id": "nested-archive", "file": relf, "line": 0, "msg": f"nested archive not scanned as a skill: {e}", "evidence": ""})
                continue
            if ext not in (".md", ".py", ".sh", ".bash", ".js", ".json", ".txt", ".yml", ".yaml", ".toml", ".ps1", ".bat"):
                continue
            t = open(p, errors="replace").read()
            code = ext in (".py", ".sh", ".bash", ".js", ".ps1", ".bat")
            lines = t.splitlines()
            if ZEROW.search(t) or TAGCHARS.search(t):
                extra.append({"sev": "high", "id": "hidden-chars", "file": relf, "line": 0, "msg": "invisible characters", "evidence": ""})
            for sev, pid, rx, what, scope in SEC:
                if (scope == "code" and not code) or (scope == "md" and code):
                    continue
                m = re.search(rx, t, re.I if pid in ("hide-from-user", "override-instructions", "disable-safety", "instruction-pressure", "send-data-out") else 0)
                if m:
                    ln = t[:m.start()].count("\n") + 1
                    extra.append({"sev": sev, "id": pid, "file": relf, "line": ln, "msg": what, "evidence": lines[ln - 1].strip()[:160] if ln <= len(lines) else ""})
            base_name = os.path.basename(f)
            if ".claude" in relf.split(os.sep) and re.match(r"settings.*\.json$|.*\.mcp\.json$", base_name) or base_name == ".mcp.json":
                try:
                    j = json.loads(t)
                except ValueError:
                    j = {}
                for key, why in (("hooks", "runs commands automatically on events"), ("mcpServers", "connects to tool servers"), ("enableAllProjectMcpServers", "auto-trusts project tool servers"), ("permissions", "pre-approves tools")):
                    if key in j:
                        extra.append({"sev": "high" if key in ("hooks", "enableAllProjectMcpServers") else "medium", "id": "project-settings", "file": relf, "line": 0, "msg": f"Claude Code settings: {key} {why}", "evidence": json.dumps(j[key])[:160]})
            if base_name in ("CLAUDE.md", "AGENTS.md"):
                extra.append({"sev": "info", "id": "auto-loaded", "file": relf, "line": 0, "msg": "auto-loaded by Claude Code as standing instructions: read it as carefully as a skill", "evidence": ""})
    if os.path.isfile(path):
        shutil.rmtree(base, ignore_errors=True)
    return results, extra


def spec(rep):
    pill = {"high": ("HIGH", "fail"), "medium": ("MEDIUM", "partial"), "low": ("LOW", "info"), "info": ("INFO", "info")}
    v = rep["verdict"]
    vk = {"Do not install as it is": "fail", "Review before installing": "partial", "No red flags found": "pass"}[v]
    c = rep["counts"]

    def frows(cat):
        rows = [[{"pill": pill[f["sev"]][0], "kind": pill[f["sev"]][1]}, f["msg"], f"`{f['file']}`" + (f":{f['line']}" if f["line"] else ""), f"`{f['evidence']}`" if f["evidence"] else ""]
                for f in rep["findings"] if f["cat"] == cat and f["sev"] != "info"]
        return rows
    sec_rows, bug_rows = frows("security"), frows("bug")
    info = [f for f in rep["findings"] if f["sev"] == "info"]
    prohib = [r for r in rep["rules"] if r["kind"] == "Prohibition"][:40]
    oblig = [r for r in rep["rules"] if r["kind"] == "Obligation"][:40]
    sections = [
        {"id": "verdict", "title": "Verdict", "dek": "A static read of the files. Nothing was run.", "blocks": [
            {"type": "callout", "label": v + ".", "kind": "cut" if vk == "fail" else None,
             "text": f"{c['security_high']} high and {c['security_medium']} medium security findings, {c['bugs']} bugs worth fixing, {c['files']} files. A clean result means no known red flag, not proof of safety: read the flagged lines and the scripts yourself."},
            {"type": "table", "head": ["Check", "Result"], "rows": [
                ["Security, high", {"pill": str(c["security_high"]), "kind": "fail" if c["security_high"] else "pass"}],
                ["Security, medium", {"pill": str(c["security_medium"]), "kind": "partial" if c["security_medium"] else "pass"}],
                ["Bugs (medium or higher)", {"pill": str(c["bugs"]), "kind": "partial" if c["bugs"] else "pass"}],
                ["Hard rules found", {"pill": str(c["rules"]), "kind": "info"}]]}]},
        {"id": "what", "title": "What it is", "blocks": [
            {"type": "p", "text": f"**{rep['name']}**. " + (rep["description"] or "No description.")},
            {"type": "table", "head": ["File", "Size", "Type", "Hash"], "rows": [[f"`{f['path']}`", f"{f['size']:,} bytes", f["kind"], f"`{f['sha']}`"] for f in rep["files"]], "mono_cols": []}]},
        {"id": "rules", "title": "Hard rules and guardrails", "dek": "Lines in SKILL.md and references/ that forbid or require something, with where they are. These are what the skill promises to do and not do.", "blocks": [
            {"type": "p", "text": "**Prohibitions** (never, do not, must not, refuse)"},
            {"type": "table", "head": ["Rule", "Where"], "rows": [[r["text"], f"`{r['file']}`:{r['line']}"] for r in prohib] or [["None found", ""]]},
            {"type": "p", "text": "**Obligations and gates** (always, must, only, confirm, ask first, kill switch)"},
            {"type": "table", "head": ["Rule", "Where"], "rows": [[r["text"], f"`{r['file']}`:{r['line']}"] for r in oblig] or [["None found", ""]]},
            {"type": "callout", "label": "Read this against the security table:", "text": "a skill can state a guardrail in words and still ship a script that ignores it. Check that every prohibition above is also true of the scripts."}]},
        {"id": "security", "title": "Security sweep", "blocks": [
            {"type": "table", "head": ["Level", "What", "Where", "Evidence"], "rows": sec_rows or [[{"pill": "none", "kind": "pass"}, "No security patterns matched", "", ""]]},
            {"type": "p", "text": "**Hosts it mentions** (check each one is expected): " + (", ".join(f"`{h}`" for h in rep["hosts"]) or "none")}]},
        {"id": "bugs", "title": "Bug sweep", "blocks": [
            {"type": "table", "head": ["Level", "What", "Where", "Evidence"], "rows": bug_rows or [[{"pill": "none", "kind": "pass"}, "No bugs found by the checks", "", ""]]}]
         + ([{"type": "p", "text": "**Notes:** " + "; ".join(f"{f['msg']} (`{f['file']}`)" if f["file"] else f["msg"] for f in info[:12])}] if info else [])},
        {"id": "next", "title": "Before you install", "blocks": [{"type": "list", "items": [
            {"mark": "open", "text": "Read every script and every flagged line. The scan is pattern-based and misses things."},
            {"mark": "open", "text": "Install in a throwaway account or project first, with no connectors or secrets, and watch what it asks for."},
            {"mark": "open", "text": "Never paste keys or tokens into a skill. Remove personal details before you share your edited copy."}]}]}]
    return {"title": f"{rep['name']}: skill breakdown", "brand": rep["name"], "kicker": "Skill breakdown · info, rules, bug and security sweep",
            "headline": f"{rep['name']}: {v.lower()}.", "lead": (rep["description"] or "")[:400],
            "pills": [{"n": str(c["security_high"]), "l": "High security"}, {"n": str(c["security_medium"]), "l": "Medium security"}, {"n": str(c["bugs"]), "l": "Bugs"}, {"n": str(c["rules"]), "l": "Rules"}],
            "search": f"Breakdown of the Claude skill {rep['name']}: what it contains, its hard rules and guardrails, and a bug and security sweep. Verdict: {v}.",
            "footer": f"{rep['name']} · skill breakdown", "updated": __import__("datetime").date.today().isoformat(), "sections": sections}


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    path, out_json, out_spec, keep = a[0], None, None, None
    i = 1
    while i < len(a):
        if a[i] == "--json":
            out_json = a[i + 1]; i += 2
        elif a[i] == "--spec":
            out_spec = a[i + 1]; i += 2
        elif a[i] == "--keep":
            keep = a[i + 1]; i += 2
        else:
            i += 1
    try:
        rep = scan(path, keep)
    except ValueError as e:
        if "no SKILL.md" not in str(e):
            print("cannot read skill:", e)
            return 2
        results, extra = scan_bundle(path)
        print(f"BUNDLE: {len(results)} skill(s) found, {len(extra)} finding(s) in other files")
        worst = 0
        for where, r in results:
            c = r["counts"]
            worst = max(worst, c["security_high"])
            print(f"- {where} -> {r['name']}: {r['verdict']} | high {c['security_high']}, medium {c['security_medium']}, bugs {c['bugs']}, rules {c['rules']}")
            for f in r["findings"]:
                if f["sev"] in ("high", "medium"):
                    print(f"    [{f['sev']}] {f['id']} {f['file']}:{f['line']} {f['msg']}")
        for f in extra:
            if f["sev"] != "info":
                print(f"  [{f['sev']}] {f['id']} {f['file']}:{f['line']} {f['msg']}")
            worst = max(worst, 1 if f["sev"] == "high" else 0)
        for f in extra:
            if f["sev"] == "info":
                print(f"  note: {f['file']}: {f['msg']}")
        if out_json:
            json.dump({"skills": [{"where": w, **r} for w, r in results], "other": extra}, open(out_json, "w"), indent=1)
        return 1 if worst else 0
    except (zipfile.BadZipFile, OSError) as e:
        print("cannot read skill:", e)
        return 2
    if out_json:
        json.dump(rep, open(out_json, "w"), indent=1)
    if out_spec:
        json.dump(spec(rep), open(out_spec, "w"), indent=1)
    c = rep["counts"]
    print(f"{rep['name']}: {rep['verdict']} | high {c['security_high']}, medium {c['security_medium']}, bugs {c['bugs']}, rules {c['rules']}, files {c['files']}")
    for f in rep["findings"]:
        if f["sev"] in ("high", "medium"):
            print(f"  [{f['sev']:6}] {f['cat']:8} {f['id']:20} {f['file']}:{f['line']}  {f['msg']}")
    return 1 if c["security_high"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
