---
name: "build-documentation"
description: "Use when the user wants a shareable, living doc for a bot, agent, skill, automation or app they built: a Mondae-style page (why, how, component map, stack, parts, checks, replicate, open items) plus a markdown README and, for skills, the install zip. Triggers: 'document this build', 'make a Mondae doc', 'write the why and how doc', 'doc I can share'."
---

# Build documentation

Turn something the user built (a bot, an agent, a skill, a build, an automation system) into a documentation page in the style of the Mondae doc: a single scrolling page that explains **why it exists, how it works, what is in it, how to replicate it, and what is still open**. The page is a living document. It is updated when the thing changes, not rewritten.

## What you produce (the bundle)

1. **The page**: a self-contained HTML page, published as an artifact. Built from a JSON spec with `assets/render_doc.py` so the look never changes and a new subject is only a new spec.
2. **A markdown version** of the same content (`README.md`), made by the same script with `--md`. For GitHub, a repo `docs/` folder, or anywhere HTML is not welcome.
3. **For a skill: the installable zip** (`.skill`), made with `scripts/package_bundle.py`. A published page cannot host or embed an archive, so the zip is delivered as a file (and committed to the repo if the user has one).
4. **A commit in the skills repo** holding the source, the zip and the docs (see "Skills repo on GitHub").
5. **For a bot, agent or build: a copy-paste rebuild prompt** inside the page (the "Replicate this" section). See "Replicate this, by subject type" below.

## Workflow

1. **Identify the subject and its type.** bot, agent, skill, build (app) or system (several tasks working together, like Mondae). If it is unclear, pick the closest and say so in one line. Do not interview the user.
2. **Read the real thing. Never document from memory.** Skill: read every file in its folder. Build: read the repo (README, AGENTS.md or CLAUDE.md, CHANGELOG, PROJECT_CONTEXT, guardrails file). Bot or agent: read its prompt, tools and config. System: read each task's stored prompt and the memory files it writes. If the user's memory or past chats hold decisions and incidents about it, search them first and fold them in.
3. **Test before you claim.** Run what can be run (a skill's scripts, a build's smoke test, a bot's happy path). Every statement on the page is one of: verified now, taken from a file you read, or marked **unverified**. Never invent a number, a cadence or a result.
4. **Choose the sections** from `references/section-guide.md` (it lists what each section must answer and which are mandatory for each subject type).
5. **Write the spec** (`references/spec-schema.md`) as a JSON file. One block type per kind of content: steps, cards, table, swim-lane map, callout, list, prompt.
6. **Render**: `python3 assets/render_doc.py spec.json out.html --md README.md`.
7. **Check the page** (see Checks below), then **publish** it as a hand-built artifact (list the artifact types first; no listed type fits this page). Keep the same artifact for later updates.
8. **Deliver the bundle**: the page link, `README.md`, and for a skill the `.skill` zip via the file-sending tool. Always give the page link in the reply, because the user may only see files.
9. **Scrub personal details before anything is shared** (see "Sharing and PII"), then **upload to the skills repo** (see "Skills repo on GitHub" below) and say the repo link and commit in one line.

## Replicate this, by subject type

- **Bot, agent, build, system**: one prompt block that rebuilds it from scratch in a fresh project. It starts with what to connect first, asks for the placeholders (names, accounts, keys by name only), lists the parts to build with their cadence or trigger, the standing rules, and the shared state. Followed by numbered setup steps (connect tools, fresh project, paste, answer questions, review the summary, check approval settings, watch the first week). Mondae's "Replicate this" section is the model.
- **Skill**: replicating means installing the files, not pasting a prompt. The section holds: (a) install steps for the zip (download the `.skill` file, add it where the user's app takes skills, check it appears in the skill list, test with the trigger phrase); (b) the file tree with sizes; (c) each `.md` file as a copyable block (`SKILL.md` and every reference file) so it can be recreated by hand; (d) a short rebuild prompt as a fallback ("create a skill named X with these files"); (e) an **owner profile** note: which lines hold personal names, accounts and links, so the person copying edits one block.
- Never put keys, tokens, passwords or personal data in any of these. Names of environment variables only.

## Sharing and PII

A doc, a zip and a repo are all shared artifacts, so they must not carry the owner's personal details. Before publishing a copy that others will see:

- Run `python3 scripts/scrub_pii.py <src> <dst>` on every skill folder, spec and page to make a shareable edition, then `python3 scripts/scrub_pii.py --check <dst>` until it prints `clean`. Edit `RULES` in the script for the owner first (full name, first name, GitHub user, private doc ids and links, employers, cities, emails, and the names of colleagues, mentors, instructors and clients).
- Things the script cannot know: names it has no rule for, screenshots, third-party material the owner has no right to share (course content, client data), private links to other artifacts. Read the result once and list what remains under Open items.
- Ownership and feedback: the shareable edition may carry the owner's name as creator and a feedback route, set with `creator`, `feedback_url` and `feedback_email_rev` in the spec (see `references/spec-schema.md`) and a one-line credit under the title of each `SKILL.md`. Use only what the owner chose to expose. Prefer the repo's Issues page; if the owner gives an email, store it reversed so it is not plain text in the page.
- Open items stay in the private edition. They hold unresolved decisions, personal preferences and incidents, so the shareable edition drops the Open items section (and any incident callout) unless the owner says to keep it.
- The owner's own private copy keeps the real details. Only the shareable edition is scrubbed. Say which is which in the reply and never replace the private one with the scrubbed one.
- Public pages: before editing or republishing one, check what it already exposes (full name, third parties, internal ids) and tell the owner.

## Skills repo on GitHub

Every documented skill (and build) is also kept in one maintained repo so the zips, sources and docs live together and can be shared.

- **Owner profile:** repo `Vishweshwar-Mesa/claude-skills`, public, with the course's OK confirmed by the owner on 2026-12-08. Never commit personal details, account ids, emails or real task prompts: use `{{PLACEHOLDER}}` templates. Change this line when the skill is reused by someone else.
- **Layout:** `skills/<name>/` (source), `dist/<name>.skill` (zip), `docs/<name>/` (`doc.spec.json`, `index.html`, `README.md`), root `README.md` (index table), `AGENTS.md`, `CLAUDE.md`, `CHANGELOG.md`, `docs/PROJECT_CONTEXT.md`.
- **How to upload:** clone the repo (create it first if missing; check the owner's repo list before creating). Run `python3 scripts/publish_to_repo.py <repo_dir> <folder> <doc.spec.json> [--kind skill|bot|agent|project]` (default skill). Skills go to `skills/`, `dist/` and `docs/`; bots and agents each get their own folder `bots/<name>/` or `agents/<name>/` with the page and README in a `doc/` subfolder. It copies the files, renders the docs and rebuilds the three-table index, and it is safe to re-run on a folder already inside the repo. To start a new bot or agent from the template, run `python3 scripts/publish_to_repo.py <repo_dir> --new bot|agent <name>`. For anything with accounts or credentials, keep logic in the files and every personal value as a `{{PLACEHOLDER}}` listed in `config.example.json`; real `config.json` is git-ignored. Then, in this order: (1) add a dated entry to `CHANGELOG.md` (what, why, how) and update `docs/PROJECT_CONTEXT.md`; (2) scan the diff for keys, tokens, emails and private links; (3) commit with a message that says what changed and why; (4) push; (5) confirm local and remote match.
- **Updating a skill:** change the skill, update its spec (new Open items line, new date), run the same script, same five steps. Never edit generated `index.html` or `README.md` by hand.
- **Mondae and other non-skill docs:** keep a `docs/<name>/README.md` with the artifact link; copy the spec only if one exists.
- **If git or the repo is not reachable:** say so in one line, still deliver the files, and list the git step under Open items.

## Checks before publishing

- **Honesty**: gaps and unverified items are listed under Open items, not hidden. Incidents and fixes are logged with dates.
- **Privacy**: scan the spec for keys, tokens, emails, phone numbers, private links, other people's names and company-sensitive figures. If the page will be public or shared, tell the user what is in it and let them decide. Course or employer material (playbooks, answer keys, internal numbers) needs the owner's say-so before it goes in a shareable page.
- **Render check**: load the page in a headless browser, confirm no console errors, the nav links jump, the diagram shows, and both themes are readable (the page follows the system theme and has a Theme button). Look at a screenshot.
- **Fresh-reader test**: could someone who has never seen the project understand why it exists, what it does and how to rebuild it from the page alone? If not, fix the page.

## Updating a doc that exists

Read the current spec or page first. Change only what changed. Update the "Last updated" date, add a dated line to Open items or the change list, move closed items to done. Do not rewrite sections that are still true. If the artifact was shared, republish the same artifact.

## Files

- `assets/render_doc.py`: spec to HTML (and `--md` for markdown).
- `scripts/package_bundle.py`: skill folder to `.skill` zip, with checks.
- `scripts/scrub_pii.py`: makes the shareable, scrubbed edition and checks for leftovers.
- `scripts/publish_to_repo.py`: files a skill, bot or agent into a local clone of the shared repo (one folder each), builds the zip for skills, renders the docs and rebuilds the index. `--new` scaffolds a bot or agent.
- `references/section-guide.md`: which sections, what each must answer, per subject type.
- `references/spec-schema.md`: every spec field and block type.

## Always sync the GitHub repo (mandatory, never ask)
Whenever this skill, or any bot or agent of the same owner, is created or changed (SKILL.md, scripts, references, config templates, a scheduled-task prompt, or its doc), finish the job in the same turn without asking or waiting for a confirmation: update the repo copy, regenerate the doc page and install zip with `build-documentation` (`publish_to_repo.py`), run the personal-details check, add a dated CHANGELOG.md entry and update docs/PROJECT_CONTEXT.md, commit, push, and check the live page opens. Never say it is done, and never answer "yes" to "is it updated?", until the push has actually happened. For a brand-new skill, bot or agent (not an update), ask the owner once whether to add it to the repo; on yes, file it the same way (publish_to_repo.py, doc page, zip, landing page, CHANGELOG, push, verify). No weekly check is needed: this runs whenever something new is created. If something blocks the push, say exactly what is blocked and what the owner must do.
