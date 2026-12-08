# PART B: GUARDRAILS AND THE REST (FILL FROM THE COURSE DEFAULTS; NEVER ASK, MARK ASSUMED AND LIST UNDER OPEN ITEMS)
Every question below is a prompt for Claude to answer itself using the source order in the ground rules, not a question to put to the owner. (Fine-tuning and similar "ask only if" lines mean: include that sub-section only if the condition holds, judged from the case.)

## B1. Guardrails
- Which failures could happen silently (missing data, conflicting rules, world-model mismatch)? What makes each fail loudly?
- What does the system do when it has no good answer (return nothing and block approval)?
- Have all rules been checked for contradictions? How are conflicts surfaced to the human and logged?
- Which external data (calendars, APIs, maps) is a variable, and what override exists?
- Where is a human-in-the-loop needed, and what does one wrong output cost? What is the review threshold?
- What early-warning flags and alerts exist, and where do they go?
- Where is friction added so humans keep reading (no select-all approve)?
- Who is the named owner?
- Which is worse here, a false negative or a false positive? (the course mentor: a false negative is worse; rank the risks.) Where is the escalation matrix?
- What is the human-review threshold in money terms? (the course mentor's example: 100 emails lead to 10 meetings, 1 booking and a Rs 10L deal, so one wrong email in 100 costs Rs 10,000; fintech and patient data need near-zero error tolerance.) Which outcome change halts the automation and brings back human review?
- The builder stays liable: were the requirements themselves checked, not just the code (the Air Canada bot did what it was told and the requirements were wrong)? Is any feature shipped that does not actually work (a broken estimate is worse than none)? Has data quality (for example transcription) been tested with dummy and real inputs?
- For subjective rubrics: who has been consulted to learn the real criteria (for example a domain expert), and what seed examples with accept or reject reasons exist?
- Is the scoring rubric built from the owner's real past decisions (28 Sep case: the founder's 8 past hires plus 2 job descriptions, giving a table with rows as parameters, columns as scores, cells as the logic for each level, with weightage per variable)? Was it evaluated, fine-tuned and saved as a text file? The past decisions are an imperfect proxy (about 40 to 50% accurate), so who refines it with the owner over time?
- Is personal data (name, phone, email) kept in a separate table? What score auto-rejects, and since auto-rejected cases have no accountability owner, who is accountable for that segment?

## B2. Feedback loop (quantify everything)
Six elements: Act, Signal, Capture, Store, Retrieve, Apply. Ask how each works. Signal: what counts as the delta, and one loop per user? Capture: what is recorded and tagged? Store: is context stored linked to the delta? Retrieve: keyword, semantic or both? Apply: how is it injected? Ask for numbers: edit frequency, edit depth, rejection rate, and the number that means the loop is failing. When does the human move from reviewing to monitoring, given the cost of a wrong output? What is the kill switch back to human review? How is each step shown on a dashboard (debug in the order Signal, Capture, Store, Retrieve, Apply)?
Limits to ask about (24 Nov session): what happens to the disagreement score when a new type of case appears with no prior feedback? What stops bad-day edits from being encoded as rules? Is the reviewer's why captured, not just the edit? Is the 80/20 floor understood (baseline prompt about 80% of the call, injected feedback about 20%)?
Fine-tuning (ask only if the loop has plateaued): has the disagreement score plateaued below the acceptable threshold? Were easy fixes tried first (better rubrics, better scrapers, a stronger model)? Does the system repeat the same identifiable mistake? Is the decision stable enough to hold? Is there a dataset of input drafts and final edits (start at about 50, about 300 pairs is solid), balanced and de-duplicated, split about 75/15/10 for training, validation and test? Which small base model (Llama, Gemma, Qwen) and which hosting (24/7 GPU, serverless with a 2 to 3 minute cold start, or CPU)? What is the ROI against the feedback loop's cost, and what is the retraining cadence (every 6 to 12 months)? Fine-tuning does not replace the feedback loop, and the realistic ceiling is 95 to 97%.

## B3. Evals (before deployment)
- Does a test table exist with four columns: Input, Expected output, Assertion (the reasoning the system should show), Severity (critical, high, low)? Critical means an automatic kill switch: stop and fix now.
- Are hard assertions (black-and-white rules) separated from soft assertions (subjective rubrics), and are the soft rubrics specific enough to test?
- Are border cases covered? Per condition, five test types: deep valid, deep invalid, boundary high, boundary low, garbage or ambiguous input (flag to a human, do not hallucinate). Rough scale for a simple chatbot: 5 to 8 policy documents, 4 to 10 conditions each, 5 cases per condition, about 300 cases. Exhaustive coverage is the target; 100% is impossible.
- Is there an eval at every judgment point in the flow?
- Who generates the cases (an LLM told to be exhaustive, then a manual read-through) and who runs them (a different LLM than the one that built the app: maker-checker)?
- Is there a harness that feeds inputs, captures output at each step, checks assertions, logs pass or fail and gives a report card? What is the target (iterate with root-cause analysis until every failure is either fixed or understood and explained; the evals must make sense for the case, and a green result that proves nothing is not the goal)?

## B4. Agents (only if the build is agentic)
- Does this need an agent at all? If a simple pipeline works, use it.
- For each tool: what it does, when to use it, when NOT to use it, expected output format (the description is what the LLM decides from).
- What is the state object: variables holding only derived knowledge, each with permissible values, used as a decision gate and for targeted retries (resume from the failed step)?
- Framework: none for a single-decision agent; LangGraph for complex loops, branches and retries; CrewAI for several specialised agents sharing state.
- Retry cap in the prompt (uncapped loops mean infinite token spend). Retry rules: transient error with no dependency, retry and skip; with a downstream dependency, retry N times; permanent error, abort and escalate.
- If MCP is used: which 5 to 7 pre-defined state objects of the third-party app are relevant?

## B5. Cost and scale
Users now and later; model choice and cost at scale; where token usage per request is logged; loop caps; free-tier limits that could pause the app. Model rule of thumb (21 Sep): start with the cheapest model and escalate only if the output is not good enough (Sonnet is fast and cheap but generic; Opus goes deeper and burns credits faster); experiment early while the cost of going wrong is low. Cache repeated lookups and set a time-based re-check so cached data does not go stale (for example OTT availability changing after 6 months). Which keys have request limits (for example 100 a day on a free tier), and is each key the builder's own (never shared or reused, keys expire, a failed key shows up as an error in the logs)? Free-tier ceilings the course mentor named: 2 free Supabase projects, 2 free Vercel deployments, Resend 100 emails a day. Every build gets the cost and burn module from A4 (step 4b); in Document 1 write the cost model as a small table: cost per run, per month now, per month at scale, human baseline cost, and the saving as a percentage (the course mentor's All-in Capital example: about Rs 127 a month on Gemini versus about Rs 15,000 of human time, roughly 1%).

## B6. Scraping or external data (if relevant)
Official API first, then paid providers, then free sources, scraping last. Do not scrape if data is available by API, prohibited, behind a login, or a one-off. Per variable: data source, what counts as sufficient, retry limit, fallback, short-circuit condition. Add checkpoints to each run, check the data exists on the site, and do root-cause analysis if the loop ends before the relevant page. Use heuristics to cut tokens (ignore headers and footers, prioritise the first 1 to 3 sections, stop once found). Scraped data does not become yours, and selling it creates legal exposure. Expect failures from login expiry, header changes, lazy loading, CAPTCHAs and rate limits, and who validates it weekly or monthly?

## B7. After launch
Data drift owner; documentation of rules, exceptions and edge cases; trust drift; adoption champion and KPIs; user feedback channel; how to revert to the last working version; debug order (recent changes, AI layer, database, hosting, external APIs). Also ask: which adoption failure modes are expected (phantom adoption, incentive misalignment, habit resistance, job-loss fear, wrong metrics such as tokens used or time saved)? Are KPIs changed so people are not penalised for work the AI now does? Can non-technical users update backend data without a rebuild (admin dashboard or table views)? Is the tool designed into existing habits and is escalation treated as a feature? What gets checked and must be right (no point values kept): the app loads without errors; design and UI are sensible; code, flow, UX and APIs work; the components map matches what was built and every decision can be explained, because the viva asks why. For agent builds (Mid-Term, 28 Nov) also make sure: the submitted link opens with no login, sign-up or dummy login (an AI evaluates it); test cases run without errors (for example an uploaded Excel does not throw); cases designed to pass do pass and cases designed to fail do fail; a short demo video (about a minute, end-to-end process, no voiceover needed) is viewable without login; the GitHub and Vercel links work and are submitted on time.

## B8. Delivery
App, automation or agent and why; OAuth for write access; reusable GitHub repos; the project's own GitHub repo (created at start, pushed after every change, see the GitHub sync rule); V1 deployment target; what the viva will question (why decisions were made, not syntax).

## B9. Build rules (apply all; flag any that do not fit)
- Label it correctly and be able to say why: an app needs user input; an automation runs trigger to output with no human; an agent takes actions for the user. Drafting an email is automation; sending it makes it an agent.
- Does the components map match what was actually built (the biggest mark-loser)?
- Shareable apps: open access, no login, always live (Supabase must not pause). First-stage automation prototypes use Telegram, not WhatsApp. For apps with a UI, gather design inspiration before the map is final. For agents (Mid-Term, 28 Nov) put the time into guardrails and accuracy first and keep the design simple.
- Pre-process before the LLM: rules, then heuristics, then LLM cleanup, to cut tokens (about 15,000 input tokens down to about 7,000). Model choice: Gemini Flash versus Claude Opus is a 5 to 10x cost gap at scale.
- Scale in stages: login at 1 to 5 users, cost pressure at 5 to 500, compliance such as GDPR beyond that, cybersecurity critical at 5,000+ users.
- Keep a personal checklist of recurring issues, ask layered specific questions, and use version control as the safety net.

## B10. Production readiness: the 5 steps after the build
Ask about each, in this order: 1 Does it work (evals, B3). 2 Is it safe. 3 Can it handle real-world volume. 4 Can you operate it. 5 Do the economics work.
- Safe: has every prompt sent to the LLM been audited (ask Claude Code to surface them all) and pre-processed so only relevant data is sent? PII retention under India's DPDP: deleted within 30 days of use, explicit consent to collect and store, anonymised inferences only, fines up to Rs 250 crore (enforcement expected about March 2027). Role-based access with least privilege, and separate test and production databases (treat prod as sacrosanct).
- Volume: has it been stress tested (even 100 concurrent requests can cause 429 errors and a crash)? Is an LLM gateway such as Portkey used (queue, retry with exponential backoff 1s 2s 4s, token and cost logs, budget caps on the paid tier; Portkey key in .env)? Vercel autoscales servers.
- Operate: how are silent failures caught (two agents once chatted for 11 days and ran up a $47,000 bill with no alert)? Monitoring needs alerts and kill switches. Monitor output quality (for example the disagreement score), AI spend per day, and whether agent output is present and correct. Is every meaningful action logged (for example with LangFuse: step, output, reasoning, timestamp) so logs can be pulled into Claude Code for root-cause analysis? A disagreement spike on one segment means the rubric has a gap, not a code bug.
- Economics: input tokens, output tokens and cost per call logged to a table, an admin dashboard of daily AI spend, and alert and kill-switch thresholds (example: alert at Rs 1,000 a day, kill switch at Rs 10,000 a day). Cost per run compared with the human cost it replaces. Reduce cost by sending less, caching everything, capping spend, and using cheaper models unless quality justifies the upgrade.
- Cautionary cases the course mentor gave: GitLab 2017 (backups had silently failed), Knight Capital 2012 (no kill switch, $440M loss), a Replit agent deleting production data, Cursor's unlimited plan.

## B11. Pricing model (if it will be sold)
Per-seat (easy to sell, margins collapse with heavy users), per-use (charge per successful run), or outcome-based (for example per meeting scheduled: if a client spends Rs 3,000 acquiring a call, Rs 1,000 per scheduled meeting is an easy sell). Which one fits, and what is the margin at heavy usage?
