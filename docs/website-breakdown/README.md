# website-breakdown: skill doc

> Skill collection · skill · web design

**website-breakdown turns any site into a clickable inventory of its motions and interactions, so you pick what to copy and get a build prompt for it.**

Give it a URL, or a URL plus a screenshot of one effect. It reads the site's real source, walks every page, records each behaviour with exact numbers, builds an interactive explorer with highlighted hotspots, then researches libraries and writes one Claude Code build prompt for the items you tick. It copies techniques, never content.

**10** Files | **3** Modes | **82** Items in the example | **0** Console errors in test

## Why this exists

"I want that effect from that site" usually ends in guessing. This skill replaces guessing with the site's own numbers.

| Job | Status | How |
|---|---|---|
| Break a whole site down page by page | built | Phase 1: scope, fingerprint stack, read JS and CSS, walk every page, fill the inventory. |
| Break down one part from a screenshot or clip | built | Focus mode: locate, capture states, read source, explain, give code, find similar. |
| Let the user pick what to copy | built | Interactive explorer: tick items, highlighted hotspots, live demos, Build brief button. |
| Research libraries and write one build prompt | built | Phase 2 after the pick. Gating rules, themes and fallbacks included. |
| Re-run on a new site without code changes | built | A new site is a new inventory JSON. The template does not change. |
| Check a live site end to end today | unverified | Only the build pipeline was tested today, not a fresh capture of a real site. |

## How it works

1. **Scope.**: List every internal page from nav, footer and sitemap. Mark each "live + source", "live" or "not opened". Never claim a page was inspected if it was not.
2. **Fingerprint the stack.**: Script and style URLs, framework markers and libraries on `window` (gsap, ScrollTrigger, Lenis, THREE, Swiper).
3. **Read the real source.**: Fetch each JS and CSS file through the browser and pull scroll handlers, observers, easings, keyframes, media gates and storage keys.
4. **Walk every page live.**: Scroll in steps, screenshot each screen, hover and click everything, then resize to phone width.
5. **Fill the inventory.**: One item per behaviour, with exact numbers, difficulty, library and search terms. Repeated features are listed once with an `also` list.
6. **Build the explorer and publish it.**: `build_explorer.py` embeds the screenshots, inventory and demos in one HTML page.
7. **Phase 2 on the user's picks.**: Search libraries and write-ups per item, then one Claude Code build prompt for all picked items.

## Component map

| Actor | Role | Stage | What it does |
|---|---|---|---|
| User | Builder | Trigger | Gives a URL, or a URL plus a screenshot |
| Browser | Capture | Input | Opens pages, scrolls, screenshots every state |
| Site source | Evidence | Context | JS, CSS, markup: exact numbers |
| Inventory | Structure | Processing | One JSON item per behaviour, then explorer |
| Claude | Research | AI | Libraries, write-ups, one build prompt |
| Review gate | User | Output | Ticks items, presses Build brief |

## Tech stack

| Tool | Role |
|---|---|
| Browser with a JS tool | Fetches the site's own files and drives the walk. The shell is usually blocked from arbitrary sites |
| Python and Pillow | `build_explorer.py` embeds screenshots as JPEG (max 1200 px, quality 72) and fills the template |
| Explorer template, demos.js, demos.css | The viewer and live demos for common motion types |
| Web search | Phase 2 library and reference research |
| Artifact publishing | Hosts the explorer page |

- **Needs a browser**: Capture needs a signed-in-capable browser session. Sites that block automation stop that page, and it is reported, not worked around.
- **Login pages are out of scope**: Unless the user is signed in and asks.
- **Explorer size**: Screenshots are embedded as base64, so the page grows with the number of screens. The 63-placeholder test came to 1.35 MB.
- **Copy rules**: Never copy a site's text, images, logos or brand. Copy the technique.

## Review and test, 2026-12-08

| Test or check | Result |
|---|---|
| Build the explorer from the bundled 82-item example with 63 placeholder screens | pass |
| Open it in a headless browser: no console errors, title and content present | pass |
| All 82 items have the required fields (what, spec, difficulty, lib, search) | pass |
| Docs and script agree on the SHOTS format (`group` key), before the v2 fix | fail |
| Same check after the v2 fix | pass |
| Fresh capture of a real site | unverified |

> **Fixed in v2:** the schema file and the build script did not mention the `group` key the skill relies on, and the description lacked the trigger phrases. Added both, added `assets/smoke_test.py` (this test as a script), and a note that the bundled example analyses a real third-party site.

## Replicate this

A skill is replicated by installing its files, not by pasting a prompt. Everything needed is below, and the zip is the fastest route.

1. **Get the zip.**: Download `website-breakdown.skill` from the file card in the chat where it was delivered, or from the repo if it was committed there. It is a zip with one folder, `website-breakdown/`, holding `SKILL.md` and any reference files and scripts.
2. **Add it as a skill in your own Claude account.**: Skills are added in the app's Settings, in the Skills area (the menu wording differs between web, desktop and mobile). Do not attach it to a project as a file: that does not install it.
3. **Check it is listed and enabled.**: Open the skill list and look for `website-breakdown`. If your organisation restricts skills, the upload may be blocked there.
4. **Test it with its trigger.**: Say "break down this site" and give a URL. It should scope the pages, then start capture. To test only the build pipeline, run `python3 assets/smoke_test.py` from the skill folder and expect PASS.
5. **Edit the owner profile.**: Open the skill and change the personal lines (names, accounts, default stack) to yours before relying on it.

| File in the zip | Size |
|---|---|
| SKILL.md | 10,157 bytes |
| assets/build_explorer.py | 2,200 bytes |
| assets/demos.css | 536 bytes |
| assets/demos.js | 15,877 bytes |
| assets/explorer-template.html | 18,674 bytes |
| assets/smoke_test.py | 1,403 bytes |
| examples/tysha.inventory.json | 105,174 bytes |
| examples/tysha.shots.example.json | 6,403 bytes |
| references/extraction-playbook.md | 2,635 bytes |
| references/schema.md | 3,896 bytes |

> **Before sharing:** `examples/tysha.inventory.json` is a technique analysis of a real third-party site. Check you are comfortable publishing it, or replace it with an example of your own.

**All files, built into this page.** Download the zip, or open any file and copy it.

Files in `website-breakdown.skill` (full text is in the HTML page and in `skills/website-breakdown/` in the repo):

- `SKILL.md`
- `assets/build_explorer.py`
- `assets/demos.css`
- `assets/demos.js`
- `assets/explorer-template.html`
- `assets/smoke_test.py`
- `examples/tysha.inventory.json`
- `examples/tysha.shots.example.json`
- `references/extraction-playbook.md`
- `references/schema.md`

**Fallback rebuild prompt** (paste into a fresh chat if neither the zip nor the files can be used):

```text
Create a Claude skill named "website-breakdown" with the files listed above. Write SKILL.md exactly as in the blocks on this page (front matter name and description first), keep the folder structure, then package it as a .skill zip with one top folder and send it to me. Do not shorten any file. Tell me which lines hold personal names or accounts so I can edit them.
```

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
