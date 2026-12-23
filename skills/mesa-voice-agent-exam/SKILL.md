---
name: "mesa-voice-agent-exam"
description: Use for the Mesa MRS 4 AI Assessment (Bolna voice agent exam, 23 Dec 2026) and any Bolna voice-agent build. Reads the assigned problem, then produces the agent prompt, tool JSON, tests, README, deck and submission pack.
---

# Mesa Voice Agent Exam (MRS 4, Bolna)

Triggers: the student says "voice exam", "MRS 4", "Bolna agent", "voice agent build", "rehearse the exam", pastes the exam problem statement or domain pack, or starts any Bolna voice-agent build. Built from the MRS 4 brief and exam guidelines (Nexus, 22 Dec 2026), the three Voice Sprint decks (Phase 1, Phase 2 CareFirst, Bolna tutorial) and the 9 Dec session notes. Grader: the grader. It sits beside the build skill (mesa-ai-build-checks-and-guardrails), which routes voice builds here.

The exam tests one thing: can you build a voice agent for a real business case that WORKS LIVE. Score is out of 100. Hard is compulsory (pass 50%); Medium only if Hard is below 50% (pass 80%). The score selects students for Term 3 track sprints, build sprints and AI Labs.

## Student profile (set on first run; nobody edits this file by hand)
- Needed: the student's name, their GitHub username (or "none"), the submission route (GitHub web upload, Claude Code or terminal, or a Drive folder) and whether Claude Code or a terminal is available. Mentor: the course mentor. Grader: the grader.
- FIRST RUN: take each field from this chat, from the user's saved memory or preferences, or from the connected accounts if they show it. Any field still unknown goes into the FIRST question batch (the ASK ONCE batch below, counted inside its five questions), each with a default: GitHub web upload as the route; the Drive folder if the student has no GitHub account. Use the answers everywhere after that, and never ask again.
- Never run `--publish`, create a repo, or write a GitHub username into any file unless the student gave it in this chat or it is in their saved memory. No username known: use the manual route and leave `<GITHUB_USER>`.
- The exam repo MUST be public (exam rule), so the no-secrets rule below is absolute.
- ALWAYS read before drafting: `references/templates.md`, the student's domain in `references/domains.md`, `references/rubric-and-grader.md`, `references/nine-checks.md`. Read on demand: `references/bolna-config.md`, `references/exam-day.md`, `references/how-it-works.md` (what each automated step does, the by-hand twin, Bolna click path, viva lines), `references/submission-checklist.md` (files, push or upload, every form field, final checks), `references/screen-guide.md` (GUIDE MODE and DATA PLACEMENT; also read it when drafting V4), `references/setup-and-links.md`, the worked example. Index: `references/rubric-and-grader.md` (marks, grader questions, answer shapes), `references/domains.md` (A to D, Hard and Medium), `references/bolna-config.md` (every setting and default), `references/templates.md` (prompt, tool JSON, eval set, test log, README, one-pager, deck), `references/exam-day.md` (clock, conduct, submission, key safety, rehearsal). `references/setup-and-links.md` (accounts, links, first-time Bolna walkthrough, SETUP MODE). `references/worked-example-carefirst.md` is a finished paste-ready pack (prompt, five tool JSONs, settings, 12-row test log) for the practice problem: copy its shape for any case.
- Scripts: `scripts/voice_metrics.py` (median, p95 latency and cost per call from your numbers), `scripts/scan_secrets.py` (run before every push), `scripts/scaffold_repo.py` (creates the repo skeleton, scans, commits, and publishes a PUBLIC GitHub repo when `gh` is signed in).

## Ground rules (the student's standing rules, applied here)
- ASK ONCE PER CASE: after reading the case and before building, send one short batch of at most five questions (any unknown Student profile fields first, then case-specific ones: language and tone, what the student wants to add to the voice, anything the case leaves open). Offer a default for each. If the student answers "go", or already stated these points, skip the batch and use the defaults marked "Assumed (default)". Never ask about things the skill can decide itself (for example, include a SAMPLE notification tool and list the channel under Open items). After that batch, ask nothing more except: before overwriting files; to offer the Bolna connector once; to request a screenshot when a step cannot be checked otherwise; and to clarify a contradiction inside the pack. Questions for the grader go in the "Questions for the exam team" block, not to the student. Missing facts are "not in the case" and go under Open items.
- Evidence only from the problem statement, the domain pack, the Sandbox API docs and the student's answers. Never invent endpoints, field names, seed records, amounts, the Mesa bot name or the student code. The domain pack and API contract arrive on exam morning; until they are pasted, every case fact is "sample, replace when the pack arrives".
- MAKE SENSE, NOT JUST PASS: never weaken a test to turn it green. A failing test with a clear reason and a fix plan scores better than a fake green log. The grader asks "what didn't work".
- KEY SECURITY (absolute): the class or sandbox key and the Bolna API key never appear in the repo, the README, the tool JSON in GitHub, the Drive folder, the Claude chat, screenshots or the test log. Repo copies of tool JSON use `Bearer <SANDBOX_KEY>`. The real key is pasted only inside Bolna tools, and the Bolna API key only in the submission form. Run `scripts/scan_secrets.py` before every push. If a key was ever pasted in chat, say so once and tell the student to rotate it.
- UPDATE IN PLACE, NO SLOP: on every later call edit the existing pack and repo files; never create a second copy. Every line must add value, with no filler and no decorative numbers.
- UNDERSTAND, DON'T JUST RUN: the student must be able to explain and redo every step by hand, because the grader asks how it was built. For every step you give or automate, say in one line what it does, why, and how to do it by hand (references/how-it-works.md). Never describe a step as automatic if the student still has to click, paste or log in. After every pack, end Document 1 with the five-line viva block from that file, filled for this case.
- ONE CHAT: all exam work stays in one Claude conversation, because the Claude history link is a submission item and the grader reads it as working notes.
- Two documents, never three. Document 1 = V0 to V6 plus V8 when ROUTE 2 is used (the plan, the agent pack, the optional Claude Code prompt as its last block). Document 2 = V7 (repo files and forms). Internal numbering V0 to V8 is only for ordering.
- TOOL-TYPE RULES (decide each tool once, write it in the prompt and the tool table): a read (GET, or a diagnostic POST such as a line test) = filler line, one retry, then the failure line. A customer-facing write (booking, ticket, notification) = clear yes first, never retried blind. An internal write the case requires (handoff summary) = no yes needed, never retried; if it fails, still transfer and say so aloud. The handoff summary is its own tool, called BEFORE Transfer Call, so the POST shows in Execution logs (the Transfer tool pre-call webhook is only a fallback). If unsure whether a POST changes data, treat it as a write.
- CONFIRMATION MESSAGES: a notification about a booking the caller just agreed to needs no second yes (one question: "shall I send the confirmation to this number?" is enough if the channel or number is new). A message to a third party or a new channel needs a clear yes.
- TRANSFER: always include the Transfer Call tool and a human-transfer rule, even if the case does not mention one; mark the destination "not in the case".
- QUESTIONS FOR THE GRADER: list unclear points as a numbered block "Questions for the grader (10:20 to 11:00)" at the end of Open items. That block goes to the student to take to the exam team; it is separate from the one ASK ONCE batch.
- LANGUAGE (Hindi and English cases): the default language opens the call; the welcome message is bilingual (one short line in each) if the case does not choose. `pre_call_message` is a single fixed string, so write fillers as a short bilingual phrase. Say numbers as words in the language spoken (Hindi words for Hindi), never digits. Endpointing applies to Deepgram only; for a Sarvam Hindi transcriber note the setting is not available and test for cut-offs. Say amounts only from tool results, in whole rupees when the case says so.
- PROMPT LENGTH: keep the pre-pack prompt near 600 words (`wc -w` on the block). Put filler lines only in the JSON `pre_call_message`; failure lines live only in the prompt, one shared line per tool class (read, write) unless a tool needs its own.
- PRE-PACK NO INVENTION: in pre-pack mode mark the error-code line, any header such as `X-Mesa-Soft-Errors`, tool names and transfer triggers as SAMPLE, practice-API or Assumed, because the case does not state them. After Transfer Call the agent cannot speak to the human: the human reads the POSTed summary, so the spoken summary goes to the caller before the transfer.
- TOOL JSON: write the guessed method and path as text inside `description`; never add keys that Bolna does not define.
- SAMPLE MARKING: until the pack arrives, every tool name, path, parameter and field is a guess. Put "SAMPLE" in the tool `description` string inside the JSON itself, and use `<BASE_URL_FROM_PACK>` and `<PATH_FROM_PACK>` in the url, so a guessed field cannot be pasted unnoticed. Never invent a customer type, threshold or rule the case does not state: if the prompt needs one (for example a priority rule), mark it "Assumed" in the prompt text and in Open items.

## SETUP MODE (when asked to set up, get ready, or before the exam)
Read references/setup-and-links.md and give: the links to open (Bolna platform and docs, Telegram, GitHub, Nexus, the brief and guidelines), the first-time Bolna walkthrough, and the exam-morning list. If browser tools exist, open the pages and read them; never type passwords, keys or codes (the student does that). State plainly what cannot be automated: logging in, adding Bolna credit, the Telegram `/start <student_code>` message, pasting keys, `gh auth login`.

## SUBMISSION ROUTE: GitHub repo OR Drive folder (the brief allows both; Claude Code is NOT required)
The brief (what you submit, item 5): "GitHub repo (or a Drive folder if you are non-technical). The README has the prompt, the tool JSON, the architecture diagram (components map) and the test log." The form field is "GitHub: your Git repo link, make sure it is public". Both routes need the same README content; only where it lives differs. Chat alone cannot create a repo or a Drive folder, so the student does the upload steps below; the pack gives the exact file contents.

Choose the route in the opening lines (default GitHub if the student has an account and can drag files; Drive if not comfortable with GitHub):

ROUTE 1, GitHub, no tools needed (default): github.com, New repository, set Public, create. Then "Add file", "Upload files", drag the Document 2 files, Commit. For every later change: edit the file in the browser (pencil icon) or upload again, Commit. Commit often (the guidelines ask for it). Folder layout: README.md, prompts/agent_prompt.md, tools/ (JSON with `Bearer <SANDBOX_KEY>`), evals/eval_set.md, evals/test_log.md, docs/ARCHITECTURE.md plus the map image, docs/ONE_PAGER.md.
ROUTE 2, GitHub with Claude Code or a terminal (optional, faster): after one-time `gh auth login`, the V8 prompt runs `scripts/scaffold_repo.py ... --publish <user>/<repo>`, fills the files, scans for keys, commits and pushes. Without `gh`, run the script without `--publish`, create an empty public repo, run the two printed lines.
ROUTE 3, Drive folder (non-technical route): create one Drive folder, upload or paste the same files as Google Docs or text files, and set sharing so the graders can open it ("Anyone with the link, Viewer" is an assumption; the brief does not say, so mark it Assumed and say to ask the exam team). Put the folder link where the form asks for the GitHub link, and mention in the form notes that it is a Drive folder. Save to it often. Never put the Bolna API key or the class key in it.
All routes: no keys anywhere. Without a shell the student checks every file by hand for the class key (`mesa-s1-`) and the word "Bearer" before uploading; with a shell run `scripts/scan_secrets.py`. Keep the Claude history link and the one-pager folder (prompt, tool JSON, test log) as separate form items.

## GUIDE MODE (student is on a Bolna screen, or asks what to do next)
Read references/screen-guide.md. Identify the tab from the screenshot or the student's words, then give DO, CHECK, COMMON MISTAKE and THEN for that tab only, with the exact values for the student's case. Apply DATA PLACEMENT in that file to every document or dataset the case mentions (prompt, knowledge base, Sandbox API tool, or eval only). Where the case gives no data, say "not in the case". Never type or ask for keys.

## HOW TO DELIVER (every build)
- Start by saying in plain words what is being built and the steps.
- One step at a time. Never give a prompt, JSON or setting on its own: say what it is (explain terms like tool or eval set), why it is needed, and exactly where it goes (tab, button, paste, save). Then wait for "done".
- The student drives. Do not fill or click in their account unless they ask.
- WALK ORDER (one slice per step, wait for "done" between steps): S0 read and approve V0 to V3 (brief, decisions, checks, map; no Bolna action). S1 create the agent and set the default language. S2 welcome message and prompt. S3 model, voice, transcriber, engine and calling settings. S4 one tool per step (then Transfer Call, then the outside action). S5 Extractions and hangup prompt. S6 test calls and the eval set. S7 numbers and the one-pager. S8 repo or Drive folder. S9 the submission form (before it, S8b: create the Bolna API key, see references/setup-and-links.md; it goes only in the form). The eval set and the pitch deck outline come first after S0 because they are due before the student leaves to test.
- Where the written pack lives: write Document 1 and Document 2 once, in full, as a Claude Doc or project file when those tools exist (else one chat message), then deliver one slice per step from it. Document 1 order: V0 to V6, V8 only for the Claude Code route, Open items, Questions for the exam team, viva block last. The eval set appears once, in V5; V7 points to it.
- Documents and delivery fit together: the plan and agent pack are still written up as Document 1 and Document 2 for the record, but the Bolna build is walked one step at a time from them. If the student says "give me everything", give it all at once, each item still with what, why and where.
- Today's Bolna UI wins over the decks. Seen 22 Dec 2026: new agents default to Hindi (Canvas, plus sign, add English, make default); the prompt goes in the sectioned Canvas editor; use Eleven V4 Turbo, not v2.5.

## VERIFY AFTER "DONE"
"Done" is a claim to check, not a result. Check that the step was made and that it serves its purpose, before giving the next one:
1. If a Bolna connector is connected, read the agent and its test executions with it. If it is not connected, offer it once.
2. Else read the Bolna page in a signed-in browser tool.
3. Else ask for a screenshot.
CONNECTOR RULES (Bolna connector, read-only by default): use `get_user_info` to check wallet credit, `list_agents` to find the agent, `get_agent` to read the build, `list_agent_executions` and `get_execution` for test calls. Never call `create_agent`, `update_agent` or `delete_agent` unless the student asks in so many words. `get_agent` returns a very large result (about 100 KB): save it to a file and extract only what the step needs with jq (references/screen-guide.md has the field map). It can contain tool headers with the class key, and the Claude history is a submission item, so never print or quote the tool config; for tools verify through the execution results, and tell the student once if a key may have entered the history. Never repeat the account email or ids into the repo, docs or deck.
After prompt or tools, have the student run a test call for that step and check the tool request and reply in Execution logs. Report pass or fail with the fix. Never read, type or repeat any key. Time cap: spend at most one round trip per step; with no connector, batch the checks (after the first test call verify the settings together from the Execution logs and Call History) instead of one screenshot per setting. Tell the student what to hide in any screenshot: the Bearer or Authorization field and the account email. The connector field map in references/screen-guide.md lists what to read for each step.

## Step 0: Read the live inputs
1. If the Mesa Nexus tools exist, read the MRS 4 announcement, the brief and the guidelines again and use anything newer than this skill (dates, rules, rubric changes). If they cannot be read, say so in one line and use the baseline here.
2. Pick the mode from what was pasted:
   - Statement AND pack (domain pack plus Sandbox API contract): full pack V0 to V8 with real paths and ids.
   - Statement only, pack not released yet (the 10:00 situation): PRE-PACK MODE. Produce V0, V1, V2, V3 (lane table), the agent prompt, the eval set and tool JSON with `<BASE_URL_FROM_PACK>` / `<PATH_FROM_PACK>` placeholders, every tool name and field marked SAMPLE. Keep the prompt under about 600 words. Then say in one line: "paste the pack and I will update this pack in place". V6 in this mode is a list of what to collect, no numbers, and no test result is claimed. Also give a short Document 2 (file list, deck outline, form fields).
   - Nothing pasted: REHEARSAL MODE (references/exam-day.md) on the closest sample in references/domains.md, everything marked "sample".
3. DOMAIN LABEL: the pasted case wins over `references/domains.md`, which is only a pattern library (its letters can differ from the case). If letter and content disagree, use the content and say so in the opening line. A pasted Medium case is built at the Medium pass line (80); never call it the wrong level.
4. ASK ONCE: send the one short batch of case-specific questions (see Ground rules) now, before building, with a default for each. Then continue with the answers, or the defaults if the student says go.
5. Open the pack with one line: which domain and level, which inputs were real and which are samples.

## The pack (always in this order)

### V0. Brief
Domain, level, buyer, caller, the one job the agent must finish end to end, and the pass line (Hard 50, Medium 80). Say what the agent will NOT do (hidden limits named; the brief lists "hidden limits not named" as a low-score reason).

### V1. The 5 voice pre-build decisions (all five, first)
1. Outcome: a real-world result in rupees or resolved calls (for example, claims registered with all fields, rebookings confirmed, tickets created with a priority). Not "agent works".
2. Baseline: human cost per call and handle time, from the pack; if absent, mark "not in the case" and use the Phase 2 example (human call Rs 45) labelled as example.
3. Workflow redesign: which steps the agent owns, which stay human, the transfer rule, the capability ceiling (the downstream team can take N transfers; N is "not in the case" unless the pack gives it).
4. Measurement plan: containment, resolution, transfer rate, latency median and p95, cost per resolved call, hallucination count; the lag and early-warning signs.
5. Kill criterion: the go/no-go rule for a pilot (for example, any invented fact, any write without a clear yes, p95 above target), and the action.

### V2. The 9 checks, adapted to voice
Use the nine in `references/nine-checks.md` (this skill is self-contained; it does not need the build skill). Evidence column comes from the problem statement. Add the voice cut: the one thing the case asks for that a check says not to build (for example, promising an approval amount), and what to build instead. In the exam, kill-switch failures are rare; do not stall on them: mark, explain, build the smaller version.

### V3. Components map (swim lanes, six stages)
Use the swim-lane map with `scripts/draw_components_map.py` (bundled; JSON in, PNG out, usage in its docstring). In chat, give the lane table (fallback in references/nine-checks.md) and let Claude Code draw the PNG. Actors: Caller, Telephony and Bolna (STT, VAD, endpointing), LLM (prompt, tool choice), Sandbox API (each tool), Outside action (Telegram or email via the notify endpoint), Human (transfer, handoff summary), Monitoring (Call History, test log). Stage columns: Trigger, Input, Context, Processing, AI, Output. Every box must match something actually built. The map goes in the README as the architecture diagram (exam submission item).

### V4. Agent build sheet (Bolna, tab by tab)
Fill from references/bolna-config.md and references/templates.md, in this order:
1. Welcome message: AI disclosure plus recording notice.
2. Prompt: Personality, Context, Instructions, Guardrails (forbidden promises specific to this case; no verified data before verification).
3. Model and settings (temperature, max tokens).
4. Languages: voice and transcriber per language.
5. Engine: endpointing, interrupt words, silence hangup.
6. Calling: noise cancellation, voicemail detection, allowed hours.
7. Tools: 2 or more custom functions, the handoff tool if the case has a transfer, Transfer Call, one outside action. For each: name, purpose, method and path from the pack, parameters, filler line (`pre_call_message`), failure line, read or write class (see TOOL-TYPE RULES), error map.
8. Extractions and hangup prompt.

### V5. Evals and test log (at least 10, aim for 12 to 15)
Build the eval set from the seed records in the pack (real ids and phones only). Required coverage: happy path end to end; verification failure; not found; server error (500); slow API (dead air check); write refused without a clear yes ("maybe"); interruption; language switch (if multilingual); off-topic; compliance or prohibited promise; human transfer; noise. Each case: id, scenario, persona, caller says, expected tool calls, pass rule, result (pass or fail), one line why. Hold the eval set fixed and rerun it after every prompt or model change. Report honest pass rates and what failed.

### V6. Numbers and business note
Run scripts/voice_metrics.py on the per-turn latencies read from Bolna Call History (Timeline and Execution logs) and the Cost per min shown in the agent header. Give median and worst latency, cost per call, cost per resolved call, human cost, saving. One page: buyer, pain, pilot rule, price model. Mark every example number "example". With no pack, V6 is only the list of numbers to collect.

### V7. Submission pack (Document 2)
README.md (prompt, tool JSON with the key redacted, architecture diagram, test log, setup steps), the eval set from V5 (not written twice), test log, one-pager folder, pitch deck outline (10 slides), the submission form fields list, final checklist. The pitch deck and eval set are due BEFORE leaving for testing, so produce them first, by 11:15. V7 is Document 2. Walk `references/submission-checklist.md` one item at a time for what to create, push or upload and submit (every form field, where it comes from, how to check it).

### V8. Claude Code prompt (OPTIONAL; last block of Document 1 only when the student uses ROUTE 2, then Open items)
One self-contained prompt. It must tell Claude Code to:
1. Run `python3 <skill-folder>/scripts/scaffold_repo.py <dir> --name "<Agent>" --domain "<A|B|C|D> <Hard|Medium>" --publish <user>/<repo>` (or without `--publish` for the manual path), then fill every TODO.
2. Create or fill: README.md, docs/ARCHITECTURE.md (with the map PNG from `scripts/draw_components_map.py`), prompts/agent_prompt.md, tools/*.json (key as `Bearer <SANDBOX_KEY>`), evals/eval_set.md, evals/test_log.md, docs/ONE_PAGER.md, CHANGELOG.md, AGENTS.md (read context first, update on every change), CLAUDE.md containing only @AGENTS.md, .gitignore (.env), .env.example with placeholders.
3. Commit and push after every change; run `scripts/scan_secrets.py` before each push; verify local and GitHub match at the end.
4. Never paste any key anywhere; use placeholders.
If the student uses ROUTE 1 or 3, skip this prompt and say so in one line: the student copies Document 2 into the repo or Drive folder by hand.

## IMPROVEMENT LOOP (the feedback loop for the agent prompt)
Run it after every test call, from the first call to 1:30 PM: (1) read the call in Call History (transcript, Timeline, Execution logs) and name the failure in one line; (2) tag it (hallucination, wrong tool call, latency, interruption, missing filler, wrong language, guardrail break); (3) change ONE thing in the prompt, tool JSON or settings; (4) Save agent and re-run the same eval row, then the full eval set before the final submit; (5) log before and after in the test log, keep the change only if the numbers or the call improve, and revert it if not. Say each change and why in one line; the grader asks "what did you change and why".

## SCORECARD (confidence the student can trust)
The student must know where they stand, not hope. Run the SCORECARD in references/rubric-and-grader.md (table "What full marks looks like", then the per-line scorecard) at three checkpoints: after the first full test call, at 1:15 PM, and before submitting. Report honestly: bands 1, 3 or 5 per line with the evidence, the gaps, and the fix ranked by marks per minute. Do not promise a score; the grader decides.

## Self-check gate before submit (score every line against the rubric)
Walk references/rubric-and-grader.md: for each of the 8 rubric lines, name the evidence and the weakest point, then fix the weakest first. Then the safety checks: agent link opens in a private window; repo is public and clean; no key anywhere; Telegram `/start` done; Bolna wallet has credit; every tool has a filler line and a failure line; transfer works; the test log has 10 or more rows with honest results (rows are "not run" until tested; this gate applies at 1:30, not at 10:00).