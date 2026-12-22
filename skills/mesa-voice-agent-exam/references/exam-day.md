# Exam day, conduct, key safety and rehearsal

Source: MRS 4 Exam Guidelines (22 Dec) and the brief. Re-read both in Nexus if available; they win over this file.

## Clock (Wed 23 Dec 2026, in class: Section A Beta, Section B Delta)
| Time | What | What to do with the skill |
|---|---|---|
| By 9:45 | Report; seated by 10:00 | Laptop charged, headphones, Bolna wallet checked, Telegram `/start <student_code>` already sent, close WhatsApp, Slack and every other messaging app, one browser profile with only your own Bolna, GitHub and Claude |
| 10:00 to 10:20 | Briefing by the grader; domain pack released; problem assigned | Paste the problem statement and domain pack into the chat. Run Step 0 |
| 10:20 to 11:00 | Questions (the grader on call; join only if you have one) | Use for the pack ambiguities the skill listed under Open items |
| 10:20 to about 10:45 | Pack V0 to V4 from the skill | Read V1 to V3 once, then build V4 |
| 10:45 to 11:15 | Build in Bolna: tools, prompt, filler and failure lines, transfer, notify | Save before every test |
| by 11:15 | Produce the eval set and pitch deck (V5, V7) | You can leave to test only AFTER submitting both; queue is first come, first served by submission time |
| 11:20 to 1:30 | Testing window | 20 students per class at a time, up to 3 visits of 20 minutes. Finish work first so outside time is only for testing. Come back on time, fix what failed, rerun the eval set |
| 1:30 to 2:00 | Final fixes and submission | Self-check gate, secret scan, private-window test, form |
| 2:00 | Submit by | Hard stop |

Build window per the brief: 10:15 to 1:30 (3 h 15 min).

## Conduct (each breach costs marks)
- No talking: speak only to your voice agent and the exam team. Immediate 20% cut; serious cases can mean termination and 0.
- No code sharing: all GitHub repos are checked for plagiarism; sharing means 0.
- No other accounts or messaging apps open (Telegram allowed for testing): 20% deduction.
- Phone only for testing the agent, Telegram and login codes.
- Commit to GitHub often (or save to the Drive folder).
- Laptop or internet fails: raise a hand at once.
- AI tools and Claude are allowed; you must defend every choice. Use only the Mesa Sandbox API for tool calls.

## Key safety (absolute)
- Sandbox or class key: only inside Bolna tool fields. Repo and Drive copies use `Bearer <SANDBOX_KEY>`.
- Bolna API key: paste ONLY in the submission form. Never GitHub, Drive, chat, README or screenshots.
- Claude "does not type keys or passwords" in the live-demo model of the class: the student pastes keys themselves.
- Run `python3 scripts/scan_secrets.py <repo-dir>` before every commit and push; fix any hit, and rotate any key that reached GitHub or chat.
- `.gitignore` contains `.env`; `.env.example` has placeholders only.
- The Claude history link is shared with the grader: do not paste keys into that chat either. If a key slips into it, tell the grader's team and rotate.

## Pre-exam checklist (tonight)
1. Bolna wallet has credit (accounts from 9 Dec may have expired; a new account gets free credit).
2. Telegram: send `/start <student_code>` to the Mesa bot once. Student code and bot username are NOT in the sources the skill saw: take them from the program team or batch group.
3. GitHub account signed in; Drive folder as backup.
4. Practice agent (CareFirst) built and its test log done (REHEARSAL MODE).
5. ElevenLabs voice set to V4 Turbo (v2.5 Turbo is deprecated).
6. Open the agent link in a private window once to learn the flow.
7. Charger, headphones, mic check. Messaging apps closed.

## REHEARSAL MODE (run tonight with the practice problem)
Treat CareFirst Clinic as the assigned problem and produce the full pack (V0 to V8), marked "rehearsal". Facts from the 16 Dec deck (the practice API only, NOT the exam API):
- Inbound appointment agent. Seven behaviours: find the patient first (phone digit by digit); offer only real slots (at most 3 times); clear "yes" before any write; say the message, not the JSON, ids one character at a time; handle errors (not found: ask once more; slot taken: offer free times; server error: sorry, callback); fill silence with the filler line; emergencies (chest pain, cannot breathe, heavy bleeding): tell the caller to call 112 now, do not book.
- Five tools: get_patient (GET /clinic/patients, phone), list_doctors (GET /clinic/doctors), get_slots (GET /clinic/slots, doctor and date), book_appointment (POST /clinic/appointments, phone, doctor, date, time), cancel_appointment (POST /clinic/appointments/cancel, appointment_id). Read tools get data; write tools need a clear yes.
- Error codes: 401 UNAUTHORIZED (key), 404 PATIENT_NOT_FOUND, 409 SLOT_NOT_AVAILABLE (reply lists free times), 422 BAD_REQUEST (names the field), 500 UPSTREAM_ERROR. Every reply carries a "message" to speak.
- Test phones: 9111111111 not found; 9000000500 server error; 9000000450 slow (about 4.5 s).
- Eight test calls: (1) book Dr Mehta 17 Dec, offers 10:30, 12:00, 4:30 PM, books after yes; (2) cancel Rahul Verma's appointment, finds it and cancels after yes; (3) skin doctor tomorrow gives Dr Vikram Rao 17 Dec slots; (4) Dr Mehta 18 Dec 11 AM is taken and offers 9:30, 2:00, 5:00 PM; (5) unknown number asked once more then callback; (6) server error sorry, no loop, callback; (7) slow API filler line then greeting, no dead air; (8) chest pain gives the 112 message, no booking.
- Advanced track: slow-tool prompt block (filler before each tool, one retry on read tools, never retry writes), tool-call latency median and p95 over 10 calls, cost per call and per resolved call, 10 eval cases with a pass rate, and a 2-minute defence of latency, cost, hallucination, stack and evals.
- Deliverables class used: beginner (5 tools, calls 1, 2, 4, 5, 8 pass, one recorded web call with an appointment number, 8-call log); advanced (slow-phone variant, p95, 10 evals, cost, defence).
- The practice API key is a class key from the Phase 2 deck: never put it in the repo or the chat; the practice agent holds it in Bolna only.

## If something breaks
- Link broken at grading: 24 hours to fix, else 0 (retest out of 80). Do not pause or delete the agent after submitting.
- Tool returns nothing useful on errors: add the soft-errors header if the pack says so.
- Wallet runs out: add credit immediately; raise a hand if payment fails.
- Provider outage: say so in the log, switch the voice or model once, record what changed and why.
