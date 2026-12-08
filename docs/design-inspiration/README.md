# design-inspiration: skill doc

> Skill collection · skill · design

**design-inspiration stops generic UI by finding real references first and agreeing a direction before any code.**

Whenever the owner builds a website or app and asks for UI, UX or design help, this skill searches curated design sites, shows 3 to 6 clickable options, waits for a pick, then builds the pick in their stack with both a light and a dark theme. It is one `SKILL.md` file with no scripts.

**1** File | **20+** Curated sources | **3–6** Options shown | **2** Themes, always

## Why this exists

Left alone, an AI builds the same safe layout every time. The skill forces a real, current reference into the process before code, so the result looks chosen.

The outcome is not "a nicer page". It is a build the user recognises as their pick: they chose the direction from real examples, and the code follows that choice. The skill does six things and does not do two.

| Job | Status | How |
|---|---|---|
| Find real references for any UI, UX, layout, theme, type or motion request | built | Searches 2 to 4 curated sources chosen by need (components, mood, full sites, app flows, motion). |
| Show a short list the user can click | built | 3 to 6 options with a link, a one-line look and why it fits; licence and dependencies for code components. |
| Agree a direction before building | built | Waits for a pick or a mix, unless told to go ahead. |
| Build the pick in the user's stack | built | Default Next.js + Tailwind + shadcn on Vercel; GSAP for motion. |
| Always ship light and dark themes with a toggle | built | CSS variables, system default, remembered choice, contrast checked in both. |
| Trigger without being named | unverified | Written to fire on any design request in chat or code. Not yet measured across real sessions. |
| Clone a shot or a brand's site | gap | By design it never does: references are inspiration, not copy targets. |

## How it works

The loop that runs every time the skill fires.

1. **A design request arrives.**: Any mention of UI, UX, layout, styling, theme, typography, a component, a page or animation while building a site or app, in any style or none.
2. **Pin down the target.**: What is being designed and which style words were used. If vague, state one assumption in a line instead of asking a string of questions.
3. **Search 2 to 4 sources.**: 21st.dev first for components, Dribbble for mood, Awwwards or Land-book for full sites, Mobbin or Refero for app flows, Codrops or GSAP Showcase for motion.
4. **Show 3 to 6 options.**: Each with a real link that actually came back from search, a one-line description, why it fits, and licence and dependencies for components.
5. **Wait for the user's pick.**: A single option or a mix, such as layout from #2 and animation from #5.
6. **Build the pick with both themes.**: Original code in the user's stack that carries the spirit of the reference. Light and dark tokens, a toggle, contrast checked in both.

## Component map

One lane per actor. Every box matches a step in the skill.

| Actor | Role | Stage | What it does |
|---|---|---|---|
| User | Builder | Trigger | Asks for UI, UX or design on a site or app |
| Claude | Target | Input | Pins down what is designed + style words |
| Design sources | Real references | Context | 21st.dev, Dribbble, Awwwards, Mobbin... |
| Shortlist | Filter | Processing | 3 to 6 options: link, look, fit, licence |
| Build | Code | AI | Original code in the user's stack, 2 themes |
| Review gate | User | Output | Picks the direction, then reviews the build |

## Tech stack

| Tool | Role |
|---|---|
| Web search and page fetch | Finds references; fetches pages where the site allows it |
| 21st.dev | React and Tailwind components. Each page has a `.md` twin with author, licence and npm dependencies |
| Dribbble and other showcase sites | Visual mood and full-site references |
| shadcn/ui, Magic UI, Aceternity UI, Origin UI | Component libraries to adapt from |
| GSAP core + ScrollTrigger | Motion. Free including all plugins |
| Next.js, Tailwind, next-themes, Vercel | Default build stack and the theme mechanism |

- **Dribbble returns collections, not shots**: Tested 2026-12-08: a Dribbble search returned collection and tag pages. The skill links those or the search page and never invents a shot URL.
- **21st.dev installs need a key**: Component pages list an install command that needs a 21st API key; free accounts have a daily limit. The skill now says so when the user wants to install.
- **Licences vary**: Test results showed MIT and "unknown" licences. Check before reusing a component's code.
- **One file, no scripts**: Nothing here can fail to run. The risk is only that the skill does not trigger, or is overridden by another design skill.

## Review and test, 2026-12-08

What was checked and what changed.

| Test | Result |
|---|---|
| Search 21st.dev for a dark pricing section | pass |
| Search Dribbble for a minimalist dark analytics dashboard | partial |

> **Findings fixed in v2:** the dual-theme rule appeared six times (three times in one step, twice as an identical bullet); it now appears once with the prompt-handoff clause. Added licence and dependency notes, the 21st.dev install limits, an owner-profile block for sharing, and a note on how this skill sits beside a general front-end design skill and the Design artifact type.

## Replicate this

A skill is replicated by installing its files, not by pasting a prompt. Everything needed is below, and the zip is the fastest route.

1. **Get the zip.**: Download `design-inspiration.skill` from the file card in the chat where it was delivered, or from the repo if it was committed there. It is a zip with one folder, `design-inspiration/`, holding `SKILL.md` and any reference files and scripts.
2. **Add it as a skill in your own Claude account.**: Skills are added in the app's Settings, in the Skills area (the menu wording differs between web, desktop and mobile). Do not attach it to a project as a file: that does not install it.
3. **Check it is listed and enabled.**: Open the skill list and look for `design-inspiration`. If your organisation restricts skills, the upload may be blocked there.
4. **Test it with its trigger.**: Say "find me inspiration for a SaaS pricing page" in a new chat. It should search, show a shortlist and wait for your pick before writing code.
5. **Edit the owner profile.**: Edit the **Owner profile** block at the top of `SKILL.md`: default stack, favourite sources and the theme rule.

| File in the zip | Size |
|---|---|
| SKILL.md | 6,859 bytes |

**All files, built into this page.** Download the zip, or open any file and copy it.

Files in `design-inspiration.skill` (full text is in the HTML page and in `skills/design-inspiration/` in the repo):

- `SKILL.md`

**Fallback rebuild prompt** (paste into a fresh chat if neither the zip nor the files can be used):

```text
Create a Claude skill named "design-inspiration" with the files listed above. Write SKILL.md exactly as in the blocks on this page (front matter name and description first), keep the folder structure, then package it as a .skill zip with one top folder and send it to me. Do not shorten any file. Tell me which lines hold personal names or accounts so I can edit them.
```

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
