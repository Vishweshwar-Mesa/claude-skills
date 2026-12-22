---
name: mesa-voice-agent-exam
description: Use for the Mesa MRS 4 AI Assessment (Bolna voice agent exam, 23 Dec 2026) and any Bolna voice-agent build. Reads the assigned problem, then produces the agent prompt, tool JSON, tests, README, deck and submission pack.
---

# Mesa Voice Agent Exam (MRS 4, Bolna)

Triggers: the owner says "voice exam", "MRS 4", "Bolna agent", "voice agent build", "rehearse the exam", pastes the exam problem statement or domain pack, or starts any Bolna voice-agent build. Built from the MRS 4 brief and exam guidelines (Nexus, 22 Dec 2026), the three Voice Sprint decks (Phase 1, Phase 2 CareFirst, Bolna tutorial) and the 9 Dec session notes. Grader: the grader. It sits beside the build skill (mesa-ai-build-checks-and-guardrails), which routes voice builds here.

The exam tests one thing: can you build a voice agent for a real business case that WORKS LIVE. Score is out of 100. Hard is compulsory (pass 50%); Medium only if Hard is below 50% (pass 80%). The score selects students for Term 3 track sprints, build sprints and AI Labs.

## Owner profile (edit when sharing)
- Builder: the owner. Mentor: the mentor. Grader: the grader.
- GitHub owner: github.com/YOUR-GITHUB-USER. The exam repo MUST be public (exam rule), so the no-secrets rule below is absolute.
- Read references only when needed: `references/rubric-and-grader.md` (marks, grader questions, answer shapes), `references/domains.md` (A to D, Hard and Medium), `references/bolna-config.md` (every setting and default), `references/templates.md` (prompt, tool JSON, eval set, test log, README, one-pager, deck), `references/exam-day.md` (clock, conduct, submission, key safety, rehearsal). `references/worked-example-carefirst.md` is a finished paste-ready pack (prompt, five tool JSONs, settings, 12-row test log) for the practice problem: copy its shape for any case.
- Scripts: `scripts/voice_metrics.py` (median, p95 latency and cost per call from your numbers), `scripts/scan_secrets.py` (run before every push).

## Ground rules (the owner's standing rules, applied here)
- NEVER ask the owner questions. If a fact is missing, write "not in the case", use the default marked "Assumed (default)", list it under Open items, keep going. One exception: before restructuring files that already exist, one batched confirmation.
- Evidence only from the problem statement, the domain pack, the Sandbox API docs and his answers. Never invent endpoints, field names, seed records, amounts, the Mesa bot name or the student code. The domain pack and API contract arrive on exam morning; until they are pasted, every case fact is "sample, replace when the pack arrives".
- MAKE SENSE, NOT JUST PASS: never weaken a test to turn it green. A failing test with a clear reason and a fix plan scores better than a fake green log. The grader asks "what didn't work".
- KEY SECURITY (absolute): the class or sandbox key and the Bolna API key never appear in the repo, the README, the tool JSON in GitHub, the Drive folder, the Claude chat, screenshots or the test log. Repo copies of tool JSON use `Bearer <SANDBOX_KEY>`. The real key is pasted only inside Bolna tools, and the Bolna API key only in the submission form. Run `scripts/scan_secrets.py` before every push. If a key was ever pasted in chat, say so once and tell the owner to rotate it.
- UPDATE IN PLACE, NO SLOP: on every later call edit the existing pack and repo files; never create a second copy. Every line must add value, with no filler and no decorative numbers.
- ONE CHAT: all exam work stays in one Claude conversation, because the Claude history link is a submission item and the grader reads it as working notes.
- Two documents, never three. Document 1 is the plan and agent pack (what to build and why). Document 2 is the submission pack (repo files and forms). One Claude Code prompt closes Document 1.

## Step 0: Read the live inputs
1. If the Mesa Nexus tools exist, read the MRS 4 announcement, the brief and the guidelines again and use anything newer than this skill (dates, rules, rubric changes). If they cannot be read, say so in one line and use the baseline here.
2. The problem statement and domain pack: use the pasted text. If nothing is pasted, run REHEARSAL MODE (references/exam-day.md) on the closest sample in references/domains.md and mark everything "sample".
3. Open the pack with one line: which domain and level, which inputs were real and which are samples.

## The pack (always in this order)

### V0. Brief
Domain, level, buyer, caller, the one job the agent must finish end to end, and the pass line (Hard 50, Medium 80). Say what the agent will NOT do (hidden limits named; the brief lists "hidden limits not named" as a low-score reason).

### V1. The 5 voice pre-build decisions (all five, first)
1. Outcome: a real-world result in rupees or resolved calls (for example, claims registered with all fields, rebookings confirmed, tickets created with a priority). Not "agent works".
2. Baseline: human cost per call and handle time, from the pack; if absent, mark "not in the case" and use the Phase 2 example (human call Rs 45) labelled as example.
3. Workflow redesign: which steps the agent owns, which stay human, the transfer rule, the capability ceiling (the downstream team can take N transfers).
4. Measurement plan: containment, resolution, transfer rate, latency median and p95, cost per resolved call, hallucination count; the lag and early-warning signs.
5. Kill criterion: the go/no-go rule for a pilot (for example, any invented fact, any write without a clear yes, p95 above target), and the action.

### V2. The 9 checks, adapted to voice
Same nine as the build skill (01 Problem Real, 02 Workflow Repeated, 03 Input Available are kill switches; 04, 05, 08 sizing; 06, 07, 09 boundary). Evidence column comes from the problem statement. Add the voice cut: the one thing the case asks for that a check says not to build (for example, promising an approval amount), and what to build instead. In the exam, kill-switch failures are rare; do not stall on them: mark, explain, build the smaller version.

### V3. Components map (swim lanes, six stages)
Use the build skill's swim-lane map (scripts/draw_components_map.py in mesa-ai-build-checks-and-guardrails) with these actors: Caller, Telephony and Bolna (STT, VAD, endpointing), LLM (prompt, tool choice), Sandbox API (each tool), Outside action (Telegram or email via the notify endpoint), Human (transfer, handoff summary), Monitoring (Call History, test log). Stage columns: Trigger, Input, Context, Processing, AI, Output. Every box must match something actually built. The map goes in the README as the architecture diagram (exam submission item).

### V4. Agent build sheet (Bolna, tab by tab)
Fill from references/bolna-config.md and references/templates.md: welcome message (AI disclosure plus recording notice), prompt (Personality, Context, Instructions, Guardrails), model and settings, languages (voice and transcriber per language), engine (endpointing, interrupt words, silence hangup), calling (noise cancellation, voicemail detection, allowed hours), tools (2 or more custom functions plus the Transfer Call tool plus one outside action), extractions, hangup prompt. For each tool: name, purpose, method and path from the pack, parameters, filler line (`pre_call_message`), failure line, write-or-read, clear-yes rule, error map.

### V5. Evals and test log (at least 10, aim for 12 to 15)
Build the eval set from the seed records in the pack (real ids and phones only). Required coverage: happy path end to end; verification failure; not found; server error (500); slow API (dead air check); write refused without a clear yes ("maybe"); interruption; language switch (if multilingual); off-topic; compliance or prohibited promise; human transfer; noise. Each case: id, scenario, persona, caller says, expected tool calls, pass rule, result (pass or fail), one line why. Hold the eval set fixed and rerun it after every prompt or model change. Report honest pass rates and what failed.

### V6. Numbers and business note
Run scripts/voice_metrics.py on the per-turn latencies read from Bolna Call History (Timeline and Execution logs) and the Cost per min shown in the agent header. Give median and worst latency, cost per call, cost per resolved call, human cost, saving. One page: buyer, pain, pilot rule, price model. Mark every example number "example".

### V7. Submission pack (Document 2)
README.md (prompt, tool JSON with the key redacted, architecture diagram, test log, setup steps), eval set, test log, one-pager folder, pitch deck outline (10 slides), the submission form fields list, final checklist. The pitch deck and eval set are due BEFORE leaving for testing, so produce them first, by 11:15.

### V8. Claude Code prompt (last block of Document 1, then Open items)
One self-contained prompt: create the public repo, create README, docs/ARCHITECTURE.md, prompts/agent_prompt.md, tools/*.json (key redacted), evals/eval_set.md, evals/test_log.md, docs/ONE_PAGER.md, CHANGELOG.md, AGENTS.md (read context first, update on every change), CLAUDE.md containing only @AGENTS.md, .gitignore (.env), .env.example with placeholders; commit and push after every change; run the secret scan before each push; verify local and GitHub match at the end. Include in the prompt: "do not paste any key anywhere; use placeholders".

## Self-check gate before submit (score every line against the rubric)
Walk references/rubric-and-grader.md: for each of the 8 rubric lines, name the evidence and the weakest point, then fix the weakest first. Then the safety checks: agent link opens in a private window; repo is public and clean; no key anywhere; Telegram `/start` done; Bolna wallet has credit; every tool has a filler line and a failure line; transfer works; the test log has 10 or more rows with honest results.
