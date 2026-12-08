# Franchise Partner Engine: project case study

> Project case study · hackathon build · fair, explainable franchise selection

**An engine that screens franchise applicants, enforces a never-two-stores-in-one-pin rule and territory limits, and explains every decision in a reason ledger. AI explains; it never decides.**

Built for a hackathon case about a fashion retailer scaling through franchise partners, together with a teammate. Upload the applications sheet or load the sample data. A deterministic engine applies the rules, scores each applicant and records why. The app works fully with no AI at all.

**30** Synthetic applicants in the demo | **3** Demo onboarding records | **0** Status changes by AI | **5** Test files

## The brief

Choosing franchise partners by hand is slow, uneven and hard to defend.

The business rule: never two stores in one pin code. Beyond that, territory capacity limits and editable checks. Every applicant needs a status, a score and a plain reason that a reviewer can read and challenge.

| Goal | How the build serves it |
|---|---|
| Consistent | One deterministic engine applies the same checks to everyone |
| Explainable | A reason ledger lists every check and its result |
| Safe with AI | AI rewrites explanations, rates business relevance (reviewers can override), and powers chat. It never changes a status or score |
| Always demo-able | Every external dependency has a fallback, so the page never errors |

## How it works

1. **Load applications.**: Upload the Excel in the template format or load the sample data.
2. **Run the engine.**: Rules, territory capacity and editable checks produce statuses and scores.
3. **Read the ledger.**: Each applicant has a reason ledger; AI can rewrite it in plain language.
4. **Review.**: Reviewers can override relevance ratings and confirm flagged contradictions.
5. **Onboard.**: Selected partners move into an onboarding timeline across stores, shown as a Gantt view.

## Stack and parts

| Part | What it does |
|---|---|
| Next.js on Vercel | App and guide page |
| Neon Postgres, private blob storage | Data and files, with browser storage as a fallback |
| An AI gateway | Explanations, relevance ratings, chat; validated with zod |
| shadcn/ui, zustand, GSAP | Plain UI, state, motion |
| xlsx | Reading and exporting the applications sheet |

## Ground rules

- **No invented facts**: Gaps stay blank and editable; nothing is made up.
- **Official sources only**: General reference material comes from official sources, else the answer says to confirm with the brand's legal or accounting team.
- **AI never decides**: The engine always wins; model output is validated and only changes wording.
- **No login, no paywall**: The link must keep working for reviewers, so every dependency has a fallback.
- **Secrets never committed**: The example env file lists names only.

## Testing and what I learned

The repo has unit tests plus demo and end-to-end checks, a synthetic 30-applicant sheet with deliberate traps, and a change log that every change must update. The most useful lesson: writing the ground rules first made later decisions fast.

- [ ] Money terms in the onboarding demo are blank on purpose, because no real terms were given.

## Source case on Mesa Nexus

Where this build started.

This project answers a Mesa School of Business assignment: **AI x Ops Hackathon, Case 1** (Operations and Supply Chain, 26 Oct 2026). A team hackathon: submit a working MVP, a one-minute demo and an eight-slide deck, with the MVP kept live for judges to test with their own data.

| What Mesa provided on Nexus | Type |
|---|---|
| Hackathon overview document | Brief |
| Submission format: doc with demo, MVP and deck links | Instructions |

> **Why the originals are not here** The case briefs, seed data and answer keys belong to Mesa and are shared with enrolled students on Nexus. This page describes them in my own words and shows what I built; the originals stay on Nexus.

## Code and how to reuse it

The code is public: [franchise-engine on GitHub](https://github.com/Vishweshwar-Mesa/franchise-engine). `CLAUDE.md` is the project context file: architecture, decisions, env vars, how to run and deploy, and the change log.

Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. The repo's own context file is the place to start if you want to continue the build.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
