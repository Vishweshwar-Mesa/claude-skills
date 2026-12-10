# Skills repo: rules for any Claude session
- One folder per skill in `skills/`, zips in `dist/`, docs in `docs/<name>/` (generated; never hand-edit index.html or README.md there).
- To add or update a skill: use the `build-documentation` skill, run `python3 skills/build-documentation/scripts/publish_to_repo.py . <skill_folder> <doc.spec.json>`.
- Keep the creator credit and feedback link in each SKILL.md and doc spec. Run `scripts/scrub_pii.py --check` before anything is shared. Open items stay in the private edition.
- Before installing a skill from anywhere else, run it through `skill-breakdown` (it also scans whole case packs and repos).
- Every change: add a dated entry to CHANGELOG.md (what, why, how), update docs/PROJECT_CONTEXT.md, scan the diff for secrets, commit, push.
- Public repo. The creator confirmed on 2026-12-08 that the course and its instructor are fine with `mesa-ai-build-checks-and-guardrails` being maintained publicly. Still never commit personal details, account ids, emails or real task prompts: use the `{{PLACEHOLDER}}` templates in `bots/mondae/`.
- HARD RULE (owner, 2026-12-08): any update to a skill, bot or agent also updates this repo in the same turn (source, docs, zip, CHANGELOG, PROJECT_CONTEXT, commit, push, verify the live page). Never ask, never claim done before pushed.
- NEW things: whenever the owner creates a new skill, bot or agent, ask once whether to add it to this repo (doc page, zip, landing page included). Updates to existing ones need no asking. No scheduled check.
- Packaging (2026-12-10): never hand-edit dist/*.skill or skills/manifest.json; the Package skills Action rebuilds them on every push to skills/**. Edit only under skills/<name>/, pull before editing, never edit a skill inside a Claude account.
