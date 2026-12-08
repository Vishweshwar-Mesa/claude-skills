# build-documentation: skill doc

> Skill collection · skill · documentation

**build-documentation turns a bot, agent, skill or build into a Mondae-style page, a README and, for skills, an install zip.**

the owner's Mondae doc explains why a system exists, how it works, what is in it, how to copy it and what is open. This skill makes that repeatable: it reads the real thing, tests what it can, writes a JSON spec, and renders the same page every time. A new subject is only a new spec.

**5** Files | **11** Standard sections | **9** Block types | **3** Outputs

## Why this exists

A doc written by hand drifts, differs every time and stops getting updated. This skill fixes the shape and the process.

| Job | Status | How |
|---|---|---|
| Produce a Mondae-style page for any bot, agent, skill, build or system | built | `render_doc.py` turns a JSON spec into the page. |
| Produce the same content as markdown | built | `--md` writes a README from the same spec. |
| Package a skill as an installable zip | built | `package_bundle.py` checks the front matter and zips one top folder. |
| Keep claims honest | built | Every statement is verified, read from a file, or marked unverified. |
| Update a living doc without rewriting it | partial | Rule is written; first real update not yet done. |
| Publish and share automatically | gap | Publishing is a manual step; sharing is the owner's call. |

## How it works

1. **Identify the subject and its type.**: bot, agent, skill, build or system. No interview.
2. **Read the real thing.**: Every file of the skill, the repo's docs, the bot's prompt, each task's stored prompt. Past chats and memory for decisions and incidents.
3. **Test before claiming.**: Run what can be run. Mark the rest unverified.
4. **Write the spec.**: Sections from the guide, blocks from the schema.
5. **Render the bundle.**: Page, README, and for a skill the zip.
6. **Check, publish, deliver.**: Headless render check, privacy scan, fresh-reader test, then publish and send the files.

## Component map

| Actor | Role | Stage | What it does |
|---|---|---|---|
| User | Owner | Trigger | Asks for a doc of a bot, agent, skill, build |
| Claude | Reader | Input | Reads the real files, runs what can run |
| Section guide | Rules | Context | 11 sections, mandatory per subject type |
| Spec + renderer | Code | Processing | JSON spec to HTML and markdown |
| Packager | Zip | AI | Skill folder to .skill, front matter checked |
| Review gate | Owner | Output | Reads the page, decides if and where to share |

## Tech stack

| File | Role |
|---|---|
| `SKILL.md` | Workflow, bundle definition, replicate rules, checks |
| `assets/render_doc.py` | Spec to HTML page and markdown. Escapes all text. Page loads only Google Fonts from outside |
| `scripts/package_bundle.py` | Skill folder to `.skill` zip, with checks |
| `references/section-guide.md` | Which sections, what each must answer, per subject type |
| `references/spec-schema.md` | All fields and block types |

- **A page cannot host the zip**: Published pages cannot embed or download archives, so the zip travels as a file and the page shows install steps and file blocks.
- **Page is hand-built, not a typed artifact**: No listed artifact type matches this page, so it is published as a hand-built HTML artifact, like Mondae.
- **Diagrams are static**: The swim-lane map is generated SVG from the spec, not an editable canvas.

## Review and test, 2026-12-08

| Test | Result |
|---|---|
| Renders this page and the other three skill docs from specs | pass |
| Markdown output generated for each | pass |
| Zip packager on all four skills: one top folder, valid zip | pass |
| Headless browser render of all four pages, dark and light: no console errors, no sideways scroll, map and copy buttons present | pass |

## Replicate this

A skill is replicated by installing its files, not by pasting a prompt. Everything needed is below, and the zip is the fastest route.

1. **Get the zip.**: Download `build-documentation.skill` from the file card in the chat where it was delivered, or from the repo if it was committed there. It is a zip with one folder, `build-documentation/`, holding `SKILL.md` and any reference files and scripts.
2. **Add it as a skill in your own Claude account.**: Skills are added in the app's Settings, in the Skills area (the menu wording differs between web, desktop and mobile). Do not attach it to a project as a file: that does not install it.
3. **Check it is listed and enabled.**: Open the skill list and look for `build-documentation`. If your organisation restricts skills, the upload may be blocked there.
4. **Test it with its trigger.**: Say "make a Mondae-style doc for my <bot, agent, skill or build>". It should read the files, ask nothing, and produce a spec, a page and a README.
5. **Edit the owner profile.**: Open the skill and change the personal lines (names, accounts, default stack) to yours before relying on it.

| File in the zip | Size |
|---|---|
| SKILL.md | 10,100 bytes |
| assets/render_doc.py | 24,759 bytes |
| references/section-guide.md | 5,001 bytes |
| references/spec-schema.md | 2,891 bytes |
| scripts/package_bundle.py | 1,948 bytes |
| scripts/publish_to_repo.py | 3,521 bytes |
| scripts/scrub_pii.py | 3,294 bytes |

**All files, built into this page.** Download the zip, or open any file and copy it.

Files in `build-documentation.skill` (full text is in the HTML page and in `skills/build-documentation/` in the repo):

- `SKILL.md`
- `assets/render_doc.py`
- `references/section-guide.md`
- `references/spec-schema.md`
- `scripts/package_bundle.py`
- `scripts/publish_to_repo.py`
- `scripts/scrub_pii.py`

**Fallback rebuild prompt** (paste into a fresh chat if neither the zip nor the files can be used):

```text
Create a Claude skill named "build-documentation" with the files listed above. Write SKILL.md exactly as in the blocks on this page (front matter name and description first), keep the folder structure, then package it as a .skill zip with one top folder and send it to me. Do not shorten any file. Tell me which lines hold personal names or accounts so I can edit them.
```

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
