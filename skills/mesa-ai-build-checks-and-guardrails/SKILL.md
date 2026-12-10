---
name: "mesa-ai-build-checks-and-guardrails"
description: "Use when the owner says build checks, build guardrails or build requirements, or starts a Mesa AI case or build. Runs 9 checks, 5 pre-build steps, components map, guardrails, evals."
---

# Mesa AI Build checks and guardrails

*Created by Vishweshwar Gupta Komaravelli. Feedback and issues: https://github.com/Vishweshwar-Mesa/claude-skills/issues*

Triggers: the owner says "build checks", "build guardrails" or "build requirements", or starts a Mesa AI case or any app, automation or agent build. Behavior by trigger:
- "build checks": run Part A in full.
- "build guardrails": read references/part-b.md and run Part B (guardrails, feedback loop, evals and the rest), filling every item from the course mentor's defaults and flagging assumptions.
- "build requirements" or a new case or build: run Part A, then Part B (references/part-b.md), then the output pack (references/output-docs.md).

Built from the course mentor's AI sessions and the MESA Case 01 sample (problem statement and answer key). Output is two separate documents (see OUTPUT), then a first Claude Code prompt. It replaces the earlier mesa-build-playbook and mesa-case-builder skills if either exists.

## Owner profile (edit this block when sharing or reusing the skill)
- Builder: the owner (the owner). Mentor whose rules these are: the course mentor (Mesa AI course). Wherever the text below says the owner or the course mentor, it means these two.
- GitHub owner for new repos: github.com/YOUR-GITHUB-USER. Default host: Vercel.
- Live playbook doc (Step 0): Claude Docs id YOUR-PLAYBOOK-DOC-ID. Someone else reusing this skill has no access to it: Step 0 then falls back to the baseline in this skill and says so in one line.
- Where things live: Part A and the GitHub rule are in this file. Part B is in references/part-b.md. The two output documents are described in references/output-docs.md. Read those files only when the trigger needs them.

## Step 0: Read the live playbook first (so the owner never has to re-tell you)
The owner's playbook is a living doc that a scheduled task updates after every the course mentor session: Claude Docs, id YOUR-PLAYBOOK-DOC-ID, link YOUR-PLAYBOOK-LINK. Before anything else:
1. Read it with the Claude Docs tools (guide first, then read the tab outline, then the sections you need). Read its Update log to see how recent it is.
2. Treat the doc as newer than the baseline written below. Where the doc adds a rule, template, question or example that this file lacks, or refines one, apply the doc's version. If the doc contradicts this file, follow the doc and tell the owner in one line.
3. Open the pack with one line naming the doc's latest update date and anything you used from it that is not in the baseline.
4. If the doc cannot be read, say so in one line and use the baseline below. Never invent content to fill the gap.

## Ground rules
- Evidence comes only from the case text, the files the owner gave, or their answers. Never invent numbers, names, tools or facts. If the case lacks something, write "not in the case", use the course mentor's default, mark it assumed and carry on. Never ask the owner questions.
- Part A is compulsory, in full and in this order: Brief, the 5 pre-build decisions, the 9 checks, the components map, the first prompt, the evals gate. Never shorten or skip it. Do not write code until Part A is done; present it and move straight on to the build prompt unless a kill-switch check fails.
- SPEED FIRST (the owner's rule, 24 Nov): this skill exists so the work gets done fast from historical data and the course mentor's thinking. Do not interview the owner. Produce the whole pack in one go.
- Fill every Part B item in this order of sources: (1) the case text and files, (2) the owner's answers so far, (3) the live playbook doc, (4) their past builds, memory and past chats (search them before asking), (5) the course mentor's default rules and thresholds from this skill. An item filled from source 5 is marked "Assumed (the course mentor default)" and listed under Open items at the end, so the owner corrects afterwards instead of answering first.
- NEVER ask the owner questions (their rule, 29 Nov). If a fact is missing, even for a kill-switch check, write "not in the case", mark that check or item "uncertain" or "Assumed (the course mentor default)", list it under Open items, and keep going. He corrects afterwards.
- Defaults are the course mentor's rules, not case facts. Never invent case facts such as numbers, names, tools or results; write "not in the case" and use the default.
- MAKE SENSE, NOT JUST PASS (owner's rule, 8 Dec): the mandatory standard for the checks, guardrails, evals and tests is that each one makes sense for this case and can be explained, not that everything passes. Every check, guardrail and test must tie to something in the case and say why it matters. Never weaken, delete or tune a test, threshold or eval just to turn it green, and never write a check only because it will pass. Report results honestly: a failing test with a clear reason, or a known gap with a plan, is better than a green board that proves nothing. A build is ready when its checks are sensible, its results are explained and its failures are understood, whether or not they all pass.
- If a kill-switch check fails, stop and say so. Do not build around it.
- the course mentor's rule (25 Sep): the 9 checks and the components map need the owner's own judgment and lived experience. So Claude drafts them from the case evidence and labels them drafts; the owner corrects them afterwards, and the build is not held up waiting for confirmation. The map deserves most of the pre-build effort. Once the map is drawn, the first Claude Code prompt is just a plain-English description of it.

# PART A: COMPULSORY PACK

## A0. Automation Brief (the Why)
Pain (documented, with numbers) / User / Outcome (measurable, with a time or effort limit) / Journey today (numbered steps ending in the failure). Keep asking "so what" from the surface problem until it reaches revenue or a measurable cost. The output metric must reflect the root problem, not a vanity proxy.

## A1. The 5 pre-build decisions (all five, first)
1. Outcome definition: a real-world result, ideally in rupees or conversions. Not time saved, not items filtered. If checking success means inspecting the AI's output, it is a behavioral requirement and the wrong frame.
2. Baseline: the current value, in the same unit as the outcome, so the two compare directly. If there is no past data, say so.
3. Workflow redesign: map the current workflow, upstream and downstream. Decide which steps AI touches and which stay human. Do not force-fit AI into the existing process. State what changes upstream or downstream. Find the capability ceiling (how much output the downstream process can absorb) and put that limit in the first Claude Code prompt.
4. Measurement plan: the primary metric against the baseline, the lag before results show, and early-warning indicators.
5. Kill criterion: an early kill switch (for example, the human rejects more than a set share of recommendations) and a lagging one (for example, the monthly loss rises well above baseline), with the action to take (halt, root-cause analysis, fix, redeploy).

## A2. The 9 checks (second)
Table: # | Check | Group | Question | Evidence from the case | Yes/No.
Kill switches (any No = do not build):
- 01 Problem Real: is there documented, ongoing evidence of pain?
- 02 Workflow Repeated: does the task recur regularly?
- 03 Input Available: do all inputs exist and are they accessible now?
Sizing (any No = build something smaller):
- 04 Output Valuable: would someone pay for or act on this output?
- 05 Impact Measurable: can you track improvement with a number (baseline and target)?
- 08 ROI Worth It: does the benefit clearly outweigh build and running cost? Use uncertain, not yes, if the evidence is a single incident.
Boundary (any No = build the tool, the human stays at that step):
- 06 Failure Risk OK: if the AI gets it wrong, what is the consequence?
- 07 Judgment Protected: does a human review before anything consequential happens?
- 09 Owner Clear: is one person accountable for the output?
Then name the Cut: the one thing the client wants that a check stops you from building, and what to build instead.
If a kill-switch check (01 to 03) fails, stop here and tell the owner: the decisions above do not rescue a build that fails a kill switch.

## A3. Components map (always drawn as a PNG in the Case 01 answer-key format)
The components map is a SWIM-LANE diagram: horizontal lanes, one per actor, crossed by six fixed stage columns (Trigger, Input, Context, Processing, AI, Output), with one box per lane where that actor does its job. It is NOT a task list, a step-by-step flowchart, a Gantt chart, a kanban board, a sequence diagram or a plain architecture diagram. If a draft looks like any of those, redo it as swim lanes.
Content rules: one row per actor, columns Trigger, Input, Context, Processing, AI, Output. One box per row, placed in the column where that actor does its job, with 2 to 3 short lines of what it does. The human review is its own row (the Review Gate) marked as a gate. Each scraper component (scraping, parsing, cleaning, storing) gets its own block. Every box must match something actually built, because a map that does not match the app is the most common mark-loser. Evidence only from the case or the owner's answers.

Drawing format (match the answer key exactly, do not invent another style):
- Title lines above: programme line, then "Case N - Components Map". A bold caption above the grid.
- Dark header row: "Actor" then the six stage names.
- A dark left label column: actor name in bold, its role in small grey text under it.
- One lane per actor with its own pastel tint (lavender, light blue, light yellow, light green, light pink, light cream) and a rounded box in a stronger matching fill and border, sitting in its stage column. Thin vertical grid lines between stage columns.
- Flow shown by dashed grey orthogonal arrows with a green dot at the start and an arrowhead at the target, running left to right and top to bottom. Several arrows into one box land at different points on its top edge.
- The human review row is enclosed in an orange dashed boundary across the full width of the grid.
- Exact colours (use these when drawing without the script). Lanes take these in order, and repeat from the top after the eighth. Each is lane tint / box fill / box border: 1 lavender #ECF0FF / #E0E5FF / #5B4BDB; 2 light blue #EEF7FF / #DCEBFF / #2F6FDB; 3 light yellow #FEFBE8 / #FFF4B8 / #D49A10; 4 light green #EDFAF1 / #DDF7E6 / #1FA45A; 5 light pink #FCF0F7 / #FCE4F0 / #D6247A; 6 light cream #FFF9E8 / #FFF3E6 / #EA6A12; 7 light violet #F1EEFB / #E6E0F8 / #7A52C7; 8 light teal #EEF8F8 / #D9F1F1 / #16898A. Header row and actor label column dark navy #1E293B (label column outline #0F172A), actor name white bold, role text grey #94A3B8, title text grey #64748B, grid lines #E5E7EB, box text near-black #111827. Arrows dashed grey #64748B with an arrowhead, start dot green #22C55E, gate boundary orange #F59E0B dashed.

How to draw: write a small Python script with matplotlib (Agg backend) that draws this layout from the actor list, save a PNG, then look at the image and check boxes sit inside their lanes, no arrow crosses text and the gate boundary is visible. Send the PNG to the owner. Also give the table and a plain list he can copy by hand, because he submits the map on paper as a photo. Use scripts/draw_components_map.py in this skill (JSON in, PNG out; usage is in its docstring) instead of writing a new script each time.
Case 01 reference (Meera): Meera drops a note (Trigger); Telegram receives and transcribes (Input); Google News fetches a news hook (Context); Gemini Flash scores 0 to 10 and rejects low scores (Processing); Claude API drafts in her voice plus the news hook (AI); Meera reviews, edits and publishes (Output, human gate).

## A4. First prompt
Generate the Claude Code build prompt from the map. It must be one self-contained prompt that Claude Code can run alone: the file-creation job and the GitHub rule live INSIDE the prompt, not only in a separate document. Write the prompt with these parts, in order:
1. What it does, how it works, the design, and the capability ceiling (from the map and decisions).
2. FIRST TASKS, before any feature code: create these files in the repo, filled in for this project: AGENTS.md (first lines: read docs/PROJECT_CONTEXT.md and all of CHANGELOG.md before touching anything, and update both on every change), CLAUDE.md containing only @AGENTS.md, README.md, CHANGELOG.md, docs/PROJECT_CONTEXT.md (with the Session handoff block), docs/company.md, docs/icp.md, docs/ARCHITECTURE.md, docs/DATA_ARCHITECTURE.md, docs/DATA_MODEL.md, docs/GUARDRAILS.md, docs/DEPLOYMENT.md, docs/RUNBOOK.md, docs/decisions/, .env.example, .gitignore (excluding .env), the CI workflow, and an evals/ folder.
   TWO CONTEXT FILES (taught by the GTM Buildathon facilitator, who is helping run the AI Hackathon session, not by the course mentor; class slide "Step 1 / Context: Two files, before anything else", example lead radar, 10 Dec 2026; scope Assumed). Where the facilitator and the mentor differ, the mentor's course rules stay primary for course cases. Write docs/company.md and docs/icp.md before any feature code, filled from the case text. Every AI prompt that writes copy or messages for outsiders, or scores or qualifies leads or candidates, loads both as context. For a purely internal tool with no outward copy and no scoring, write one line in each: "not applicable".
   - company.md, four headings: "# what we do" (one plain line on the business); "# proof we can claim" (only our own numbers; none yet? say so; never invent proof); "# alternatives" (what the customer does today instead); "# voice" (short lines, no hype, no em dashes).
   - icp.md, four headings: "# who" (the ideal customer in one line); "# trigger" (the moment they need this); "# where they are" (where to find them); "# not a fit" (who to exclude).
   - Gaps are written "not in the case" or "Assumed (mentor default)" and listed under Open items. Add both files to Document 2 and to the Claude Code prompt's file list.
   ARCHITECTURE FILES (market-standard, Document 2 only, added 10 Dec 2026 at the owner's request; not the mentor's rules). Write all three before feature code, from the components map and the 4a and 4c answers; redraw the diagrams from the code at the end; update them on every change, the same as the changelog.
   - docs/ARCHITECTURE.md (tech architecture): a Mermaid diagram of the system (frontend, backend, database, AI model calls, external services, hosting, human review gates, where secrets live), a tech stack table (layer, tool, why chosen, version), and a component table (rent or own, owner, what happens if it fails, fallback).
   - docs/DATA_ARCHITECTURE.md (how data moves): a Mermaid flow of every source in, store, transform, AI call and output; for each store what it holds, who can read and write it, retention and backup; where personal data enters, is masked and is deleted (DPDP); what leaves to third parties; the source of truth for each fact.
   - docs/DATA_MODEL.md (data structure): tables or collections with fields, types, keys, constraints and indexes; a Mermaid ER diagram; enums and statuses; where prompts, eval cases and logs are stored; migration notes.
   Every box, table and field must exist in the code; a part not built yet is marked planned, never drawn as done. The guardrail audit checks the diagrams against the code. Add the three files to Document 2 and to the Claude Code prompt's file list.
3. The GitHub sync rule, copied in full from this skill: create the repo, commit and push after every change, update CHANGELOG.md and PROJECT_CONTEXT.md first, no secrets in the diff, deploy from GitHub (Vercel by default), verify local and GitHub match at the end.
4. GUARDRAILS: while building, check that each guardrail from Part B exists in the code and record the result in docs/GUARDRAILS.md.
4a. RENT VS OWN (the course mentor, 25 Nov): before the build, answer four questions in Document 1 and docs/ARCHITECTURE.md, filling from the case and the course mentor's defaults: (1) Can the data leave? Sensitive data (fintech, healthtech, DPDP-regulated) cannot go to a third-party LLM; this overrides everything and forces own, or mask and anonymise before sending to a closed LLM. (2) Is a small fine-tuned model good enough? If the job needs Opus or Fable level, rent that component. (3) What does it cost at this volume? Own only past break-even (about 10,000 runs a month at Rs 10 a run against a Rs 1 lakh a month GPU server); cost is the tiebreaker, never the main driver. (4) Who maintains it? No IT team means rent. Default for a case with no IT team and non-sensitive data is rent (Vercel, Supabase, hosted LLM APIs). Also map the full data flow (upload, database, AI API, database, CRM or email) so every external touchpoint is listed, and note maintenance owners (API fallback, model deprecation, evals, retraining, cost changes).
4b. COST AND BURN MODULE (every build that calls an AI model): build a table that logs model, input tokens, output tokens and cost for every call; a dashboard page showing spend today and this month against an alert threshold and a hard kill-switch threshold, with a burn meter (percent of the monthly budget used); the alert and kill switch themselves (the kill switch stops AI calls and tells the owner); and docs/COST.md holding the cost model (cost per run, cost per month now, cost per month at the scale in the case, and the saving against the baseline human cost). Choose the thresholds from the case numbers; if none exist, use the course mentor's example scale (alert at Rs 1,000 a day, kill switch at Rs 10,000 a day) and mark it assumed.
4c. BUILD VS BUY AND TRUST (the course mentor, 28 Nov): for every component, answer four questions in Document 1 and docs/ARCHITECTURE.md, filling from the case and the course mentor's defaults: (1) does the customer come for this feature, so is it the core value proposition; (2) who monitors and maintains it; (3) what happens if it fails; (4) what are the switching costs. Default is buy (Resend for email, Shopify for checkout, a payment gateway, Portkey, LangFuse, a paid scraper where accuracy decides the score); build only the core value proposition (for example the rubric and scoring). Cost is the tiebreaker, applied last: building costs about twice as much as buying over 2 years (indicative), count the opportunity cost of the owner's time, and note the volume at which owning crosses over. Then score the build on the course mentor's five trust parameters and put the result in docs/GUARDRAILS.md: predictable (tell users about changes, give a way back), honest (say when unsure or failing), verifiable (show reasoning, score logic and source links, no black box), responsive (progress bar or status while waiting), recoverable (undo plus a human-in-the-loop path for failures). Track trust from behaviour, such as how often users click the verification links, not from surveys.
5. The list of API keys and accounts to gather before the build session.
Do not hand the owner a prompt that says "see the other document"; the instructions must be in the prompt itself.

## A5. Deploy gate: evals
Evals are the final step before deploying any application or automation, and the most commonly skipped. Before deployment, confirm an evals table exists. If it does not, draft it before shipping. Details in B3.

## GitHub sync rule (applies to every build, always)
- Create the GitHub repo (github.com/YOUR-GITHUB-USER unless he names another owner) at the very start of the build, once Part A is done. If the repo name is not given, choose one from the project name; default to private for anything holding personal or financial data.
- Everything created or changed locally is committed and pushed to GitHub every time, with no batching for later. After every change, in this order: (1) update docs/PROJECT_CONTEXT.md and CHANGELOG.md (what changed, why, how), (2) run the guardrail audit, (3) commit with a clear message, (4) push. A change is not finished until it is on GitHub.
- Before the first push and before every push: confirm .env and other secret files are in .gitignore, and that no keys, tokens or personal data are in the diff. Keep a .env.example with placeholders.
- Deployment (Vercel by default) is connected to the GitHub repo so each push deploys. List the manual steps the owner must do themself (account linking, env vars) in the README and docs/PROJECT_CONTEXT.md.
- Put this rule into every Claude Code build prompt you write, so any Claude Code session follows it, and have Claude Code verify at the end that local and GitHub match (git status clean, branch pushed).

## Always sync the GitHub repo (mandatory, never ask)
Whenever this skill, or any bot or agent of the same owner, is created or changed (SKILL.md, scripts, references, config templates, a scheduled-task prompt, or its doc), finish the job in the same turn without asking or waiting for a confirmation: update the repo copy, regenerate the doc page and install zip with `build-documentation` (`publish_to_repo.py`), run the personal-details check, add a dated CHANGELOG.md entry and update docs/PROJECT_CONTEXT.md, commit, push, and check the live page opens. Never say it is done, and never answer "yes" to "is it updated?", until the push has actually happened. For a brand-new skill, bot or agent (not an update), ask the owner once whether to add it to the repo; on yes, file it the same way (publish_to_repo.py, doc page, zip, landing page, CHANGELOG, push, verify). No weekly check is needed: this runs whenever something new is created. If something blocks the push, say exactly what is blocked and what the owner must do.
