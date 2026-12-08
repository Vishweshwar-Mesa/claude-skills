# Voice Bot: project case study

> Project case study · Telegram bot · drafting LinkedIn posts in someone's own voice

**A Telegram bot that turns a raw note into a LinkedIn post draft in the writer's own voice, and refuses to draft anything not worth posting.**

The writer sends a rough thought as a text message. The bot filters junk, scores whether the note deserves a post, optionally checks the news for a relevant, verifiable fact, drafts in her voice profile, and sends the draft back. It never posts anything itself.

**0-10** Worth-it score | **6** Draft threshold | **4** Pipeline steps | **0** Auto-posts

## The brief

Good ideas arrive as messy notes at inconvenient times, and generic AI posts sound like nobody.

The goal is to keep the writer's voice and her judgment. The bot saves time on the first draft, but she is always the last check before anything reaches LinkedIn.

| Problem | Choice made |
|---|---|
| Not every note deserves a post | A 0 to 10 score; below 6 she gets a one-line reason and no draft |
| A fact published in her name that she did not check | If news is used, a verify block (headline, source, date, link) is added to the draft |
| Spam and misuse | A cheap filter before any model call, and an optional lock to one chat |

## How it works

1. **She sends a note on Telegram.**: Telegram calls a webhook on Vercel for every message, so there is no polling loop.
2. **Junk filter.**: Too short, spam or too long is rejected without a model call.
3. **Score.**: Gemini Flash rates the note; under 6 stops here with an explanation.
4. **Search phrase and news.**: If the note has a real-world topic, the top Google News result is fetched (no key needed). This step is best effort.
5. **Draft.**: The voice profile plus the note, and the news only if genuinely relevant.
6. **Send back.**: The draft returns in the same chat.

## Stack and parts

| File | What it does |
|---|---|
| api/telegram.js | The webhook; runs the pipeline in order |
| lib/guardrails.js | Cheap checks and the optional chat lock |
| lib/scoring.js | Scores a note and gives a reason; threshold is 6 |
| lib/keywords.js, lib/googleNews.js | Search phrase and the news verify block |
| lib/gemini.js, lib/telegram.js | Drafting and sending |
| prompts/ | The voice profile and instructions |

## Guardrails

- **Draft only**: It never posts on her behalf.
- **Reason on rejection**: A low score always comes with one line on why.
- **Verify block**: Any news-based claim is shown with its source for her to check.
- **Best-effort extras**: News failing never blocks a draft.

## Testing and what I learned

It was checked by hand against real notes while building. The repo has no automated test suite yet, which is the first thing I would add: the scoring threshold and the junk filter are easy to pin down with tests.

- [ ] Add tests for the junk filter and the scoring threshold.
- [ ] Log rejected notes so the threshold can be tuned from real data.

## Source case on Mesa Nexus

Where this build started.

This project answers a Mesa School of Business assignment: **Term 1 Case 01: the Content Backlog** (AI and its Application, 22 Sep 2026). The founder of a skincare brand has a strong, science-led voice and a LinkedIn post that drove 340 profile visits in two days, but has not posted in eleven weeks. She drops two or three notes a week into a Telegram channel (about sixty captured fragments in eight months, none became posts) and has forty abandoned drafts; a hired writer did not fix it. She wants to keep the Telegram habit and have a system pick the notes worth developing, draft a post that references something current, and aim for three posts a week. The task: write an automation brief, work through the nine checks, map the components, and set up a Telegram bot.

| What Mesa provided on Nexus | Type |
|---|---|
| Problem statement (PDF, 2 pages) with four deliverables: automation brief, nine checks, components map, Telegram bot | Brief |
| Solution template (DOCX) | Template |
| Telegram setup guide (PDF) | Pre-read |
| Seed data (PDF) and a test cases folder | Data |

> **Why the originals are not here** The case briefs, seed data and answer keys belong to Mesa and are shared with enrolled students on Nexus. This page describes them in my own words and shows what I built; the originals stay on Nexus.

## Code and how to reuse it

The code is public: [meera-voice-bot on GitHub](https://github.com/Vishweshwar-Mesa/meera-voice-bot). The README has the file map and the pipeline diagram.

Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. The repo's own context file is the place to start if you want to continue the build.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
