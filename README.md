# Skills

Created by Vishweshwar Gupta Komaravelli. Feedback and issues: https://github.com/Vishweshwar-Mesa/claude-skills/issues

My Claude skills, with a Mondae-style doc for each (why, how, component map, stack, tests, replicate, open items).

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
| `mondae` | Ten scheduled cloud tasks that watch school LMS, email, calendar and meeting notes and send one digest. | [doc](bots/mondae/README.md) · [page](bots/mondae/index.html) · [task templates](bots/mondae/tasks/README.md) |

## Agents
None filed here yet. Each agent gets its own folder under `agents/<name>/` with a README and a doc page, the same way skills and bots do.

## Install a skill
Download `dist/<name>.skill`, then add it in your Claude app under Settings, Skills. Each doc has a Replicate section with the exact steps and the files.

## Update rules
See `AGENTS.md`. Every change updates `CHANGELOG.md` and `docs/PROJECT_CONTEXT.md` first, then commits and pushes.
