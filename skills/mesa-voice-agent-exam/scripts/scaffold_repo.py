#!/usr/bin/env python3
"""Create the exam repo skeleton and (optionally) the GitHub repo.

Usage:
  scaffold_repo.py <dir> --name "<Agent name>" --domain "<A|B|C|D> <Hard|Medium>" [--company "<Co>"] [--publish <github-user>/<repo>]

Creates (never overwrites an existing file; update in place, then re-run is safe):
  README.md  AGENTS.md  CLAUDE.md  CHANGELOG.md  .gitignore  .env.example
  prompts/agent_prompt.md  tools/README.md  evals/eval_set.md  evals/test_log.md
  docs/ARCHITECTURE.md  docs/CONFIG.md  docs/ONE_PAGER.md  docs/PROJECT_CONTEXT.md
Then: git init (if needed), runs scan_secrets.py, commits. With --publish it runs
`gh repo create <user>/<repo> --public --source . --push` (needs `gh auth login` once;
the exam requires a PUBLIC repo). Without gh, it prints the manual commands.
It never writes a key. Files hold TODO markers where the pack's facts go; nothing is invented.
"""
import argparse
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def files(a):
    n, d, c = a.name, a.domain, a.company or "<Company from the pack>"
    return {
        "README.md": f"""# {n}: {c} voice agent ({d})
One line: TODO what the agent does end to end.

## Live agent
- Web-call link: TODO | Bolna agent ID: TODO
- The Bolna API key is submitted only in the exam form. No keys are in this repo.

## Architecture (components map)
TODO: insert docs/components_map.png and a 5-line explanation (caller, Bolna STT/VAD/endpointing, LLM, Sandbox API tools, notification, human transfer, monitoring).

## Prompt
See prompts/agent_prompt.md.

## Tools
TODO table: tool | method and path | when it fires | filler line | failure line | read or write. JSON in tools/ (key replaced by `Bearer <SANDBOX_KEY>`).

## Safety and limits
TODO: verification, clear-yes rule, no write retries, forbidden promise, transfer triggers, what is NOT covered.

## Test log
See evals/test_log.md. TODO pass rate, top failures and fixes.

## Metrics
TODO from Bolna Call History: latency median and worst, cost per call, cost per resolved call, human cost, saving.

## Setup (5 steps)
1. Create a Bolna agent from scratch. 2. Paste prompts/agent_prompt.md. 3. Add each tools/*.json and paste your own sandbox key. 4. Apply docs/CONFIG.md values. 5. Save, then run evals/eval_set.md in Chat and Web Call.
""",
        "AGENTS.md": "Before touching anything, read docs/PROJECT_CONTEXT.md and all of CHANGELOG.md. Update both on every change (what, why, how).\n\nRules: never put a key in any file (use <SANDBOX_KEY> placeholders); run `python3 scripts/scan_secrets.py .` (or the skill's copy) before every commit; commit and push after every change; edit existing files in place, never make a second copy; every line must add value.\n",
        "CLAUDE.md": "@AGENTS.md\n",
        "CHANGELOG.md": "# Changelog\n## TODO date (initial skeleton)\n- Created by scaffold_repo.py. Why: exam submission repo. How: skeleton with TODO markers.\n",
        ".gitignore": ".env\n.env.*\n!.env.example\nnode_modules/\n__pycache__/\n.DS_Store\n",
        ".env.example": "# Placeholders only. Real keys are pasted inside Bolna, and the Bolna API key only in the submission form.\nSANDBOX_KEY=<SANDBOX_KEY>\n",
        "prompts/agent_prompt.md": "# Agent prompt\nTODO: paste the full prompt from the build pack (Personality, Context, Instructions, Speaking rules, Slow or failed tools, Guardrails, Hangup).\n",
        "tools/README.md": "One JSON file per tool. In every file `api_token` is `Bearer <SANDBOX_KEY>`. The real key lives only inside Bolna.\n",
        "evals/eval_set.md": "# Eval set (fixed; rerun after every prompt or model change)\n| # | Scenario | Persona / noise | Caller says | Expected tool calls | Pass rule |\n|---|---|---|---|---|---|\n| 1 | TODO happy path | | | | |\n",
        "evals/test_log.md": "# Test log (honest results; keep failures and fixes)\n| # | Scenario | Result (PASS/FAIL) | Why (one line) | Fix and rerun |\n|---|---|---|---|---|\n| 1 | TODO | | | |\n\nPass rate: TODO\n",
        "docs/ARCHITECTURE.md": "# Architecture\nTODO: components map image, data flow per tool call, fallbacks (STT, LLM, TTS down), what changes at 10,000 calls a day.\n",
        "docs/CONFIG.md": "# Bolna configuration\nTODO: model, temperature, max tokens, voice, transcriber, endpointing, interrupt words, silence hangup, noise cancellation, voicemail detection, allowed hours, with the reason for any change from the class defaults.\n",
        "docs/ONE_PAGER.md": "# One page\nTODO: problem and buyer, what the agent does, numbers (latency median and worst, cost per call, cost per resolved call, human cost, saving; label examples), pilot rule, safety, limits, next fix.\n",
        "docs/PROJECT_CONTEXT.md": f"# Project context\nProject: {n} ({d}). Status: skeleton created. Session handoff: next TODOs are the prompt, tools, evals, metrics. Another Claude account can continue from this file and CHANGELOG.md.\n",
    }


def run(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dir")
    ap.add_argument("--name", required=True)
    ap.add_argument("--domain", required=True)
    ap.add_argument("--company")
    ap.add_argument("--publish", help="<github-user>/<repo> to create as a PUBLIC repo with gh")
    a = ap.parse_args()

    os.makedirs(a.dir, exist_ok=True)
    created, kept = [], []
    for rel, body in files(a).items():
        p = os.path.join(a.dir, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if os.path.exists(p):
            kept.append(rel)
            continue
        with open(p, "w") as f:
            f.write(body)
        created.append(rel)
    # ship the scanner with the repo so the check runs anywhere
    sp = os.path.join(a.dir, "scripts")
    os.makedirs(sp, exist_ok=True)
    dst = os.path.join(sp, "scan_secrets.py")
    if not os.path.exists(dst):
        shutil.copy(os.path.join(HERE, "scan_secrets.py"), dst)
        created.append("scripts/scan_secrets.py")
    print(f"created {len(created)} file(s), kept {len(kept)} existing (not overwritten)")
    for k in kept:
        print("  kept:", k)

    scan = run([sys.executable, dst, a.dir], None)
    print(scan.stdout.strip())
    if scan.returncode != 0:
        sys.exit("Secret scan failed: fix before any commit or push.")

    if not os.path.isdir(os.path.join(a.dir, ".git")):
        run(["git", "init", "-q", "-b", "main"], a.dir)
    run(["git", "add", "-A"], a.dir)
    c = run(["git", "-c", "user.name=exam", "-c", "user.email=exam@example.invalid", "commit", "-qm", "Initial skeleton"], a.dir)
    print("commit:", "done" if c.returncode == 0 else (c.stdout + c.stderr).strip() or "nothing new to commit")

    if a.publish:
        if shutil.which("gh"):
            r = run(["gh", "repo", "create", a.publish, "--public", "--source", ".", "--push"], a.dir)
            print((r.stdout + r.stderr).strip())
            if r.returncode != 0:
                print("gh failed. Run `gh auth login` once, then re-run with --publish, or use the manual commands below.")
        else:
            print("gh is not installed.")
    print("\nManual push (after creating an EMPTY PUBLIC repo on github.com):\n"
          f"  cd {a.dir} && git remote add origin https://github.com/<user>/<repo>.git && git push -u origin main\n"
          "Before every later push: python3 scripts/scan_secrets.py .")


if __name__ == "__main__":
    main()
