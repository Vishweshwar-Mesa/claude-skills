# mesa-voice-agent-exam: skill doc

> Skill collection · skill · voice AI

**A skill that turns a Bolna voice-agent exam problem into a build pack, a tested prompt and a submission.**

Built for Mesa's MRS 4 AI Assessment (23 Dec 2026), where each student builds a Bolna voice agent for a business case that must work live. Paste the problem statement and it produces the plan, the agent prompt, tool JSON, evals and submission files. It also guides each Bolna screen and covers GitHub or Drive submission. It never invents endpoints or keys.

**6** Modes | **8** Pack parts (V0 to V8) | **4** Domains A to D | **2** Submission routes plus optional Claude Code

## Why this exists

The exam tests one thing: can you build a voice agent for a real business case that works live. Under a four-hour clock, vague instructions and a public repo, mistakes are cheap to make and costly to fix.

The score is out of 100 and is graded live. Hard is compulsory (pass 50%); Medium is only for students below 50% on Hard (pass 80%). The skill exists so the student spends the clock on testing and improving the agent, not on starting from a blank page.

| Job | Status |
|---|---|
| Reads the pasted problem statement and domain pack and builds the plan, prompt, tool JSON and eval set | built |
| Guides each Bolna tab and decides where case data goes (prompt, knowledge base, API tool, eval only) | built |
| Sets up accounts and links before the exam, with a first-time Bolna walkthrough | built |
| Submits through a GitHub repo (web upload or script) or a Drive folder | built |
| Keeps every key out of the repo and scans for leaks | built |
| Logs in, adds Bolna credit, sends the Telegram start message, pastes keys | not done by the skill |
| Guarantees latency or zero hallucination without live calls | not possible |

## How it works

The mode is picked from what the student pastes.

| Mode | When | What you get |
|---|---|---|
| Setup | Before the exam | Links, first-time Bolna walkthrough, exam-morning list |
| Guide | On any Bolna screen | For that tab: do, check, common mistake, then next |
| Rehearsal | Nothing from the exam yet | A practice build on a sample case, everything marked sample |
| Pre-pack | Statement pasted, pack not released | Brief, plan, prompt, eval set and tool JSON with placeholders, all marked SAMPLE |
| Full pack | Statement and domain pack with API contract | Complete pack with real paths and ids |
| Submit | At the end | GitHub (web upload or Claude Code) or a Drive folder |

1. **Ask once, deliver one step at a time, then verify.**: After reading the case the skill asks one short batch of case-specific questions with defaults. It then gives each prompt, tool or setting with what it is, why, and exactly where it goes, and when the student says done it checks the step with the Bolna connector or the browser.
2. **V0 Brief.**: Domain, level, buyer, caller, the one job to finish, and what the agent will not do.
3. **V1 Five pre-build decisions.**: Outcome, baseline, workflow redesign, measurement plan and kill criterion.
4. **V2 Nine checks.**: Kill switches, sizing and boundary checks adapted to voice, plus the one thing not to build.
5. **V3 Components map.**: Swim lanes: Caller, Bolna, LLM, Sandbox API, outside action, human, monitoring.
6. **V4 Bolna build sheet.**: Welcome message, prompt, settings and tools tab by tab, with a filler line and failure line per tool.
7. **V5 Evals and test log.**: At least 10 cases from the seed records, run honestly after every change.
8. **V6 Numbers and business note.**: Median and p95 latency, cost per call and per resolved call, saving against a human call.
9. **V7 and V8 Submission.**: README, eval set, one-pager and deck outline. The Claude Code prompt is optional.
10. **Improvement loop.**: After every test call: name the failure, tag it, change one thing, re-run the same eval row and then the full set, and log before and after.
11. **Score yourself against the rubric.**: A scorecard runs after your first full test call, at 1:15 PM and before you submit. Per rubric line it shows the evidence, the band (1, 3 or 5) and the fix. It never promises a score; the grader decides.

## Component map

One lane per actor. Every box matches a part of the skill.

| Actor | Role | Stage | What it does |
|---|---|---|---|
| Student | Builder | Trigger | Pastes statement, then the pack |
| Skill | Modes and rules | Input | Picks mode, applies never-ask and no-key rules |
| References | Rubric, domains, Bolna | Context | Rubric, nine checks, templates, screen guide |
| Pack builder | V0 to V6 | Processing | Brief, checks, map, prompt, tool JSON, evals |
| Scripts | Python helpers | AI | Map, repo scaffold, key scan, metrics |
| Student review | Human | Output | Tests in Bolna, improves, submits |

## What is in it

Plain files, no services.

| File | Bytes |
|---|---|
| SKILL.md | 22740 |
| references/bolna-config.md | 8810 |
| references/domains.md | 8246 |
| references/exam-day.md | 6454 |
| references/how-it-works.md | 3711 |
| references/nine-checks.md | 1809 |
| references/rubric-and-grader.md | 6724 |
| references/screen-guide.md | 5617 |
| references/setup-and-links.md | 3629 |
| references/templates.md | 9059 |
| references/worked-example-carefirst.md | 12314 |
| scripts/draw_components_map.py | 5594 |
| scripts/scaffold_repo.py | 7593 |
| scripts/scan_secrets.py | 3661 |
| scripts/voice_metrics.py | 4319 |

## What was tested

Honest status, checked on 22 Dec 2026.

| Check | Result |
|---|---|
| Secret scanner catches a planted key, a committed .env and a missing .gitignore line | pass |
| Repo scaffold creates 15 files, never overwrites edits, blocks on a planted key | pass |
| Map script draws the voice map with wrapped text | pass |
| Two fresh agents followed the skill on a telecom Hard case and a clinic Medium case with no pack: no questions, no invented endpoints, no keys | pass |
| Defects those tests found (missing pre-pack mode, unmarked guessed fields, owner-specific text) were fixed | done |
| Publishing the repo with the GitHub command line | not tested |
| Guide mode against live Bolna screens | not tested |
| Latency and hallucination in real Bolna calls | not tested |

> **Where it leaves off** The skill gives a strong first draft. Latency, hallucination and the Hindi endpointing only show up in live calls, so the student must test and improve in Bolna.

## Replicate this

A skill is replicated by installing its files.

1. **Get the zip.**: Download `mesa-voice-agent-exam.skill` from the Download button on the landing page or from `dist/` in the repo.
2. **Add it in your own Claude account.**: Open Settings, find the Skills area and upload the file. Menu wording differs between web, desktop and mobile. Check it appears in the skill list.
3. **Answer the first-run questions.**: Nothing in SKILL.md is edited by hand. On first use the skill asks for your name, GitHub username (or none), submission route and whether Claude Code or a terminal is available, once, with defaults. It never publishes to a GitHub account you have not named.
4. **Test it.**: Open a new chat and say: voice exam, what modes do you have? Then rehearse on the CareFirst practice case before exam day.
5. **Keep one chat for the exam.**: The Claude history link is a submission item.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-23
