#!/usr/bin/env python3
"""Scan a repo or folder for leaked keys before every commit and push.

Usage: scan_secrets.py <dir> [--allow-placeholder-only]
Exit 0 = clean, 1 = findings (do NOT push), 2 = bad usage.

Flags real-looking secrets: Bearer tokens that are not the placeholder
<SANDBOX_KEY>, class keys of the form mesa-s1-..., api key / token / secret
assignments with long values, private key blocks, Telegram bot tokens,
AWS and Google-style keys, and committed .env files. Findings print file,
line and a masked preview, never the full value.
"""
import os
import re
import sys

SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", "dist", "build"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".ico", ".woff", ".woff2", ".mp3", ".mp4"}
PLACEHOLDER = re.compile(r"<[A-Z_ ]+>|YOUR_|REPLACE_ME|xxxx|\*{3,}|example", re.I)

PATTERNS = [
    ("Bearer token", re.compile(r"Bearer\s+(?!<)([A-Za-z0-9._\-]{12,})")),
    ("class key mesa-s1-", re.compile(r"mesa-s\d-[A-Za-z0-9]{6,}")),
    ("api key / token / secret assignment", re.compile(
        r"(?i)\b(api[_-]?key|apikey|secret|token|password|passwd|bolna[_-]?key)\b\s*[:=]\s*[\"']?([A-Za-z0-9._\-/+]{16,})")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("Telegram bot token", re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{30,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}\b")),
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}\b")),
    ("GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}\b")),
]


def mask(s):
    s = s.strip()
    return (s[:4] + "..." + s[-2:]) if len(s) > 10 else "***"


def scan_file(path, findings):
    try:
        with open(path, "r", errors="ignore") as f:
            for n, line in enumerate(f, 1):
                for name, pat in PATTERNS:
                    for m in pat.finditer(line):
                        val = m.group(m.lastindex) if m.lastindex else m.group(0)
                        if PLACEHOLDER.search(val) or re.search(r"<[A-Z_ ]+>", line[max(0, m.start() - 4):m.end() + 4]):
                            continue
                        findings.append((path, n, name, mask(val)))
    except OSError as e:
        print(f"skip {path}: {e}", file=sys.stderr)


def main():
    if len(sys.argv) < 2 or not os.path.isdir(sys.argv[1]):
        print(__doc__)
        sys.exit(2)
    root = sys.argv[1]
    findings = []
    for dp, dn, fn in os.walk(root):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            p = os.path.join(dp, f)
            if f == ".env" or (f.startswith(".env.") and f != ".env.example"):
                findings.append((p, 0, "committed env file", "(file)"))
                continue
            if os.path.splitext(f)[1].lower() in SKIP_EXT:
                continue
            scan_file(p, findings)
    gi = os.path.join(root, ".gitignore")
    if os.path.isdir(os.path.join(root, ".git")) or os.path.exists(gi):
        txt = open(gi).read() if os.path.exists(gi) else ""
        if not re.search(r"(?m)^\s*\.env\s*$", txt):
            findings.append((gi, 0, ".gitignore does not list .env", "(add a line: .env)"))
    if findings:
        print(f"FAIL: {len(findings)} finding(s). Do NOT commit or push.")
        for p, n, name, prev in findings:
            print(f"  {p}:{n}  {name}  [{prev}]")
        print("Fix: replace with a placeholder like <SANDBOX_KEY>, and rotate any key that was real.")
        sys.exit(1)
    print("OK: no secrets found. .env is ignored. Safe to commit.")


if __name__ == "__main__":
    main()
