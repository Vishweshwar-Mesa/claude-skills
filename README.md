# Skills, bots and agents

**Open the docs: https://vishweshwar-mesa.github.io/claude-skills/** (one page per skill, bot and agent, no file browsing).

Created by Vishweshwar Gupta Komaravelli. Feedback and issues: https://github.com/Vishweshwar-Mesa/claude-skills/issues

Each thing lives in its own folder with a Mondae-style doc (why, how, component map, stack, tests, replicate). Add one by running the build-documentation skill, never by hand-editing generated docs.

## Skills
| Skill | What it does | Docs | Install | Updated |
|---|---|---|---|---|
| `build-documentation` | build-documentation turns a bot, agent, skill or build into a Mondae-style page, a README and, for skills, an install zip. | [doc](docs/build-documentation/README.md) · [page](docs/build-documentation/index.html) | [zip](dist/build-documentation.skill) | 2026-12-08 |
| `design-inspiration` | design-inspiration stops generic UI by finding real references first and agreeing a direction before any code. | [doc](docs/design-inspiration/README.md) · [page](docs/design-inspiration/index.html) | [zip](dist/design-inspiration.skill) | 2026-12-08 |
| `mesa-ai-build-checks-and-guardrails` | This skill makes every Mesa AI case or build pass the same nine checks, five pre-build steps and one components map before any code is written. | [doc](docs/mesa-ai-build-checks-and-guardrails/README.md) · [page](docs/mesa-ai-build-checks-and-guardrails/index.html) | [zip](dist/mesa-ai-build-checks-and-guardrails.skill) | 2026-12-08 |
| `skill-breakdown` | This skill reads a Claude skill you did not write and tells you what it is, what it promises, what is broken and what looks dangerous, before you install it. | [doc](docs/skill-breakdown/README.md) · [page](docs/skill-breakdown/index.html) | [zip](dist/skill-breakdown.skill) | 2026-12-08 |
| `website-breakdown` | website-breakdown turns any site into a clickable inventory of its motions and interactions, so you pick what to copy and get a build prompt for it. | [doc](docs/website-breakdown/README.md) · [page](docs/website-breakdown/index.html) | [zip](dist/website-breakdown.skill) | 2026-12-08 |

## Bots
| Bot | What it does | Docs |
|---|---|---|
| `mondae` | Mondae is a personal automation system: ten scheduled tasks that watch a school LMS, email, calendar and meeting notes and send one digest. It runs as scheduled cloud tasks, so there is no code to install here. | [doc](bots/mondae/README.md) · [page](bots/mondae/index.html) · [templates](bots/mondae/tasks/README.md) |

## Agents
None filed here yet. Each gets its own `agents/<name>/` folder.

## Install a skill
Download `dist/<name>.skill`, then add it in your Claude app under Settings, Skills. Each doc has a Replicate section with the exact steps and the files.

## Reuse a bot or agent
Copy its folder, copy `config.example.json` to `config.json` (git-ignored), fill the `{{PLACEHOLDER}}` values, and follow its README. Real accounts, ids and keys never go in this repo.

## Update rules
See `AGENTS.md`. Every change updates `CHANGELOG.md` and `docs/PROJECT_CONTEXT.md` first, then commits and pushes.
