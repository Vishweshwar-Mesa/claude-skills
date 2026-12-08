# Hiring Dashboard: project case study

> Project case study · hiring decision support · human always decides

**A ranked-shortlist tool that scores CVs against a rubric built from past best hires, explains each score with evidence, and never sends anything without a human confirming.**

Hiring managers drown in CVs and the loudest CV is not the best one. This tool strips personal details before any AI sees a CV, scores against a rubric derived from what the best past hires actually showed, and gives enough reasoning per candidate to decide in minutes. It was built against a hard three-hour deadline, and the cuts are written down.

**2** Role rubrics | **8** Past-hire profiles used | **8** Safety tests | **0** Auto-sends

## The brief

Shortlisting from a pile of CVs is slow, inconsistent and easy to bias.

The principle: the system recommends, a person decides. The rubric comes from the people who actually did well in past hires, never from the job description. Nothing goes to a candidate unless a human explicitly confirms it.

| Goal | How the build serves it |
|---|---|
| Fair, explainable scores | Each criterion needs a word-for-word evidence quote from the CV or the score is rejected and retried |
| Protect candidates | Name, email, phone and personal links are removed before any AI call |
| No wrong rejections | No auto-rejection; every decision is a human confirmation |

## How it works

1. **Upload.**: CVs go into a private store with no public link.
2. **Extract and redact.**: Text is pulled from the PDF, then personal details are stripped.
3. **Check for duplicates and tampering.**: Duplicates are flagged and a prompt-injection scan runs on every CV.
4. **Score.**: Gemini scores against the role's rubric, with an evidence quote per criterion.
5. **Decide.**: A focus view shows one candidate at a time with the reasoning; the reviewer records a decision.
6. **Confirm, then send.**: A decision record must exist before any message is attempted; a unique constraint stops a double send.

## Stack and parts

| Part | What it does |
|---|---|
| Next.js on Vercel | The app and the authenticated file route |
| Neon Postgres | Candidates, scores, decisions |
| Private blob storage | CV files, served only through a signed-in route |
| Gemini | Rubric derivation and scoring |
| Email service | Sending, currently stubbed |
| zod | Validating every model output |

## Guardrails

- **Redact before AI**: Personal details never reach the model; verified with a test CV containing a real-format phone, email and profile link.
- **The model never sees the job description**: Rubrics are derived from past-hire profiles.
- **Evidence or no score**: A criterion without a verbatim quote is rejected.
- **Human confirmation**: No message is ever sent on the model's say-so.
- **Private files**: No public URL exists for any CV.
- **Injection scan**: Flags suspicious CV text instead of silently changing the score.

## Testing and what I learned

Eight automated tests cover the rules that must never break: redaction, the decision state machine, double-send protection and rubric weights. The core loop was run end to end against real services, locally and on the live deployment.

| Cut for time | Why it was safe to cut |
|---|---|
| Rubric approval screen | The rubric was derived once and inserted pre-approved by a script |
| Writing-style signals on CVs | Advisory only, not part of the safety loop |
| Bias-check page, cost dashboard, retention job | Needed time, not safety |
| Real email sending | No sending key was available; sends are logged and recorded with a stub id |

> **Note** This was a course assignment, so the repo also holds the course's case data. The page here describes the build in my own words.

## Source case on Mesa Nexus

Where this build started.

This project answers a Mesa School of Business assignment: **Term 1 Case 02: the Hiring Backlog** (AI and its Application, 28 Sep 2026). A Series A logistics software company growing from 40 to 70 people has no HR function, so its founder is the hiring manager for every role. Two product roles have been open for eleven weeks: sixty applications, nineteen opened, no offers, and two strong candidates lost to slow replies. The problem is not volume but that every review starts from scratch. The task: build a tool that screens CVs against the role and the profile of past successful hires, and leaves the decision with the founder.

| What Mesa provided on Nexus | Type |
|---|---|
| Problem statement (PDF, 3 pages) | Brief |
| Components map (PNG): the blank map to fill in | Template |
| Seed data: resumes, job descriptions, past hires (three link folders) | Data |
| Session deck (PDF) | Slides |

> **Why the originals are not here** The case briefs, seed data and answer keys belong to Mesa and are shared with enrolled students on Nexus. This page describes them in my own words and shows what I built; the originals stay on Nexus.

## Code and how to reuse it

The code is public: [kargo-hr-dashboard on GitHub](https://github.com/Vishweshwar-Mesa/kargo-hr-dashboard). Read `CONTEXT.md` first; it has the full build log, every deviation and every bug found.

Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. The repo's own context file is the place to start if you want to continue the build.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
