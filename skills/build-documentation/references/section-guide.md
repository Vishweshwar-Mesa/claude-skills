# Section guide

The page order follows Mondae: why, then how, then the parts, then the proof, then how to copy it, then what is open. Use the sections that fit the subject; mandatory ones are marked.

| # | Section (nav label) | Answers | bot | agent | skill | build | system |
|---|---|---|---|---|---|---|---|
| 1 | **Why** | What pain exists, for whom, what the real outcome is (not "saves time"), which jobs it does and which it does not yet | M | M | M | M | M |
| 2 | **How** | The loop that runs every time, in numbered steps, in plain words | M | M | M | M | M |
| 3 | **Component map** (swim-lane) | Actor rows by Trigger, Input, Context, Processing, AI, Output, with the human review gate as its own row | M | M | opt | M | M |
| 4 | **Tech stack** | Each tool and its one job, plus limits that shaped the design | M | M | M | M | M |
| 5 | **Parts** (cards) | The tasks, tools, skills or modules, each with trigger or cadence, what it reads and writes | opt | M | M (files) | opt | M |
| 6 | **Jobs to be done** | Table of jobs with status: built, interactive, gap, deleted | opt | opt | opt | opt | M |
| 7 | **Nine checks / 5 pre-build** | The build-checks evidence, applied honestly | opt | opt | opt | opt | opt |
| 8 | **Guardrails** | What fails loudly, what the human approves, kill criteria, cost caps | M | M | opt | M | M |
| 9 | **State and memory** | Files, tables or stores shared between parts, and who writes and reads them | opt | opt | opt | M | M |
| 10 | **Replicate this** | See SKILL.md: prompt block for bot/agent/build/system, install bundle for a skill | M | M | M | M | M |
| 11 | **Open items** | Unresolved items (red dot), closed items with dates (green tick), incidents and fixes | M | M | M | M | M |

M = mandatory, opt = include when it adds something real.

## What each section must contain

**Why.** Start from the person and the pain, with evidence (a number, an incident, a date). State the real outcome. Then a short list of the jobs the thing does, and name at least one job it does not do yet. A hero line at the top says the whole thing in one sentence, with 3 to 4 pills of counts (parts, tools, files, things it never does).

**How.** Numbered steps in the order they happen on every run. Each step: a bold one-line title and one or two sentences. End with where a human stays in control.

**Component map.** One lane per actor. One box per lane in the stage column where it works. 2 to 3 short lines per box, labelled by job, not tool brand. The review gate is a lane of its own. Every box must match something actually built. A map that does not match the build is the most common mistake. For a skill, the map can show: user request, trigger, skill files read, scripts run, output, human review.

**Tech stack.** A table: tool, role. Then 2 to 4 limit cards: limits that changed the design (rate limits, no spend log, needs a desktop app, no API for X).

**Parts.** Cards with index, name, a tag (cloud, device, file, script), the cadence or trigger, a short paragraph, and an `io` line: reads and writes. Retired parts go in one sentence at the bottom with dates.

**Jobs to be done.** Table of job, status pill, how. Status values: built, interactive, gap, deleted. A gap is listed, not hidden.

**Checks.** Reuse the build-checks tables: kill switches, sizing, boundary, each with evidence and Yes or No. Use group rows. Then the 5 pre-build steps, with an honest "where this leaves it" callout.

**Guardrails.** What can fail silently and what makes it fail loudly, the human review point, the cost cap and kill switch, and the owner. A table: guardrail, present / weak / missing, where enforced.

**State and memory.** Table: file or store, used for. Say which part writes and which reads. List retired files separately.

**Replicate this.** Subject-specific, see SKILL.md. Always numbered setup steps first, then the block(s).

**Open items.** Red dot for unresolved, green tick for closed. Each closed item has a date and what fixed it. Incidents get a callout with date, what went wrong, root cause, fix.

## Writing rules

- Plain words. Short sentences. No filler.
- Numbers over adjectives. Dates in ISO form.
- Every claim traceable to a file you read or a test you ran. Otherwise write "unverified".
- Name the owner (one person accountable).
- No keys, tokens, passwords, personal data. Environment variable names only.
- Credit sources of rules (for example a mentor's playbook) once, in the section where they are used.

## Scaling

- A new subject is a new spec file. Never edit the renderer for content.
- Large systems: one page per system, one card per part. If a page passes about 12 parts, group cards under sub-headings by flow.
- Several related subjects: one **hub page** with a section per subject (same template inside each), or one page each plus a hub that links them.
- Keep the spec in the repo (`docs/doc.spec.json`) next to the generated `README.md` so the next update starts from the spec, not from the HTML.
