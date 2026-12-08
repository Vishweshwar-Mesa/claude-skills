# Account Signal Monitor: project case study

> Project case study · sales intelligence · fresh buying signals, ranked every morning

**A monitor that watches 50 target accounts daily, finds verified trigger events in the news, ranks each account from 1 to 10, and emails a Hot List every morning.**

Reaching out with no reason is noise, and two weeks late is too late. This app finds real events, scores them in code (not by the model), explains why an account matters now, and never overwrites anything the seller wrote. Notes, CRM fields and system fields are separated and the separation is enforced three ways.

**50** Accounts watched | **2** Daily jobs | **6+7** Gates plus validators | **3** Ways ownership is enforced

## The brief

A seller of workforce software needs to know the moment an account has a reason to talk.

The target was a seller of time, attendance, shifts, leave and payroll software to mid-market companies in India. The tool had to be trustworthy enough to act on: verified events only, a stored reason for every score, and no surprises in the seller's own data.

| Goal | How the build serves it |
|---|---|
| Timely | Ingest at 06:00 and a morning job at 08:00 India time, every day |
| Verified | Six gates in code, then fact extraction into a fixed schema, then seven validators |
| Explainable | Every score has a stored breakdown shown as why this rating |
| Respectful of the seller's work | The system can only write its own columns |

## How it works

1. **Discover.**: News is found through RSS search, with a fallback source, then fetched from the publisher, respecting robots rules and throttling.
2. **Verify and extract.**: Gates reject weak items; Gemini extracts facts into a fixed JSON schema; validators check the result.
3. **Cluster.**: One story from several outlets counts once.
4. **Score in code.**: Best event plus half the second best, plus fit, relationship, activity, convergence and competitor mention, with time decay. Bands: Hot, Warm, Cold.
5. **Lanes.**: Prospects get outreach; customers get churn risk, expansion or re-engage.
6. **Morning email.**: A Hot List of the top 10, never padded: new accounts, updates on accounts already sent, and a one-line still on the list. A send lock prevents doubles.

## Stack and parts

| Part | What it does |
|---|---|
| Next.js on Vercel with scheduled jobs | Dashboard, ingest and the morning job |
| Supabase Postgres (with an in-process Postgres for local runs) | Accounts, events, scores |
| Gemini Flash | Fact extraction only |
| cheerio, XML parser, robots parser | Fetching and reading publisher pages politely |
| Resend | The morning email |
| GSAP | Dashboard motion |

## Guardrails

- **Three column groups**: Seller-owned, CRM-owned and system-owned, each written by one party only.
- **Enforced three ways**: In code (it throws), in the database (a trigger) and in a test that checks notes stay byte-identical after a full run.
- **Scoring is not AI**: The model extracts facts; code decides the score.
- **Hot needs a fresh confirmed event**: No Hot rating from fit alone.
- **CI protects the context file**: The build fails if code changes without the project context file.

## Testing and what I learned

The repo has a test suite including the write-safety test, an eval folder, and a documented checklist, decisions log, components map and demo script. The components map is kept as an image in the docs.

- [ ] The sign-in on the test build is open by design; real use needs proper auth.

## Source case from Mesa

Where this build started.

This project answers a Mesa School of Business assignment: **Final examination problem statement: B2B Account Signal Monitor** (AI and its Applications, 10 Oct 2026). A salesperson selling workforce management software in India manages ten accounts and loses on timing: outreach with no trigger is noise, and outreach two weeks after a trigger is too late. Triggers include headcount expansion, a new HR or operations head, workforce digitalisation statements, funding rounds and operational problems, scattered across news and posts. The system should watch accounts, tell him twice a week which are warm and why, let quiet accounts drop in priority, and email a Monday and Thursday Hot List with a one-line summary and a drafted outreach angle each. The key rule: it may write only signal-derived columns and must never overwrite his own notes, last-contact dates or commentary. Exam rules: live external data where possible, Gemini Flash for all AI tasks, deploy on Vercel with a GitHub repo and a components map.

| What Mesa provided | Type |
|---|---|
| Problem statement booklet (PDF, emailed by the instructor) | Brief |
| End-of-term build details (document) | Instructions |

> **Why the originals are not here** The case briefs, seed data and answer keys belong to Mesa and are shared with enrolled students. This page describes them in my own words and shows what I built; the originals stay on Nexus.

## Code and how to reuse it

The code is public: [account-signal-monitor on GitHub](https://github.com/Vishweshwar-Mesa/account-signal-monitor). Read `docs/PROJECT_CONTEXT.md` first, then `docs/DECISIONS.md` and `docs/BUILD_CHECKLIST.md`.

Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. The repo's own context file is the place to start if you want to continue the build.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
