# Setup mode: accounts, links and first-time walkthrough

Use when someone says "set up", "get ready", "what do I need" or runs the skill before the exam. The skill cannot log in for you, type passwords or paste keys: you do those. If browser tools exist in the chat, it can OPEN the pages below for you and read them; it never types credentials or keys.

## Links (open these)
| What | Link | Notes |
|---|---|---|
| Bolna platform (build agents) | https://platform.bolna.ai | Log in with email; wallet top-left, click + to add credit before any test call |
| Bolna docs | https://www.bolna.ai/docs | Tools tab, custom functions, transfer call, call history |
| Bolna custom function docs | https://www.bolna.ai/docs/tool-calling/custom-function-calls | Schema, examples, troubleshooting |
| Telegram | https://web.telegram.org (or the phone app) | Needed for the notify tests |
| Mesa Telegram bot | NOT in the sources: get the bot username and your student code from the program team or batch group | Then send `/start <student_code>` ONCE |
| GitHub | https://github.com | Account needed; the exam repo must be PUBLIC |
| Nexus (course, decks, announcements) | https://students.mesaschool.co.in | AI with the mentor, Resources, AI X Voice Sprint (Session 1, Session 2 part 1 and 2, MRS 4 Brief) |
| MRS 4 brief | https://docs.google.com/document/d/1Yr0cgbfCoyTpznyFvxD5HgdfiS68RGn-xbG7jZuEHPg/edit | Rubric, levels, domains |
| MRS 4 exam guidelines | https://docs.google.com/document/d/1maor8IazC39YimbVyzZZ0AqWtE4Lv_X4MlMfrHnRcD4/edit | Conduct, testing window, submission list |
| Claude | https://claude.ai | One chat for all exam work (history link is a submission item) |

## First-time Bolna walkthrough (about 15 minutes)
1. Make or open your Bolna account at platform.bolna.ai. Accounts from the 9 Dec session may have expired; a new account (a different email) got free credit then. Confirm the wallet shows credit; add more if low.
2. Agent Studio, Build from scratch, name the agent (for example "<Company> <use case>").
3. Learn the seven tabs left to right: Agent (welcome message, prompt, variables, hangup), Intelligence (model, temperature, tokens), Languages (voice, transcriber, keywords), Engine (endpointing, interruption, silence), Calling (noise, voicemail, hours), Tools, Extractions. See references/bolna-config.md.
4. Set the voice to ElevenLabs V4 Turbo if you use ElevenLabs (v2.5 Turbo is being deprecated).
5. Tools tab, Custom Function, Write manually, paste one tool JSON, put the key after `Bearer `, Submit, Save agent. Repeat per tool. Add the Transfer Call tool.
6. Test: Chat with agent (fast), Web Call (voice, your mic), Get a call from agent (real phone). Save before every test.
7. Monitor: Call History, open a call, read the transcript, the Timeline (delay per turn) and Execution logs (each tool request and reply).
8. Practise once on CareFirst (references/worked-example-carefirst.md) so exam day is not your first time.

## Telegram and GitHub
- Telegram: install, log in, open the Mesa bot, send `/start <student_code>` once. The notify test will not work without it.
- GitHub: sign in. In the exam: commit often; repo public; no keys. See SUBMISSION ROUTE in SKILL.md: web upload, Claude Code script, or a Drive folder (the brief allows a Drive folder for non-technical students).

## Exam-morning setup (10 minutes before 10:00)
Laptop charged, headphones, wallet credit, Bolna logged in, GitHub logged in, Telegram `/start` done, one Claude chat opened for the whole exam, every other app and messaging window closed, a private browser window ready for the final link test.


## Bolna API key (needed for the submission form, not for testing)
1. In the Bolna dashboard open Developers (platform.bolna.ai/developers), tab API Keys.
2. Click "Create a new API Key", give it a name such as `mrs4-exam`, and copy the key when it is shown.
3. Keep it in the submission form only. Never paste it in GitHub, Drive, a chat, the README or a screenshot. If it leaks, delete it on the same page and create a new one.
4. This is a different key from the sandbox or class key in the exam pack. That one goes only inside the Bolna tool's authorization field as `Bearer <key>`.
Seen live on 23 Dec 2026: the page lists key identifier, created date, last accessed and expiry, with a Create button. Button names can change; if it looks different, look for API Keys under Developers.
