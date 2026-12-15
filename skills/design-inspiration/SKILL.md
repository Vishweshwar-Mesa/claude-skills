---
name: "design-inspiration"
description: "Use for ANY UI, UX, design, layout, styling, theme, typography, component, page or animation request when building a website or app, in any style or none. Finds real references and agrees a direction before coding."
---

# Design Inspiration

*Created by Vishweshwar Gupta Komaravelli. Feedback and issues: https://github.com/Vishweshwar-Mesa/claude-skills/issues*

Anchor every design decision in real, current references instead of generic defaults. Before writing UI code: find inspiration on curated design sites, show a short list of clickable options, agree a direction with the user, then build it. Works in chat and in code sessions. The user should never have to name this skill.

## Owner profile (edit this block when sharing or reusing the skill)
- Default stack: Next.js + Tailwind + shadcn/ui on Vercel, unless the user names another.
- Favourite sources: 21st.dev (components), Dribbble (mood). The full source list is at the bottom.
- Theme rule: both light and dark, always (see Guardrails).

## When this applies

Trigger on any design-related mention for something the user is building:
- "look for UI/UX designs", "find inspiration", "show me some designs"
- Any style (modern, minimalist, retro, playful, dark, glassmorphism, brutalist) or no style. A plain "design the UI for X" counts.
- Building or restyling a website, landing page, dashboard, web app, admin panel, bot web view, mobile screen or a single component
- Animation or motion: scroll effects, hero animations, transitions, GSAP, parallax, micro-interactions

If the user already picked a reference earlier in the conversation, use it and do not restart the search.

Related tools, so they do not clash:
- This skill finds and agrees the direction. If a general front-end design skill is available, use it for the craft of the build after the direction is agreed.
- If the user wants a finished design deliverable (poster, mockup, screens to review and edit) and a Design artifact type is available, make that from the type, using the agreed direction.

## Existing design check (do this before searching)

If the project already has a design (a DESIGN.md, CSS variables or a Tailwind config, a theme provider, components, deployed pages), study it first, read-only, and do not start the inspiration search. Summarize the current direction in a few lines (palette, type, spacing, components, themes). Audit it against the Guardrails below: light and dark themes from tokens with a visible toggle that remembers the choice, states (loading, empty, error), contrast in both themes, and accessibility. Missing pieces (no dark theme or toggle, hard-coded colours, no DESIGN.md) are added without asking, in the project's own look. If the structure differs from the expected one (tokens in another place, another theme mechanism, a DESIGN.md with another layout), say what differs and why, then take one batched confirmation before moving or rewriting; never delete content, and leave unconfirmed items as they are. New references and a change of direction happen only when the person asks for a redesign or the project has no design yet. Update DESIGN.md in place and add only what improves the design; never create a second design file or pad it with generic guidance. When called from the mesa-ai-build-checks-and-guardrails skill in existing-project mode, hand the audit rows back to its audit table.

## Workflow

1. **Pin down the target.** What is being designed (for example "SaaS landing page hero", "pricing section", "analytics dashboard") and the style words used. If the request is vague, make a sensible assumption and state it in one line. Do not ask a string of questions.

2. **Search 2 to 4 sources**, chosen by need (web search, and fetch pages where possible):
   - Components for React + Tailwind: 21st.dev first, then shadcn/ui, Magic UI, Aceternity UI, Origin UI
   - Visual style and mood: Dribbble first, then Behance
   - Real sites and landing pages: Awwwards, Godly, Land-book, Lapa Ninja, SaaS Landing Page
   - Real app flows and screens: Mobbin, Refero, Page Flows
   - Animation and motion: GSAP Showcase, Codrops, CodePen (GSAP tag)
   - Starters for Vercel projects: Vercel Templates
   Good queries: `21st.dev pricing section dark`, `dribbble minimalist dashboard dark`, `GSAP scroll text reveal codrops`.

3. **Present 3 to 6 options.** For each: the clickable link, one line on what it looks like, why it fits, and for code components the licence and main dependencies when the page shows them. Group if useful ("Layout ideas" vs "Animation ideas"). Notes from testing:
   - 21st.dev component pages have a `.md` twin that lists author, licence (MIT or unknown) and npm dependencies. Check it before recommending a component. Installs need a 21st API key and free accounts have a daily limit, so say that when the user wants to install one.
   - Dribbble searches mostly return collections and tag pages, not single shots. Link the collection or the search page. Never invent a link to a specific shot. If a site blocks fetching, give its search link.

4. **Agree a direction.** Ask the user to pick one, or a mix ("layout from #2, animation from #5"). Wait for the answer before building, unless they said to go ahead.

5. **Build it.** Recreate the chosen direction in the user's stack (the default is in the owner profile). Translate the spirit of the reference (layout, spacing, type scale, colour mood, motion) into original code. If a 21st.dev or shadcn-style component was picked, adapt its approach and respect its licence. For GSAP effects use GSAP core + ScrollTrigger (and other plugins as needed); GSAP is free including all plugins.

## Guardrails

- **Always both themes.** Every UI built from this skill ships a light theme and a dark theme, every time, without being asked. Define every colour as a CSS variable or design token with a light and a dark value (shadcn tokens plus next-themes in Next.js). Default to the system setting, add a visible toggle, and remember the choice per browser. Check text, charts, badges, borders, shadows, status colours and focus states in both themes before calling the build done. If the picked reference shows only one theme, derive the other from the same palette and say so in one line. When the build is handed to Claude Code as a prompt, write this requirement into that prompt.
- References are inspiration, not copy targets. Do not pixel-clone someone's shot or a brand's site. Never reuse their logos, illustrations or copy.
- Only cite links that came back from a search or fetch. If unsure, use the site-level search link.
- Keep the shortlist tight. Five great options beat fifteen mediocre ones.
- For chat-only bots (for example Telegram), design inspiration applies to mini apps, web views, landing pages and admin dashboards. For plain chat bots, focus on message formatting and inline keyboard layout.

## Sources

### Primary
- **21st.dev** - https://21st.dev - React/Tailwind components and sections (heroes, pricing, navbars, cards). Best for "give me a component I can drop in."
- **Dribbble** - https://dribbble.com - Visual mood, style, UI shots. Search link: https://dribbble.com/search/<query> (hyphens or %20 for spaces)

### Component libraries (React + Tailwind)
- shadcn/ui - https://ui.shadcn.com
- Magic UI - https://magicui.design
- Aceternity UI - https://ui.aceternity.com
- Origin UI - https://originui.com

### Full websites and landing pages
- Awwwards - https://www.awwwards.com
- Godly - https://godly.website
- Land-book - https://land-book.com
- Lapa Ninja - https://www.lapa.ninja
- SaaS Landing Page - https://saaslandingpage.com
- Behance - https://www.behance.net

### App screens and user flows
- Mobbin - https://mobbin.com
- Refero - https://refero.design
- Page Flows - https://pageflows.com

### Animation and motion (GSAP)
- GSAP Showcase - https://gsap.com/showcase
- GSAP docs (ScrollTrigger, SplitText, etc.) - https://gsap.com/docs
- Codrops - https://tympanus.net/codrops (tutorials and demos, many GSAP-based)
- CodePen - https://codepen.io (search "GSAP" + effect name)

### Starters
- Vercel Templates - https://vercel.com/templates

## Always sync the GitHub repo (mandatory, never ask)
Whenever this skill, or any bot or agent of the same owner, is created or changed (SKILL.md, scripts, references, config templates, a scheduled-task prompt, or its doc), finish the job in the same turn without asking or waiting for a confirmation: update the repo copy, regenerate the doc page and install zip with `build-documentation` (`publish_to_repo.py`), run the personal-details check, add a dated CHANGELOG.md entry and update docs/PROJECT_CONTEXT.md, commit, push, and check the live page opens. Never say it is done, and never answer "yes" to "is it updated?", until the push has actually happened. For a brand-new skill, bot or agent (not an update), ask the owner once whether to add it to the repo; on yes, file it the same way (publish_to_repo.py, doc page, zip, landing page, CHANGELOG, push, verify). No weekly check is needed: this runs whenever something new is created. If something blocks the push, say exactly what is blocked and what the owner must do.
