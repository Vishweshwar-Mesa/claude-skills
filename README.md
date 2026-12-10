# Skills, bots and agents

**Open the docs: https://vishweshwar-mesa.github.io/claude-skills/** (one page per skill, bot and agent, no file browsing).

Created by Vishweshwar Gupta Komaravelli. Feedback and issues: https://github.com/Vishweshwar-Mesa/claude-skills/issues

Each thing lives in its own folder with a Mondae-style doc (why, how, component map, stack, tests, replicate). Add one by running the build-documentation skill, never by hand-editing generated docs.

## Skills
| Skill | What it does | Docs | Install | Updated |
|---|---|---|---|---|
| `build-documentation` | build-documentation turns a bot, agent, skill or build into a Mondae-style page, a README and, for skills, an install zip. | [doc](docs/build-documentation/README.md) · [page](docs/build-documentation/index.html) | [zip](dist/build-documentation.skill) | 2026-12-08 |
| `design-inspiration` | design-inspiration stops generic UI by finding real references first and agreeing a direction before any code. | [doc](docs/design-inspiration/README.md) · [page](docs/design-inspiration/index.html) | [zip](dist/design-inspiration.skill) | 2026-12-08 |
| `mesa-ai-build-checks-and-guardrails` | This skill makes every Mesa AI case or build work through the same nine checks, five pre-build steps and one components map before any code is written. | [doc](docs/mesa-ai-build-checks-and-guardrails/README.md) · [page](docs/mesa-ai-build-checks-and-guardrails/index.html) | [zip](dist/mesa-ai-build-checks-and-guardrails.skill) | 2026-12-10 |
| `skill-breakdown` | This skill reads a Claude skill you did not write and tells you what it is, what it promises, what is broken and what looks dangerous, before you install it. | [doc](docs/skill-breakdown/README.md) · [page](docs/skill-breakdown/index.html) | [zip](dist/skill-breakdown.skill) | 2026-12-08 |
| `website-breakdown` | website-breakdown turns any site into a clickable inventory of its motions and interactions, so you pick what to copy and get a build prompt for it. | [doc](docs/website-breakdown/README.md) · [page](docs/website-breakdown/index.html) | [zip](dist/website-breakdown.skill) | 2026-12-08 |

## Bots
| Bot | What it does | Docs |
|---|---|---|
| `mondae` | Mondae is a personal automation system: ten scheduled tasks that watch a school LMS, email, calendar and meeting notes and send one digest. It runs as scheduled cloud tasks, so there is no code to install here. | [doc](bots/mondae/README.md) · [page](bots/mondae/index.html) · [templates](bots/mondae/tasks/README.md) |

## Agents
None filed here yet. Each gets its own `agents/<name>/` folder.

## Projects
| Project | What it does | Docs |
|---|---|---|
| `aangan-inbound-calls-agent` | An AI voice agent answers every call to an interior design firm, qualifies the caller, and hands the right people a booked consultation, a brief and a CRM deal. | [doc](projects/aangan-inbound-calls-agent/doc/README.md) · [page](projects/aangan-inbound-calls-agent/doc/index.html) |
| `account-signal-monitor` | A monitor that watches 50 target accounts daily, finds verified trigger events in the news, ranks each account from 1 to 10, and emails a Hot List every morning. | [doc](projects/account-signal-monitor/doc/README.md) · [page](projects/account-signal-monitor/doc/index.html) |
| `franchise-engine` | An engine that screens franchise applicants, enforces a never-two-stores-in-one-pin rule and territory limits, and explains every decision in a reason ledger. AI explains; it never decides. | [doc](projects/franchise-engine/doc/README.md) · [page](projects/franchise-engine/doc/index.html) |
| `glowleaf-creator-outreach` | Upload a creator roster and every creator gets an invitation, replies are handled within approved fees, and each invitation ends as confirmed, declined, no response or escalated. | [doc](projects/glowleaf-creator-outreach/doc/README.md) · [page](projects/glowleaf-creator-outreach/doc/index.html) |
| `kargo-hr-dashboard` | A ranked-shortlist tool that scores CVs against a rubric built from past best hires, explains each score with evidence, and never sends anything without a human confirming. | [doc](projects/kargo-hr-dashboard/doc/README.md) · [page](projects/kargo-hr-dashboard/doc/index.html) |
| `meera-voice-bot` | A Telegram bot that turns a raw note into a LinkedIn post draft in the writer's own voice, and refuses to draft anything not worth posting. | [doc](projects/meera-voice-bot/doc/README.md) · [page](projects/meera-voice-bot/doc/index.html) |
| `movie-match` | A movie and series matchmaker for two people who can never agree: each answers independently, both swipe, and a match shows exactly where to stream it in India. | [doc](projects/movie-match/doc/README.md) · [page](projects/movie-match/doc/index.html) |
| `phlatbot` | A flat-search helper that captures each flatmate's constraints, filters listings with plain rules, and runs a blind vote. It never picks a flat for them. | [doc](projects/phlatbot/doc/README.md) · [page](projects/phlatbot/doc/index.html) |

## Updating a skill
Edit only under `skills/<name>/`, commit, push to `main`. The `Package skills` GitHub Action does the rest: it checks every `SKILL.md` (frontmatter `name` and `description` present, `name` equal to the folder name), rebuilds `dist/<name>.skill` as a deterministic zip with the skill folder at the top level, removes zips of deleted skills, rewrites `skills/manifest.json` (name, description, sha256 of the zip, last-updated commit date), adds the Download link and last-updated date to the doc pages and landing cards, and commits the result back as `github-actions[bot]` with `[skip ci]`.

- Never edit a skill directly in a Claude account. The repo is the source; an account only receives a packaged `.skill`.
- Pull before you edit, because the bot pushes to `main`.
- To pull into another account: read `skills/manifest.json` (raw: https://raw.githubusercontent.com/Vishweshwar-Mesa/claude-skills/main/skills/manifest.json), compare each `sha256` with the one you already installed, and download only the `dist/<name>.skill` that changed.
- If the build fails, the Actions log names the `SKILL.md` and the missing or mismatched field.

## Install a skill
Download `dist/<name>.skill`, then add it in your Claude app under Settings, Skills. Each doc has a Replicate section with the exact steps and the files.

## Reuse a bot or agent
Copy its folder, copy `config.example.json` to `config.json` (git-ignored), fill the `{{PLACEHOLDER}}` values, and follow its README. Real accounts, ids and keys never go in this repo.

## Update rules
See `AGENTS.md`. Every change updates `CHANGELOG.md` and `docs/PROJECT_CONTEXT.md` first, then commits and pushes.
