# Project context
Creator: Vishweshwar Gupta Komaravelli. Feedback: GitHub Issues on this repo.
Purpose: a maintained collection of Claude skills, each with a doc page (why, how, files, tests), a README and an install zip.
State (2026-12-08): 5 skills. Owner profile blocks in each SKILL.md hold placeholders: edit them before use.
Next: first real update through publish_to_repo.py. Repo is public with the course's OK (confirmed by the creator 2026-12-08). Bot task templates live in bots/mondae/tasks with placeholders from bots/mondae/config.example.json.

Layout: skills/<name> (source), dist/ (install zips), docs/<name>/ (generated docs), bots/<name>/ (bot docs), agents/<name>/ (none yet). Added bots/mondae 2026-12-08.

Add a thing: `publish_to_repo.py . <folder> <spec> --kind skill|bot|agent`, or `--new bot|agent <name>`. Templates in bots/_template and agents/_template.

Landing page: index.html at the root (built by publish_to_repo.py) lists every doc. Served by GitHub Pages once enabled in Settings > Pages (branch main, folder /root): https://vishweshwar-mesa.github.io/claude-skills/ . Doc pages work as plain web pages (download fallback in render_doc.py).

HARD RULE: any change to a skill, bot or agent must be synced here in the same turn (docs, zip, CHANGELOG, this file, commit, push, verify live page). No asking, no claiming done before the push.

Projects (portfolio): projects/<name>/doc/ holds each case study; generator source in projects/_source/make_projects.py. Public repos only; owner excluded expense-dashboard, broke-meter and chakhanasnacks. Private repos (portkey-passport-site, all-in-capital-screener, sprinto-outreach-agent, freshroots-demand-planning) are not filed until the owner makes them public.

- 2026-12-08: four project pages carry a 'Source case on Mesa Nexus' section (own-words summary + list of Nexus items). Original case files and answer keys intentionally not published. Phlatbot, Movie Match, Creator Outreach and Signal Monitor have no mapped Nexus case yet.
- 2026-12-08: Case mapping confirmed from Nexus: T1 C01 Meera, C02 Kargo, C03 Aangan, C04 Chief of Staff (Mondae); T2 C01 Freshroots and C02 Sprinto (private repos), C03-05 All In Capital (private).
- 2026-12-08: origin notes added to the four builds with no Nexus case.
- 2026-12-08: briefs added for Creator Outreach and Signal Monitor; Phlatbot brief not found; Movie Match is a starter build.
- 2026-12-08: build skill rule 'make sense, not just pass' added (SKILL.md ground rules, part-b evals target). Owner must re-upload the .skill (Settings > Skills).
- 2026-12-10: dist/*.skill and skills/manifest.json are now built by the Package skills Action (.github/workflows/package-skills.yml) on every push to skills/**, committed by github-actions[bot] with [skip ci]. Edit only under skills/<name>/; never edit a skill in a Claude account. Pull before editing. publish_to_repo.py still writes dist zips locally, but the Action's output replaces them on the next push.
- 2026-12-14: build skill now creates docs/DESIGN.md (default design for every build; "no UI" line for pure automations). Source in skills/mesa-ai-build-checks-and-guardrails; the Action rebuilds dist and the manifest.
- 2026-12-14: output shape rule added to the build skill (two documents only; the prompt is one code block in Document 1; no separate prompt file).
- 2026-12-15: build skill now has EXISTING PROJECT MODE, UPDATE IN PLACE / NO SLOP and 4d credit and model optimization; design-inspiration has an existing design check. Doc pages re-rendered.
- 2026-12-15: build skill step 4b extended with a cost vs return block and a tool analytics block on the dashboard (review_events table, accept/edit/reject, early kill-switch rate, eval pass rate); doc page, spec and package re-synced.
- 2026-12-15: key security block added to the build skill (SECURITY.md, placeholder .env, secret scanning, safe testing, leak response).
- 2026-12-22: new skill mesa-voice-agent-exam (Bolna voice exam, MRS 4) added under skills/; build skill got a VOICE AGENTS routing line. Doc page not yet rendered. The exam repo itself must be public; the skill forbids keys in any repo and ships scan_secrets.py. Sources the skill could not see: Mesa bot username, student code, Sandbox API contract (domain pack is released on exam morning).
