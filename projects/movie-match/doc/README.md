# Movie Match: project case study

> Project case study · consumer app · two people, one movie, tonight

**A movie and series matchmaker for two people who can never agree: each answers independently, both swipe, and a match shows exactly where to stream it in India.**

The product is the mechanic: two people set preferences separately, an AI step reconciles them into one search brief, and both swipe the same 30 titles in a different order. A match appears on both screens at once with the streaming platforms.

**2** People per session | **30** Titles per round | **2** Rounds, then top 5 | **4** External connections

## The brief

Two people, endless scrolling, no decision.

This is not a recommendation engine and not a solo watchlist. The independent-then-reconciled, swipe-to-consensus mechanic is the product. Every design choice serves one outcome: stop scrolling, stop negotiating, watch something tonight.

| Design goal | How it shows up |
|---|---|
| Fast to start | A QR code or link puts the second person in the same session |
| Honest preferences | Neither person sees the other's answers |
| A match feels like an event | Both screens show it at the same moment, with where to watch |
| Gets better with use | Past sessions and post-watch ratings refine future pools |

## How it works

1. **Partner A sets preferences.**: Mood (with a free-text option), language, movies or series, minimum rating and era.
2. **Partner B joins by QR code or link**: and fills in the same form without seeing A's answers.
3. **An AI step writes one search brief**: from both profiles, structured fields and free text together; 30 titles are pulled to fit.
4. **Both swipe the same titles**: in an independently randomised order.
5. **A match shows on both screens**: with full details and the streaming platforms in India, each linked.
6. **No match?**: A second pool leans on what both liked; after that, the top 5 by combined score for a manual pick.

## Stack and parts

| Part | What it does |
|---|---|
| Next.js | The app, mobile first |
| Supabase | Sessions, swipes, history |
| Gemini | The search brief and learning from watch history |
| A film database API | Titles, posters and ratings |
| A streaming-availability API | Where each title streams in India |
| Framer Motion, QR code library | Swipe feel and the join code |

## Design rules and limits

- **Keys in env vars**: Every external key is an environment variable, an explicit requirement.
- **Project memory in the repo**: A standing context file keeps the project continuous across Claude accounts and sessions.
- **Honest rating caveat**: A 9+ minimum shows a note that very few titles qualify, based on a verified constraint.
- **Simple by default**: Every element on screen has to earn its place.

## Testing and what I learned

It was verified by hand during the build, and the repo's context file logs the bugs found and fixed. There is no automated test suite yet.

- [ ] Add tests for the matching logic and the round transitions.

## Where this build came from

A starter build, not tied to a case brief I could find. It is kept here as a worked example: two people who cannot agree what to watch.

## Code and how to reuse it

The code is public: [Movie-Match on GitHub](https://github.com/Vishweshwar-Mesa/Movie-Match). `CLAUDE.md` holds the full flow, the design philosophy and the build notes.

Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. The repo's own context file is the place to start if you want to continue the build.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
