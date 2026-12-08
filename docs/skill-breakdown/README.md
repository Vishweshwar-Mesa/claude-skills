# skill-breakdown: skill doc

> Skill collection · skill · security and quality review

**This skill reads a Claude skill you did not write and tells you what it is, what it promises, what is broken and what looks dangerous, before you install it.**

Point it at a downloaded .skill, a zip or a folder. It unpacks the archive safely, never runs anything, lists every file, pulls out the hard rules and guardrails, sweeps for bugs and for risky patterns, and ends with a verdict and a doc page. It is a pattern-based static check: it cannot prove a skill is safe, and the doc says so.

**3** Files | **30+** Risk patterns | **0** Things run | **3** Verdicts

## Why this exists

A skill is instructions plus scripts that run with your access. Installing one is closer to installing a program than saving a document.

A downloaded skill can tell the model to hide actions from you, ship a script that reads your keys, or carry invisible text. Reading every file by hand is slow and people skip it. This skill does the first pass and points a human at the lines that matter.

| Job | Status | How |
|---|---|---|
| Unpack a skill without trusting it | built | Zip-slip, symlink, size, file-count and zip-bomb checks. Nothing is executed or imported. |
| List what is inside | built | Every file with size, type and a short hash. |
| Extract hard rules and guardrails | built | Lines in SKILL.md and references that forbid or require something, with file and line. |
| Bug sweep | built | Front matter, syntax, missing referenced files, orphans, repeated rules, personal paths. |
| Security sweep | built | Pattern list plus hidden Unicode, encoded blobs, binaries, broad tool permissions, and every host mentioned. |
| Prove a skill is safe | gap | Not possible from patterns. The report says a clean result means no known red flag. |
| Detect a payload fetched later | gap | A script that downloads its real code after install looks harmless today. Hosts are listed so a human can judge. |

## How it works

1. **Get the skill and never run it.**: A .skill or zip file, or a folder. The scanner extracts into a fresh temp folder and refuses unsafe paths, symlinks and oversized archives.
2. **Scan.**: `scripts/scan_skill.py` inventories the files, parses the front matter, checks syntax, matches the risk patterns, lists hosts and extracts the rules. It prints the verdict and writes JSON and a doc spec.
3. **Read what was flagged.**: Claude opens every flagged line and every script, and marks each finding as a real risk, expected for the skill's purpose, or a false positive.
4. **Check words against code.**: Each prohibition in the rules table must also be true of the scripts. A guardrail in prose that a script ignores is the worst finding.
5. **Verdict and page.**: Do not install as it is, Review before installing, or No red flags found (static check only). The page is rendered with build-documentation.

## Parts

| File | What it holds |
|---|---|
| `SKILL.md` | Ground rules, the eight steps, what the scan checks |
| `scripts/scan_skill.py` | The scanner. Standard library only. Exit 1 on high security findings, 2 if the skill cannot be read. |
| `references/risk-checklist.md` | How to judge each finding, expected versus suspicious, what no scan can see |

- **Static only**: It reads text. It does not run the skill, so behaviour that only appears at run time is invisible.
- **Pattern list, not a virus database**: It catches known risky patterns. A new trick or an unusual language gets through. Treat it as a checklist, not a guarantee.
- **Prompt injection is a judgement call**: It flags phrases such as ignore previous instructions or do not tell the user, plus invisible text. Subtle persuasion is for a human.
- **It flags itself**: The scanner holds the patterns it looks for, so scanning it reports many hits. That is expected.

## Tests, 2026-12-08

| Test | Result |
|---|---|
| Hostile fixture: pipe-to-shell, key theft, webhook exfiltration, persistence, hidden instructions, zero-width character, hard-coded key, syntax error, missing file, wildcard tool permission | pass |
| Fixture verdict is Do not install as it is, exit code 1 (13 high findings) | pass |
| Archive with a path that escapes the folder is refused, exit code 2 | pass |
| Four real skills scanned: no high findings. Two show medium findings that are expected (a script that starts another program, a page with a copy button) | pass |
| Scan found a real defect in the build-documentation skill: a file it referred to did not exist. Fixed | pass |
| Bundle mode: a real case pack (4 zipped skills, 4 more in a hidden .claude folder, AGENTS.md, CLAUDE.md, a grading script) scanned in one go: 8 skills clean, nothing hidden, no hosts. Found by testing: the first version missed the hidden folder and the project instruction files, now fixed | pass |
| Hostile bundle with a .claude settings file that runs a download on every tool use is flagged high | pass |
| Not tested: skills in other languages, very large skills, skills whose scripts fetch code at run time | unverified |

## Replicate this

A skill is replicated by installing its files, not by pasting a prompt. Everything needed is below, and the zip is the fastest route.

1. **Get the zip.**: Download `skill-breakdown.skill` from the file card in the chat where it was delivered, or from the repo if it was committed there. It is a zip with one folder, `skill-breakdown/`, holding `SKILL.md` and any reference files and scripts.
2. **Add it as a skill in your own Claude account.**: Skills are added in the app's Settings, in the Skills area (the menu wording differs between web, desktop and mobile). Do not attach it to a project as a file: that does not install it.
3. **Check it is listed and enabled.**: Open the skill list and look for `skill-breakdown`. If your organisation restricts skills, the upload may be blocked there.
4. **Test it with its trigger.**: Attach a downloaded skill and say "is this skill safe?". It should unpack it without running anything, show a verdict, the rules and the findings, and ask nothing.
5. **Edit the owner profile.**: Open the skill and change the personal lines (names, accounts, default stack) to yours before relying on it.

| File in the zip | Size |
|---|---|
| SKILL.md | 5,807 bytes |
| references/risk-checklist.md | 2,466 bytes |
| scripts/scan_skill.py | 34,714 bytes |

**All files, built into this page.** Download the zip, or open any file and copy it.

Files in `skill-breakdown.skill` (full text is in the HTML page and in `skills/skill-breakdown/` in the repo):

- `SKILL.md`
- `references/risk-checklist.md`
- `scripts/scan_skill.py`

**Fallback rebuild prompt** (paste into a fresh chat if neither the zip nor the files can be used):

```text
Create a Claude skill named "skill-breakdown" with the files listed above. Write SKILL.md exactly as in the blocks on this page (front matter name and description first), keep the folder structure, then package it as a .skill zip with one top folder and send it to me. Do not shorten any file. Tell me which lines hold personal names or accounts so I can edit them.
```

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
