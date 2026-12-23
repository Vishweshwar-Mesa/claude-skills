# Changelog
## 2026-12-23 (voice exam skill: how to create the Bolna API key)
- mesa-voice-agent-exam: added steps to create the Bolna API key (Developers, API Keys) and a walk step before the submission form; checklist row now says where it comes from and that testing does not need it.
- Why: the skill said "from your Bolna account" with no steps. How: page checked live in the Bolna dashboard; static audit passes.
## 2026-12-23 (voice exam doc page matches the skill)
- Doc page: replaced "Edit the owner block" with the first-run questions and added the rubric scorecard step. Why: the page contradicted the skill. How: spec edit and re-render.
## 2026-12-23 (voice exam skill: student profile asked on first run)
- mesa-voice-agent-exam: the owner block is replaced by a Student profile the skill fills itself on first run (name, GitHub username or none, submission route, Claude Code or terminal availability), from the chat, saved memory or one question batch with defaults. It never publishes to a GitHub account the student has not named.
- Why: friends will not edit the skill file. How: rewrote the profile section and tied it to the ask-once batch; static audit passes; not yet tested in a fresh chat.
## 2026-12-23 (voice exam skill: full-marks table and scorecard)
- mesa-voice-agent-exam: rubric reference now has a per-line "what full marks looks like" table (bands 1, 3, 5 with proof to point at) and a SCORECARD run at three checkpoints; no score is promised.
- Why: the owner wants students confident they meet the rubric. How: built from the brief rubric, the 1/3/5 class scale and the low-score reasons; the grader's exact scoring is not published.
## 2026-12-23 (voice exam skill: submission checklist)
- mesa-voice-agent-exam: new references/submission-checklist.md (due-before-testing items, files to create, GitHub or Drive push, every form field with source and check, final checks) linked from V7.
- Why: the owner asked for very clear instructions on what to create, push, upload and submit. How: built from the MRS 4 brief and guidelines.
## 2026-12-23 (voice exam skill: fixes from the flow test)
- mesa-voice-agent-exam: WALK ORDER (S0 to S9), where the written pack lives, ASK ONCE exemptions, verification time cap and screenshot hygiene, pre-pack no-invention marking, and the transfer summary rule (the human reads the POSTed summary).
- Why: a fresh-agent test of ask-once, one-step-at-a-time and verify-after-done found clashes with the older two-document and pre-pack rules. How: patched SKILL.md, domains.md and screen-guide.md; static audit passes; the new flow is not yet tested live.
## 2026-12-23 (voice exam skill: ask once, one step at a time, verify after done)
- mesa-voice-agent-exam: ASK ONCE per case replaces the never-ask rule; HOW TO DELIVER (what, why, exactly where, one step at a time, then wait for done); VERIFY AFTER DONE using the Bolna connector (read-only, extract fields with jq, never print tool headers), else the browser, else a screenshot; screen-guide has a connector field map; Bolna UI facts of 22 to 23 Dec added.
- Why: the owner's feedback after reading the case flow. How: merged his edited copy, then reconciled the stale never-ask lines and added connector safety. Not yet tested in a fresh chat.
## 2026-12-23 (prompts for the app's own AI; improvement loop)
- mesa-ai-build-checks-and-guardrails: new A4 item 4e, PROMPTS FOR THE APP'S OWN AI (Objective, Audience, Style and Tone, Context, Response format, version, docs/PROMPTS.md) with a written improvement loop tied to B2. Doc page and install zip regenerated.
- mesa-voice-agent-exam: new IMPROVEMENT LOOP section (name the failure, tag it, change one thing, re-run, log before and after). Doc page and zip regenerated.
- Why: the owner asked for feedback loops in the prompts and for the new prompt lines to reach the other skills that write runtime prompts. How: edited both SKILL.md files, refreshed the embedded files and zips in the doc specs, re-rendered; other skills not changed and not yet re-tested.
## 2026-12-23 (voice exam skill: Objective and Who-is-calling lines)
- mesa-voice-agent-exam: the voice prompt template and the CareFirst sample now carry an explicit Objective line and a Who-is-calling line, so Context, Objective, Style, Tone, Audience and Response format are all visible inside the four-part layout.
- Why: the owner asked whether the prompts should follow a CO-STAR-style format. How: mapped CO-STAR onto the existing template and added the two missing lines; structure unchanged.
## 2026-12-22 (voice exam skill: explain every step; portfolio sweep)
- mesa-voice-agent-exam: new references/how-it-works.md (what each automated step does, the by-hand twin, Bolna click path, five-line viva) and an UNDERSTAND, DON'T JUST RUN rule. Added the skill doc page and landing card.
- Portfolio sweep: removed a mentor name, a personal venture mention and private-repo names from public pages and notes; the creator credit stays.
- Why: the owner wants students (and him) able to explain how it was built, and no personal details on the public page.
## 2026-12-22 (voice exam skill: GitHub or Drive submission routes)
- mesa-voice-agent-exam: SUBMISSION ROUTE replaces the GitHub-only section: web-upload GitHub (default, no tools), Claude Code script (optional), or a Drive folder for non-technical students, as the MRS 4 brief allows. The Claude Code prompt (V8) is now optional.
- Why: the owner pointed out the brief offers a Drive folder and Claude Code is not compulsory. How: read the brief wording, rewrote the section and V8.
## 2026-12-22 (voice exam skill: GUIDE MODE and data placement)
- mesa-voice-agent-exam: GUIDE MODE plus references/screen-guide.md (per Bolna tab: do, check, common mistake) and DATA PLACEMENT (prompt vs knowledge base vs Sandbox API vs eval-only vs historical data).
- Why: the owner asked for screen-by-screen help and for where case data goes. How: derived from bolna-config.md; untested against live Bolna screens.
## 2026-12-22 (voice exam skill: tested on two fresh cases, setup and repo scaffold)
- mesa-voice-agent-exam: added SETUP MODE and setup-and-links.md (links, first-time Bolna walkthrough), scripts/scaffold_repo.py (creates the repo skeleton, scans for keys, commits, publishes a PUBLIC repo with `gh`), PRE-PACK MODE (case pasted, pack not released), tool-type rules, SAMPLE marking inside tool JSON, bilingual and Hindi rules, a self-contained nine-checks.md and a bundled draw_components_map.py with text wrap.
- Why: two behavioural tests (telecom Hard, clinic Medium, no pack) found missing modes, guessed fields and owner-specific text. How: fresh agents followed the skill; every finding patched; secret scan clean. `--publish` and live Bolna runs are untested.
## 2026-12-22 (voice exam skill: Bolna docs facts and worked example)
- mesa-voice-agent-exam: added Bolna custom-function facts checked against Bolna's docs (mandatory fields, pre-call webhook for the telecom handoff, context variables, fixed source IPs, troubleshooting) and a worked example, a finished paste-ready CareFirst pack (prompt, five tool JSONs, settings, 12-row test log).
- Why: the owner asked to check how Bolna works and see the output on a sample case. How: read Bolna docs, generated the JSON by script and validated it, scanned for keys.
## 2026-12-22 (new skill: mesa-voice-agent-exam)
- New skill for the Bolna voice-agent assessment (MRS 4, 23 Dec 2026) and any Bolna voice build: reads the assigned problem and domain pack, then produces the brief, 5 voice pre-build decisions, 9 checks, components map, Bolna build sheet, tool JSON with filler and failure lines, eval set and test log, latency and cost numbers, business note, submission pack and one Claude Code prompt. References: rubric and grader questions, domains A to D (Hard and Medium), Bolna settings and traps, templates, exam-day clock, conduct, key safety and a rehearsal mode. Scripts: voice_metrics.py (median, p95, cost per call) and scan_secrets.py (pre-push secret scan).
- Build skill: thin VOICE AGENTS hook that routes voice builds to the new skill (shared: 9 checks and the swim-lane map).
- Why: the owner asked for a high-performing, exam-specific skill that works like the build skill, with a scalable hook instead of stretching the build skill. How: read the brief, exam guidelines, three Voice Sprint decks and session notes; tested both scripts and the map script; the Package skills Action rebuilds dist and the manifest.
## 2026-12-15 (existing project mode, update in place, credit optimization)
- mesa-ai-build-checks-and-guardrails: EXISTING PROJECT MODE (study the repo read-only, audit table, create missing files, thicken thin ones, one batched confirmation before restructuring out-of-structure files, improvements per file, design kept as is and gaps filled); UPDATE IN PLACE, NO SLOP rule (no duplicate documents, no filler or decorative numbers); 4d CREDIT AND MODEL OPTIMIZATION (model routing, send less, do less, budgets, key hygiene, Claude Code credits, weekly review); prompt step 0 audit.
- design-inspiration: existing design check before any inspiration search (audit against both themes, tokens, states; fill gaps; confirm before restructuring; update DESIGN.md in place).
- Why: the owner wants repeat calls to improve what exists instead of creating new documents, and to keep AI slop and credit use down. How: patched both SKILL.md files; doc pages re-rendered; the Package skills Action rebuilds the zips.
## 2026-12-15 (cost, return and analytics page)
- Build skill step 4b now also builds a cost vs return block (AI spend next to the human cost avoided, net saving, break-even volume) and a tool analytics block (primary metric against baseline, accept/edit/reject counts, early kill-switch rate, eval pass rate, review_events table) on the same dashboard, inside the first prompt.
- Why: the owner asked whether the burn, cost-vs-return and analytics pages were in the skill; only burn was. How: patched SKILL.md (4b), references/part-b.md and references/output-docs.md; the Package skills Action rebuilds the zip.
## 2026-12-15 (key security)
- Build skill now has a KEY SECURITY block: docs/SECURITY.md, .gitignore then .env.example then a placeholder .env, least privilege, no secrets in the browser, mocks and sandbox keys in tests, gitleaks before every commit and in CI, a CI test that scans the repo and client bundle, leak response and a key register.
- Why: the owner had keys leak in earlier builds and wants no leakage in storage or testing. How: patched SKILL.md (A4) and references/output-docs.md.
## 2026-12-14 (output shape)
- Build skill now states the output shape: exactly two documents; the first Claude Code prompt is one code block inside Document 1 (before Open items), never a separate BUILD_PROMPT.md or third document; every repo file is created by Claude Code from instructions and starter content inside that one prompt.
- Why: a recent run produced the prompt as its own file and the context files as extra deliverables, against the original structure. How: patched SKILL.md (A4) and references/output-docs.md.
## 2026-12-14 (default design file)
- mesa-ai-build-checks-and-guardrails now creates docs/DESIGN.md before feature code so every build has at least a default design: direction (design-inspiration skill when available), light and dark tokens with a toggle, screens mapped to the components map, states, trust elements, accessibility and the functional flow. One line "no UI" for pure automations.
- Why: the owner wanted every build to have an automatic design. How: patched SKILL.md and references/output-docs.md; the Package skills Action rebuilds the zip and manifest.
## 2026-12-10 (packaging action)
- Added `.github/workflows/package-skills.yml` (+ `.github/scripts/package_skills.py`, `inject_pages.py`, `.gitattributes`): on every push to `skills/**` it validates each SKILL.md, rebuilds dist/<name>.skill deterministically, drops stale zips, writes `skills/manifest.json`, and commits back with [skip ci]. Doc pages and landing cards get a Download .skill link and a last-updated date read from the manifest. README gained an Updating a skill section. No skill content changed.
- Why: edits made here must always be packaged and ready to pull into another account. How: zip -X over a sorted file list with fixed timestamps so zips change only when content changes; tested locally for repeatable output and for the validation failure.
## 2026-12-10 (company.md and icp.md, deeper)
- company.md now also holds identity, mission, vision and values, what the company holds dear, offer and work, timeline, leadership, testimonials, every published source link with date read, and build constraints; icp.md adds segments, personas, pains, buying journey, signals, language, scoring rubric and consent rules. Prompts load the relevant parts.
- Why: the owner wanted the context files to carry everything a build must not contradict. How: patched SKILL.md and output-docs.md, refreshed the doc page, rebuilt the zip.
## 2026-12-10 (mesa-ai-build-checks-and-guardrails, architecture)
- Skill now also creates docs/ARCHITECTURE.md (tech architecture), docs/DATA_ARCHITECTURE.md (data flow and stores) and docs/DATA_MODEL.md (tables and ER diagram) before feature code, with Mermaid diagrams checked against the code. Document 2 only.
- Why: the owner wanted dedicated architecture steps and diagrams; the skill referenced docs/ARCHITECTURE.md but never created it. How: patched SKILL.md, references/output-docs.md, the doc page and spec; rebuilt the .skill zip.
## 2026-12-10 (mesa-ai-build-checks-and-guardrails)
- Skill now creates docs/company.md and docs/icp.md before any feature code, and every AI prompt that writes outreach or scores leads loads them. Added to SKILL.md (first-tasks list), references/output-docs.md, the doc page and the zip.
- Why: class slide from the GTM Buildathon facilitator (not the mentor), example lead radar. Scope assumed. How: patched the sanitized repo copy; rebuilt the .skill zip.
## 2026-12-08 (projects)
- New kind `project` (projects/<name>/): eight portfolio case studies for public repos (voice agent, hiring dashboard, Telegram post bot, flat-hunt app, movie picker, account signal monitor, creator outreach, franchise engine), each with brief, how it works, stack, guardrails, tests and a link to its GitHub repo. Landing page has a Projects filter; Source button links to the project's own repo.
- Why: the page doubles as the owner's portfolio. How: read each repo's README and context files, wrote the pages in my own words (no client names, no personal names, no live URLs), scanned for secrets and personal details. Some repos were left out by the owner's choice. Private repos not included.
## 2026-12-08 (navigation)
- Every doc page and the Mondae page now has a sticky "All docs" back link to the landing page; the landing page has search and Skills/Bots/Agents filters with a live count.
- Why: no way back from a doc, and the landing page was static. How: render_doc.py adds the link from the repo's feedback URL (or home_url in the spec); publish_to_repo.py builds the search and filters; tested locally in a browser. Stays on GitHub Pages (no Vercel needed).
## 2026-12-08 (new-thing rule)
- Rule added: when a brand-new skill, bot or agent is created, ask the owner once whether to add it here; updates sync without asking. No weekly check. Why: owner wants control over what goes public. How: added to every SKILL.md, CLAUDE.md, AGENTS.md.
## 2026-12-08 (sync rule)
- Added the mandatory repo-sync rule to every SKILL.md (last section), CLAUDE.md and AGENTS.md. Why: the owner wants every skill, bot or agent update to reach GitHub in the same turn without asking. How: appended the section, rebuilt zips and docs.
## 2026-12-08 (absolute links)
- Landing page and Mondae skill-doc links are now absolute (https://vishweshwar-mesa.github.io/claude-skills/...). Why: opened from a download or chat preview the relative links resolved to the wrong host and showed a 404.
## 2026-12-08 (links)
- GitHub Pages switched on (main, root). Landing page Source buttons now go to github.com/.../tree/main/<folder> because folders have no page on Pages. Mondae page: the five skill-doc links pointed at private claude.ai pages; they now open the public docs/<skill>/index.html pages.
- Why: the batch must not hit 404 or sign-in errors. How: listed every link on the landing and bot pages and fixed the ones a stranger could not open.
## 2026-12-08 (pages)
- Added a root `index.html` landing page (a card per skill, bot and agent with Open the doc, Download .skill and Source buttons) and `.nojekyll`. publish_to_repo.py rebuilds both on every run; the README now leads with the live docs link.
- render_doc.py: the Download buttons now also work on a plain web page (Blob fallback) so the pages work on GitHub Pages, not only inside claude.ai.
- Why: people landing on the repo should open one page, not browse files. How: regenerated all five doc pages with the patched renderer; tested on a temp copy first. GitHub Pages itself must be switched on in repo Settings > Pages (main, / root); this session's proxy blocks that API.
## 2026-12-08 (scale)
- publish_to_repo.py now files skills, bots and agents (`--kind`), one folder each, rebuilds a three-table index, can scaffold a new bot or agent (`--new`), and is safe to re-run on a folder already in the repo (fixed a bug where it deleted its own source).
- Added bots/_template and agents/_template (README, config.example.json, guardrails.md). build-documentation SKILL.md and zip updated; stale private-by-default line replaced.
- Why: everything must scale and stay shareable by adding folders, not editing old ones. How: tested on a temp copy of the repo (skill re-publish, new agent, publish agent).
## 2026-12-08 (evening)
- Added `bots/mondae/tasks/` (six scheduled-task templates), `config.example.json` and a `.gitignore` for real config.
- Repo rules changed from private-by-default to public, per the creator's confirmation that the course is fine with it.
- Why: keep the bot reusable and scalable without exposing account details. How: logic and guardrails kept, every personal value turned into a placeholder, incident stories dropped; scan for names, emails, ids found none.
## 2026-12-08 (later)
- Added `bots/mondae/` (scrubbed doc page and README) and Bots and Agents sections in the root README.
- Why: skills, bots and agents are filed separately, one folder each. How: copied the scrubbed Mondae page, personal-detail check clean; task prompts left out on purpose.
## 2026-12-08
- Added five skills with docs and zips: design-inspiration, mesa-ai-build-checks-and-guardrails, website-breakdown, build-documentation, skill-breakdown.
- skill-breakdown gained bundle mode after a test on a real case pack: scans hidden .claude folders, nested zips, AGENTS.md, CLAUDE.md and project settings.
- How: specs rendered by render_doc.py; zips by package_bundle.py; personal details other than the creator credit removed with scrub_pii.py; open items kept out of the shared edition.

## 2026-12-08 - Source case section on four project pages
- What: added "Source case on Mesa Nexus" to Aangan Leads (Case 03), Hiring Dashboard (Case 02), Voice Bot (Case 01) and Franchise Partner Engine (AI x Ops Hackathon Case 1): the assignment in my own words plus a table of what Mesa provided on Nexus.
- Why: portfolio pages should show the brief behind each build. Nexus exposes only file names and in-app links for uploaded case files, and the briefs, seed data and answer keys belong to Mesa, so originals are not republished.
- How: `case_sec` helper in projects/_source/make_projects.py, specs regenerated and re-published with publish_to_repo.py (--kind project).

## 2026-12-08 - Real case briefs on project pages
- What: "Source case on Mesa Nexus" sections now hold own-words summaries of Term 1 Case 01 (Meera, content backlog), Case 02 (Kargo, hiring backlog) and Case 03 (Aangan, unanswered enquiries), read from the problem statements in Nexus, with the list of items Mesa provided.
- Why: the first pass only had file names. Case 04 (Your Own Chief of Staff) is the Mondae build; the Term 2 cases belong to private repos.
- How: read the PDFs in the Nexus viewer, updated `case_sec` calls in projects/_source/make_projects.py, regenerated and re-published. Originals and answer keys not republished.

## 2026-12-08 - Origin notes for builds without a Nexus case
- What: "Where this build came from" on Phlatbot (AI course MRS assessment), Movie Match (personal build), Account Signal Monitor (end-term assignment) and Creator Outreach (mid-term build). No briefs published; none exist on Nexus for these.
- Why: owner wants only his briefs summaries and his solutions, labelled honestly.
- How: `origin_sec` helper in projects/_source/make_projects.py, regenerated and re-published.

## 2026-12-08 - Briefs found for Creator Outreach and Signal Monitor
- What: Source-case sections with own-words briefs for Creator Outreach (Term 2 mid-term build, from the Drive folder linked in a Nexus announcement) and Account Signal Monitor (final examination problem statement, emailed 10 Oct). Movie Match note corrected to "starter build". Phlatbot brief (AI MRS build) not found in Nexus, Gmail or Drive; origin note kept. Section renamed "Source case from Mesa".
- Why: owner said the briefs sit in announcements and emails; searched Nexus notifications and announcements, Gmail and Drive.
- How: read the PDFs, updated projects/_source/make_projects.py, regenerated and re-published. Originals not republished.

## 2026-12-08 - Build skill: make sense, not just pass
- What: new ground rule in mesa-ai-build-checks-and-guardrails: checks, guardrails, evals and tests are mandatory for making sense and being explainable, not for all passing. Eval target in part-b.md reworded (failures fixed or understood, no tuning to go green). Doc headline and parts table updated; zip rebuilt.
- Why: owner's rule: the crux is sense, not a green board.
- How: edited SKILL.md, references/part-b.md and docs spec, re-published with publish_to_repo.py.
