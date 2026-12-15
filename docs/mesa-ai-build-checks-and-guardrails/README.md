# mesa-ai-build-checks-and-guardrails: skill doc

> Skill collection · skill · Mesa AI builds

**This skill makes every Mesa AI case or build work through the same nine checks, five pre-build steps and one components map before any code is written.**

When the owner says "build checks", "build guardrails" or "build requirements", or starts a Mesa AI case, the skill reads the live playbook doc first, then produces two separate documents and a first Claude Code prompt that already contains the project files and the GitHub sync rule. It follows the course mentor's rules from the Mesa AI course.

**4** Files | **9** Checks | **5** Pre-build steps | **2** Documents out

## Why this exists

Skipping the checks was the recurring failure: a build started without a brief, a map that did not match the app, no evals, no GitHub sync.

The outcome: every build starts from the same compulsory pack, so the map matches what was built, the kill-switch checks are honest, and any other Claude account can pick the project up. Course marks depend on the components map (20 points) and the viva asks why for every decision.

| Job | Status | How |
|---|---|---|
| Run the 9 checks, 5 pre-build steps and components map | built | Part A, compulsory and in order. A failed kill-switch check stops the build. |
| Make sense, not just pass | built | Checks, guardrails and evals must make sense for the case and be explainable. Never tune or weaken a test just to turn it green; report failures honestly with a reason. |
| Two context files first (company.md, icp.md) | built | Added 2026-12-10 from a class slide taught by the GTM Buildathon facilitator, not the mentor. Written before feature code; loaded by every AI prompt that writes outreach or scores leads; "not applicable" for internal tools. Scope assumed. |
| Architecture files (ARCHITECTURE.md, DATA_ARCHITECTURE.md, DATA_MODEL.md) | built | Added 2026-12-10 at the owner's request, not a mentor rule. Document 2 only. Mermaid diagrams for the system, data flow and ER model, written before feature code and checked against the code. |
| Default design file (DESIGN.md) | built | Added 2026-12-14 at the owner's request, not a mentor rule. Every build gets a design before feature code: direction, light and dark tokens with toggle, screens mapped to the components map, states, trust elements, accessibility, functional flow. Uses the design-inspiration skill when available. |
| Key security (SECURITY.md) | built | Added 2026-12-15 after keys leaked in earlier builds. Keys only in a git-ignored .env and host environment variables; .env created from .env.example with placeholders; least privilege; no secrets in the browser; safe testing; secret scan before every commit and in CI; leak response; key register. |
| Draw the components map as the answer-key PNG | built | `scripts/draw_components_map.py`, JSON in, PNG out. Added and tested 2026-12-08. |
| Cover guardrails, feedback loop, evals, cost, scraping, after launch | built | Part B, filled from the course mentor's defaults; assumed items are listed as Open items. |
| Produce two separate documents | built | Document 1 is the course mentor's material. Document 2 is market-standard project files. |
| Write the first Claude Code prompt with files and GitHub rule inside it | built | Section A4: file creation, sync rule, guardrail audit, rent vs own, build vs buy, cost module. |
| Stay current with the playbook | partial | Step 0 reads the live playbook doc. A skill file cannot edit itself, so the baseline in the file only changes when re-saved. |

## How it works

1. **Trigger.**: "build checks" runs Part A. "build guardrails" runs Part B. "build requirements", a new case or a new build runs both, then the output pack.
2. **Step 0: read the live playbook.**: Claude Docs playbook, newest rules win over the baseline. One line names its last update and anything used from it that the baseline lacks. If it cannot be read, say so and use the baseline.
3. **Part A, in order.**: Automation Brief, the 5 pre-build decisions, the 9 checks with the Cut, the components map, the first Claude Code prompt, the evals deploy gate.
4. **Part B from defaults.**: Sources in order: the case, the owner's answers, the live playbook, their past builds and chats, then the course mentor's defaults. A default-filled item is marked Assumed and listed under Open items.
5. **Two documents.**: Document 1: only the course mentor's material. Document 2: AGENTS.md, CLAUDE.md, changelog, context file, guardrails, deployment, runbook, CI.
6. **First prompt carries the rules.**: The Claude Code prompt creates the project files first and holds the GitHub sync rule itself: repo, commit and push every change, context and changelog updated first, no secrets in the diff.

## Component map

| Actor | Role | Stage | What it does |
|---|---|---|---|
| the owner | Builder | Trigger | Says "build checks" or starts a case |
| Skill | Intake | Input | Reads case text, files, their answers |
| Live playbook | Claude Docs | Context | Newer rules win over the baseline |
| Part A pack | Compulsory | Processing | Brief, 5 steps, 9 checks, components map |
| Claude | Drafting | AI | Part B, two documents, first Claude Code prompt |
| Review gate | the owner | Output | Corrects drafts and assumed items afterwards |

## Tech stack

| Tool | Role |
|---|---|
| Claude Docs | Holds the course mentor's living playbook; Step 0 reads it |
| matplotlib (Agg) | Draws the swim-lane PNG in the answer-key colours |
| Claude Code | Receives the first prompt; creates files and syncs to GitHub |
| GitHub and Vercel | Every build is a repo, pushed after every change, deployed from GitHub |
| Gemini or Claude APIs, Supabase, LangFuse, Portkey | Named in Part B as the usual rent-not-own components |

## Review and test, 2026-12-08

| Test or check | Result |
|---|---|
| Skill refers to `scripts/draw_components_map.py`, which did not exist before v2 | fail |
| New script draws the Case 01 (Meera) map, checked by eye | pass |
| Packaged zip: one top folder, SKILL.md present, front matter name matches | pass |
| Duplicate step 4c removed, 4a to 4c in order | pass |

> **Findings:** the file was 34.7 KB and loaded in full even for "build checks". v2 keeps Part A, the owner profile and the GitHub rule in `SKILL.md` (17 KB) and moves Part B and the output documents to `references/`, read only when needed. Part B's header said "ask only if blocking" while the ground rules say never ask; the header now matches the rules. The skill pointed to a drawing script that did not exist; it now does.

## Guardrails in the skill

| Guardrail | Status | Where |
|---|---|---|
| Evidence only from the case, files or the owner's answers; never invent numbers | built | Ground rules |
| Kill-switch failure stops the build | built | A2 |
| Components map must match what was built | built | A3, B9 |
| Evals table before deploy | built | A5, B3 |
| Cost and burn module with kill switch on every AI build | built | A4 step 4b |

## Replicate this

A skill is replicated by installing its files, not by pasting a prompt. Everything needed is below, and the zip is the fastest route.

1. **Get the zip.**: Download `mesa-ai-build-checks-and-guardrails.skill` from the file card in the chat where it was delivered, or from the repo if it was committed there. It is a zip with one folder, `mesa-ai-build-checks-and-guardrails/`, holding `SKILL.md` and any reference files and scripts.
2. **Add it as a skill in your own Claude account.**: Skills are added in the app's Settings, in the Skills area (the menu wording differs between web, desktop and mobile). Do not attach it to a project as a file: that does not install it.
3. **Check it is listed and enabled.**: Open the skill list and look for `mesa-ai-build-checks-and-guardrails`. If your organisation restricts skills, the upload may be blocked there.
4. **Test it with its trigger.**: Say "build checks" with a short case description. It should read the playbook doc (or say it cannot), then produce the Brief, 5 decisions, 9 checks and a map.
5. **Edit the owner profile.**: Edit the **Owner profile** block: builder name, mentor, GitHub owner, host and the playbook doc id (the doc id will not open for anyone else, so Step 0 then uses the baseline).

| File in the zip | Size |
|---|---|
| SKILL.md | 17,485 bytes |
| references/output-docs.md | 3,582 bytes |
| references/part-b.md | 13,841 bytes |
| scripts/draw_components_map.py | 5,550 bytes |

> **Before sharing:** this skill contains the course mentor's Mesa AI course rules and references a Mesa answer key and a private playbook doc. Get Mesa's or the course mentor's okay before sharing it outside your cohort. For a public copy, replace the owner profile and remove course-specific examples.

**All files, built into this page.** Download the zip, or open any file and copy it.

Files in `mesa-ai-build-checks-and-guardrails.skill` (full text is in the HTML page and in `skills/mesa-ai-build-checks-and-guardrails/` in the repo):

- `SKILL.md`
- `references/output-docs.md`
- `references/part-b.md`
- `scripts/draw_components_map.py`

**Fallback rebuild prompt** (paste into a fresh chat if neither the zip nor the files can be used):

```text
Create a Claude skill named "mesa-ai-build-checks-and-guardrails" with the files listed above. Write SKILL.md exactly as in the blocks on this page (front matter name and description first), keep the folder structure, then package it as a .skill zip with one top folder and send it to me. Do not shorten any file. Tell me which lines hold personal names or accounts so I can edit them.
```

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-15
