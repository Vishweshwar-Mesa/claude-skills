#!/usr/bin/env python3
"""Make a shareable copy of a folder or file with the owner's personal details replaced by neutral placeholders.

Usage:
  scrub_pii.py SRC DST            copy SRC (file or folder) to DST, scrubbed (text files only; binaries are copied as is)
  scrub_pii.py --check PATH...    report any identifier still present (exit 1 if found)
  scrub_pii.py --text             read stdin, write scrubbed text to stdout

Edit RULES for the owner. Order matters: longest and most specific first. This is a safety net, not a guarantee:
always read the result once before sharing, and check names that are not in RULES (colleagues, clients, instructors).
"""
import os
import re
import shutil
import sys

# (regex, replacement). Edit these for each owner.
RULES = [
    (r"Jane Q\. Example", "the owner"),
    (r"Jane(?:'|\u2019|&rsquo;)s", "the owner's"),
    (r"Jane", "the owner"),
    (r"janedoe-github", "YOUR-GITHUB-USER"),
    (r"Professor Smith", "the instructor"),
    (r"\bhimself\b|\bherself\b", "themself"),
    (r"\bhis\b|\bher\b", "their"),
]
LEFTOVER = r"Jane|Example|janedoe|Smith|[A-Za-z][\w.+-]*@[A-Za-z][\w-]*\.[A-Za-z]{2,}"
TEXT_EXT = {".md", ".txt", ".json", ".py", ".js", ".html", ".css", ".csv", ".sh", ".yml", ".yaml", ".toml", ".svg", ""}


def scrub(s):
    for pat, rep in RULES:
        s = re.sub(pat, rep, s)
    # capitalise "the owner" at a sentence or line start
    s = re.sub(r"(^|[.!?]\s+|\n\s*[-*#>]*\s*|<(?:p|li|td|h\d|strong|span)[^>]*>)the owner", lambda m: m.group(1) + "The owner", s)
    return s


def is_text(path):
    return os.path.splitext(path)[1].lower() in TEXT_EXT


def copy(src, dst):
    if os.path.isdir(src):
        if os.path.exists(dst):
            shutil.rmtree(dst)
        for root, dirs, fs in os.walk(src):
            dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
            for f in fs:
                p = os.path.join(root, f)
                q = os.path.join(dst, os.path.relpath(p, src))
                os.makedirs(os.path.dirname(q), exist_ok=True)
                one(p, q)
    else:
        os.makedirs(os.path.dirname(os.path.abspath(dst)), exist_ok=True)
        one(src, dst)


def one(p, q):
    if is_text(p):
        try:
            open(q, "w").write(scrub(open(p).read()))
            return
        except UnicodeDecodeError:
            pass
    shutil.copy2(p, q)


def check(paths):
    bad = 0
    for base in paths:
        files = [base] if os.path.isfile(base) else [os.path.join(r, f) for r, _, fs in os.walk(base) for f in fs]
        for p in files:
            if not is_text(p) and not p.endswith(".skill"):
                continue
            try:
                t = open(p).read()
            except (UnicodeDecodeError, OSError):
                continue
            for m in re.finditer(LEFTOVER, t):
                bad += 1
                print(f"{p}: {t[max(0, m.start() - 30):m.end() + 30]!r}")
    print("clean" if not bad else f"{bad} leftover identifiers")
    return bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--check"]:
        sys.exit(1 if check(a[1:]) else 0)
    if a[:1] == ["--text"]:
        sys.stdout.write(scrub(sys.stdin.read()))
    elif len(a) == 2:
        copy(a[0], a[1])
    else:
        sys.exit(__doc__)
