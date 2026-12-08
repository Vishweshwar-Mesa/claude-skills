# Changelog
## 2026-12-08 (later)
- Added `bots/mondae/` (scrubbed doc page and README) and Bots and Agents sections in the root README.
- Why: skills, bots and agents are filed separately, one folder each. How: copied the scrubbed Mondae page, personal-detail check clean; task prompts left out on purpose.
## 2026-12-08
- Added five skills with docs and zips: design-inspiration, mesa-ai-build-checks-and-guardrails, website-breakdown, build-documentation, skill-breakdown.
- skill-breakdown gained bundle mode after a test on a real case pack: scans hidden .claude folders, nested zips, AGENTS.md, CLAUDE.md and project settings.
- How: specs rendered by render_doc.py; zips by package_bundle.py; personal details other than the creator credit removed with scrub_pii.py; open items kept out of the shared edition.
