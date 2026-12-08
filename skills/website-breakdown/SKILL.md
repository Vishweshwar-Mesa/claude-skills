---
name: "website-breakdown"
description: Break any website URL down page by page (every button, scroll, motion, code technique) into a structured inventory plus an interactive explorer, so the user can pick items to copy; then research libraries and write a build prompt. Use for "break down this site", "how is this animation done", "I want to copy X from this website", "website breakdown", or a URL plus a screenshot of one effect.
---

# Website breakdown

*Created by Vishweshwar Gupta Komaravelli. Feedback and issues: https://github.com/Vishweshwar-Mesa/claude-skills/issues*

Use when the user gives a website URL and wants it broken down so they can copy its motions, interactions or UI. Triggers: "break down this site", "how is this animation done", "I want to copy X from this website", "website breakdown".

Three modes. Pick from what the user gives:
- **Whole site** (just a URL): Phase 1 then Phase 2 below.
- **Focus mode** (URL plus a screenshot, screen recording, or a described part such as "the pill that grows into a full-screen image"): break down only that part, in full depth, give the code, and find similar references. See "Focus mode" below.
- Both can be combined: a whole-site breakdown, then focus mode on any item the user points at.

Never assume anything on a page you have not opened. Open and capture every page and section for real; mark anything not opened as "not opened".

Phase 1 produces the inventory and the explorer. Phase 2 starts only after the user has picked items.

## Phase 1: Break it down

1. **Scope.** Fetch the home page and list every internal page from the nav, footer and sitemap. Write the page list into `meta.pages`. Mark each page "live + source", "live" or "not opened". Never claim a page was inspected if it was not.
2. **Fingerprint the stack.** Read the HTML for script and stylesheet URLs, framework markers (`__NEXT_DATA__`, `data-framer`, `webflow`, `astro-island`), and libraries on `window` (gsap, ScrollTrigger, Lenis, THREE, PIXI, Swiper, barba). Record file names and sizes. See `references/extraction-playbook.md`.
3. **Read the real source.** Fetch each JS and CSS file (use the browser's `fetch(url).then(r=>r.text())` through a JS tool, since the shell is usually blocked from the site). Read in slices. Pull out: scroll handlers, IntersectionObservers, rAF loops, easing functions, `@keyframes`, `transition` values, `cubic-bezier` curves, `@media` and `matchMedia` gates, custom properties, event listeners, `aria-*` and focus code, storage keys, WebGL or Web Audio use.
4. **Walk every page live.** For each page: scroll top to bottom in steps, screenshot each distinct screen, hover and click every button, link, tab, slider and form, and open every dialog and menu. Note what changes. Resize to phone width once per page.
5. **Fill the inventory** using `references/schema.md`. One item per button, feature, scroll behaviour and motion. Use exact numbers from the code (durations, easings, thresholds, margins), not adjectives. Put shared engines (smooth scroll, reveal system, cursor, sound, gating) under `page: "global"` and reference them by id from page items, so nothing is described twice.
6. **Be honest about gaps.** If a value was not read from source, say so in `meta` or `tokens.not-extracted`. Never invent a number.
7. **Screenshots and hotspots.** For EVERY page, capture the whole page as a vertical series of screens: scroll one viewport at a time (press PageDown, wait about 1.5 s, screenshot) until the footer. Capture each state of pinned or tabbed sections by clicking them, and open every dialog and step. Save as `shots/<page>/s<i>.jpg`. In `SHOTS.json` give each screen `{label, group, file}`, where `group` is the page name; the explorer shows one tab per group and a scrollable stack of that page's screens. For each item set `shot` (index into SHOTS) and `box` as `[x%, y%, w%, h%]` measured on that screen by looking at it. Items that are system-wide (scroll engine, sound, gating) get no box and the explorer shows a note. Never place a box from memory; look at the screen.
8. **Build the explorer.** (Selecting an item or a hotspot switches to its page tab, scrolls to the screen and spotlights the box in yellow.) Run `python3 assets/build_explorer.py INVENTORY.json SHOTS.json explorer.html --title "<Site> breakdown"`. It embeds the screenshots, the inventory, and live demos for any item whose `demo` key matches a demo in `assets/demos.js`. Add new demos to `demos.js` as `D[n]=function(el){...; return stopFn}` when a new motion type appears.
9. **Publish** the explorer as an artifact (hand-built HTML via the Artifact tool, mode replace if updating). Also offer the inventory JSON as a file. If a doc is wanted, render the inventory as a Claude Doc with one section per page and a table per section (id, name, kind, trigger, what, spec, difficulty).
10. **Hand over** in a few lines: what was covered, what was not, and tell the user to tick items and press "Build brief".

Quality bar: every item has `what`, `spec` with real numbers, `difficulty`, `lib` and `search`. A reader should be able to re-implement it from the item alone.


### Completeness rule (nothing missed, nothing listed twice)
After capturing every screen, walk each screenshot and its text structure and tick off every visible element: corner stamps, fixed badges (for example an awards tab), section labels, header and footer pieces, captions, CTA bars, list rows, counters, menus, phone width. Every element must be an item. If an element repeats with different text or the same code behind it, list it ONCE and add every other place to its `also` array (shot, box, label). Never write "not there" for something visible; if a state could not be captured (form success, sound), say so in `meta.notRead`.

## Phase 2: After the user picks items

The user pastes the brief (or names ids). Then:

1. For each picked item, run web searches using the item's `search` terms plus current year. Look for: maintained libraries, a CodePen, Codrops or GitHub demo, and any prompt or write-up. Prefer official docs and small dependency-free options when the original site used vanilla code.
2. For each item write: recommended approach (library or vanilla), why, the key parameters to copy from the spec, and one link.
3. Write ONE Claude Code build prompt that implements all picked items together. Include the gating rules (reduced motion, `pointer:fine`, mobile), light and dark themes, and fallbacks. Output the prompt only; Claude Code writes the code. Follow any build-flow preferences the user has stored (GitHub repo, context file, deploy target).
4. Never copy the site's text, images, logos or brand. Copy the technique, not the content.

## Focus mode (one part of a site, from a screenshot or clip)

Input: a URL plus a screenshot, a clip, or a text description of one part. Output: a short focused breakdown, working code, and similar references.

1. **Locate it.** Open the URL in a browser. Match the screenshot to the live section (scroll, hover and click until it appears). If it cannot be found, say so and ask for the page or a clearer frame. Do not guess.
2. **Capture it.** Screenshot every state: start, mid-motion, end, hover, active, mobile. For a scroll-driven part, step through scroll positions and note the scroll range where it plays.
3. **Read its real source.** Find the DOM node, then the CSS (keyframes, transitions, clip-path, transforms, custom properties) and the JS (observers, scroll maths, rAF, WebGL) that drives it. Pull exact numbers: durations, easings, thresholds, start and end values. Record which library, if any, powers it.
4. **Explain it** in plain steps: trigger, what changes, in what order, over how long, and how it is gated (reduced motion, pointer, width).
5. **Give the code.** A minimal standalone HTML/CSS/JS reproduction (vanilla unless the original used a library) that runs as is, using the real numbers. Respect gating, light and dark themes. Write original code and use placeholder content, never the site's text, images or brand.
6. **Find similar ones.** Load the `design-inspiration` skill notes and search its sources for the same effect: 21st.dev, Magic UI, Aceternity UI, Codrops, CodePen (GSAP tag), GSAP Showcase, Awwwards, Godly, Land-book, Mobbin, Refero, Dribbble, GitHub. Use queries like `<effect name> scroll codrops`, `site:21st.dev <component>`, `<effect> GSAP ScrollTrigger codepen`. Return 4 to 6 links, each with one line on how close it is (exact technique, same look, or same idea) and its library and licence if visible. Only cite links that actually came back from search or fetch; if a site blocks fetching, give its search link instead.
7. **Hand over** as a single explorer page or doc: the screenshot with the part highlighted, the breakdown, the code (copyable), and the similar-links list. If the user wants to build it into a project, write one Claude Code prompt for it.

Focus mode uses the same item schema (`references/schema.md`) with one item and its `code`, `lib`, `search` and a `similar[]` list of `{title,url,why}`.

## Self-check before handing over

Run `python3 assets/smoke_test.py` after editing the template, demos or build script: it builds the bundled Tysha example with placeholder screenshots and fails if the explorer does not build. For a new inventory, also open the built explorer once in a headless browser and confirm there are no console errors.

## Sharing note

`examples/tysha.inventory.json` is a real analysis of a third-party site (technique notes only, no copied text, images or brand). If this skill is shared publicly, confirm you are comfortable publishing it, or swap in an example of your own site.

## Scaling

- A new site = a new `*.inventory.json`. The explorer template never changes.
- Prefer adding items over editing the schema. Extend `kinds` or `tokens` only when needed; bump `schema` to `website-breakdown/2` if a field changes meaning.
- For very large sites, build one inventory per section group and merge: concatenate `items`, union `pages`.
- `examples/tysha.inventory.json` is a complete reference of the expected depth.

## Always sync the GitHub repo (mandatory, never ask)
Whenever this skill, or any bot or agent of the same owner, is created or changed (SKILL.md, scripts, references, config templates, a scheduled-task prompt, or its doc), finish the job in the same turn without asking or waiting for a confirmation: update the repo copy, regenerate the doc page and install zip with `build-documentation` (`publish_to_repo.py`), run the personal-details check, add a dated CHANGELOG.md entry and update docs/PROJECT_CONTEXT.md, commit, push, and check the live page opens. Never say it is done, and never answer "yes" to "is it updated?", until the push has actually happened. For a brand-new skill, bot or agent (not an update), ask the owner once whether to add it to the repo; on yes, file it the same way (publish_to_repo.py, doc page, zip, landing page, CHANGELOG, push, verify). No weekly check is needed: this runs whenever something new is created. If something blocks the push, say exactly what is blocked and what the owner must do.
