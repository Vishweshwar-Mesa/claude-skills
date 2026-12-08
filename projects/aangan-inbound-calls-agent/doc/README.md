# Aangan Leads: project case study

> Project case study · voice agent · phone enquiries for a design studio

**An AI voice agent answers every call to an interior design firm, qualifies the caller, and hands the right people a booked consultation, a brief and a CRM deal.**

Phone enquiries were being missed or handled inconsistently. This build puts a voice agent on the line day and night, scores each call against a written rubric, and runs a post-call pipeline that books, briefs, alerts and logs. It was built phase by phase with Claude Code from a written build prompt, with project memory kept in the repo.

**19/19** Eval agreement | **0** False negatives | **0** Price overreach | **6** Dashboard pages

## The brief

A design firm gets enquiries by phone, at any hour, from very different callers.

The firm needs every call answered, the right callers booked quickly, existing clients treated as urgent, and nobody who is turned away lost without a human seeing them. The goal of the build: no missed enquiry, no price ever quoted by the system to a caller, and a clear paper trail for every call.

| Caller type | What the system does |
|---|---|
| Qualified new caller | Booked into a consultation, a designer brief is written and sent, a contact and deal are created in the CRM |
| Existing client | An urgent alert goes to the owner on Telegram |
| Declined caller | Goes to a review queue for the front desk, never deleted or hidden |

## How it works

1. **The voice agent takes the call.**: It asks the intake questions, qualifies the caller against a written rubric, and collects an email and two preferred times from qualified callers.
2. **The platform posts the finished call to a webhook.**: The agent has no outside access during a live call, so everything else happens after it ends.
3. **The webhook saves the call and re-scores it.**: Gemini scores the transcript again against the same rubric, as an independent check.
4. **Each follow-up step runs on its own.**: Booking, brief writing, the Telegram message and the CRM entry each have their own error handling, so one failure never stops the others.
5. **People see it in a six-page dashboard.**: Designers and the front desk work from the dashboard; the owner watches the funnel in the CRM.

> **Design rule** The same call processed twice must never double-book or double-send, so the webhook is idempotent on the call id.

## Stack and parts

| Part | What it does |
|---|---|
| Next.js app on Vercel | Webhook endpoint and the dashboard |
| Postgres (Neon) with Drizzle | Calls, scores, bookings and logs |
| Gemini | Re-scoring and designer briefs |
| Voice platform | Answers the phone and runs the conversation |
| Calendar booking, Telegram, CRM | Consultation, alerts and briefs, deal tracking |
| Auth.js | Sign-in for the dashboard |

## Guardrails

- **Never states a price**: Prices appear only in the designer's internal brief, labelled never to share.
- **Never hides a decline**: Every declined caller lands in a human review queue.
- **Failures stay local**: A failed booking does not stop the alert or the CRM entry.
- **Idempotent webhook**: Repeat deliveries of the same call change nothing.
- **Secrets only in env vars**: Only the example file is committed; sensitive connections are server-side only.
- **Content safety**: The voice platform's strict content-safety setting is on.

## Testing and what I learned

The re-score was evaluated against 19 labelled test calls: 19 of 19 agreed with the expected outcome, with no false negatives and no case where the system overreached on price. The dashboard was filled with that demo data so every page could be checked.

> **Honest note** This was an internal capability-testing build with no real customer data. The login was left in an open test mode on purpose and the repo notes say to set an allow-list before any real use.

- [ ] Finish verifying the live phone webhook end to end (a signature problem was fixed but not re-verified when the notes were last updated).
- [ ] Lock the login to an allow-list before real use.

## Source case on Mesa Nexus

Where this build started.

This project answers a Mesa School of Business assignment: **Term 1 Case 03: Unanswered Enquiries** (AI and its Application, 7 Oct 2026). A design studio with 60 people and 14 designers gets enquiries by phone, WhatsApp and a web form, but its front desk covers only 10am to 7pm and a third of enquiries arrive outside those hours. The founder's own numbers showed an enquiry answered within an hour converts at about four times the rate of one answered the next day, and roughly half get no reply within 48 hours. When an enquiry does reach a designer it is a forwarded message with no context, so the first call is spent re-asking what the front desk already asked. The task: build an agent that answers, qualifies and hands over cleanly.

| What Mesa provided on Nexus | Type |
|---|---|
| Problem statement (PDF, 2 pages): the studio, its numbers and the ask | Brief |
| Seed data (external link folder) | Data |
| Platform invite codes (spreadsheet) | Access |

> **Why the originals are not here** The case briefs, seed data and answer keys belong to Mesa and are shared with enrolled students on Nexus. This page describes them in my own words and shows what I built; the originals stay on Nexus.

## Code and how to reuse it

The code is public: [Aangan-Inbound-Calls-Agent on GitHub](https://github.com/Vishweshwar-Mesa/Aangan-Inbound-Calls-Agent). Start with `CLAUDE.md`, then `docs/CONTEXT.md` and `docs/DECISIONS.md`.

Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. The repo's own context file is the place to start if you want to continue the build.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
