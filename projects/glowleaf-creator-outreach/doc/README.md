# Creator Outreach: project case study

> Project case study · outreach automation · every invitation ends in one clear status

**Upload a creator roster and every creator gets an invitation, replies are handled within approved fees, and each invitation ends as confirmed, declined, no response or escalated.**

The manager uploads a sheet and gets one summary within two hours. The key design choice: the AI model only labels replies; a plain rules engine decides every action, so no clever email can talk the system into a higher fee.

**4** Final statuses | **2h** To one summary | **14** Test files | **9+** Guardrails, each tested

## The brief

Negotiating fees with dozens of creators by email is repetitive and easy to get wrong.

The system sends the invitations, reads the replies and either confirms, counters once within the approved fee, or hands the case to a human. The manager gets one clear summary of where everyone ended up.

| Final status | Meaning |
|---|---|
| CONFIRMED | Agreed within the approved fee |
| DECLINED | Creator said no or opted out; no more emails |
| NO_RESPONSE | No reply after one reminder |
| ESCALATED | Needs a human |

## How it works

1. **Upload.**: A spreadsheet or JSON with a Creators sheet and an Invitations sheet. An incomplete file blocks all emails and tells the manager.
2. **Invite.**: Each creator gets an invitation email, with idempotency keys so nothing sends twice.
3. **Label replies.**: The model labels what a reply means. It never sees the maximum fee.
4. **Decide.**: A rules engine chooses the action: confirm, one counter, one clarification, one reminder, or escalate.
5. **Summarise.**: One creator outreach summary, in the manager's required line format, within two hours.

## Stack and parts

| Part | What it does |
|---|---|
| Next.js on Vercel | App, API and scheduled timers |
| Supabase Postgres | Invitations, counters, outbox, suppression list |
| Model labeller with an offline fallback | Labels replies; falls back to rules if no model answers |
| Gmail through OAuth, or an email API | Real sending, or a sandbox that stores and never sends |
| zod, Vitest, GitHub Actions | Validation, tests, CI |
| xlsx, GSAP | Reading rosters and dashboard motion |

## Guardrails

Each guardrail exists in code and has a test or an eval.

- **Fee cap**: Never agree above the maximum; every outgoing email is scanned and blocked if it states a higher fee.
- **Model kept blind**: The model never receives the maximum fee, and its output is validated; invalid output escalates.
- **One chance each**: One counter, one clarification and one reminder per invitation, enforced in the database.
- **Opt-out is final**: A suppression list is checked before every send.
- **Prompt injection**: Replies cannot change the rules because the model only labels.
- **Cost limits**: A cost log per call with an alert level and a kill level.

## Testing and what I learned

Unit tests cover the rules, outbox, labeller and retries, and end-to-end evals run against a local sandbox. A sandbox mode stores emails instead of sending them, so the demo is safe, and a separate live mode sends from the manager's own mailbox. A 54-second demo video and a full set of docs (architecture, guardrails, runbook, API, cost, testing) sit in the repo.

- [x] Guardrail table verified against tests and evals.
- [ ] More real reply wording to widen the labeller's examples.

## Where this build came from

Built for a Mesa mid-term build assignment graded out of 100 marks: a working public link, case tests, expected outputs, exception handling, a demo video, a GitHub repo and a matching deployment. The case brief is not on Nexus, so this page describes only what was built.

## Code and how to reuse it

The code is public: [glowleaf-creator-outreach on GitHub](https://github.com/Vishweshwar-Mesa/glowleaf-creator-outreach). The README has the API table and quick start that needs no keys.

Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. The repo's own context file is the place to start if you want to continue the build.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
