#!/usr/bin/env python3
"""Writes one doc.spec.json per portfolio project into REPO/projects/<name>/ (run publish_to_repo.py --kind project after).
Facts come only from each project's own README/CLAUDE.md/CONTEXT in its public repo. No client names, no personal names, no live URLs."""
import json
import os
import sys

REPO = sys.argv[1]
OWNER = "Vishweshwar Gupta Komaravelli"
FEEDBACK = "https://github.com/Vishweshwar-Mesa/claude-skills/issues"
GH = "https://github.com/Vishweshwar-Mesa/"
TODAY = "2026-12-08"


def P(t):
    return {"type": "p", "text": t}


def steps(*items):
    return {"type": "steps", "items": [{"t": a, "d": b} for a, b in items]}


def table(head, rows, mono=None):
    b = {"type": "table", "head": head, "rows": rows}
    if mono:
        b["mono_cols"] = mono
    return b


def limits(*items):
    return {"type": "limits", "items": [{"title": a, "text": b} for a, b in items]}


def callout(t, label=None, kind=None):
    b = {"type": "callout", "text": t}
    if label:
        b["label"] = label
    if kind:
        b["kind"] = kind
    return b


def lst(*items):
    return {"type": "list", "items": [{"mark": m, "text": t} for m, t in items]}


def mk(slug, repo, brand, kicker, headline, lead, pills, search, sections):
    spec = {
        "title": f"{brand}: project case study", "brand": brand, "kicker": kicker, "headline": headline, "lead": lead,
        "pills": [{"n": n, "l": l} for n, l in pills], "search": search, "footer": f"{brand} · project case study",
        "updated": TODAY, "sections": sections, "creator": OWNER, "feedback_url": FEEDBACK,
        "feedback_label": "open an issue on GitHub", "repo_url": GH + repo,
    }
    d = os.path.join(REPO, "projects", slug)
    os.makedirs(d, exist_ok=True)
    json.dump(spec, open(os.path.join(d, "doc.spec.json"), "w"), indent=1)
    open(os.path.join(d, "README.md"), "w", encoding="utf-8").write(
        f"# {brand}\n\n{headline}\n\n- Case study page: [doc/index.html](doc/index.html)\n- Code: {GH}{repo}\n- Created by {OWNER}. Feedback and issues: {FEEDBACK}\n")


def sec(i, title, dek, *blocks, nav=None):
    s = {"id": i, "title": title, "blocks": list(blocks)}
    if dek:
        s["dek"] = dek
    if nav:
        s["nav"] = nav
    return s


def case_sec(course, title, when, summary, items):
    return sec("case", "Source case from Mesa", "Where this build started.",
               P(f"This project answers a Mesa School of Business assignment: **{title}** ({course}, {when}). {summary}"),
               table(["What Mesa provided", "Type"], items),
               callout("The case briefs, seed data and answer keys belong to Mesa and are shared with enrolled students. This page describes them in my own words and shows what I built; the originals stay on Nexus.", "Why the originals are not here"),
               nav="Source case")


def origin_sec(text):
    return sec("case", "Where this build came from", None, P(text), nav="Origin")


def repo_sec(repo, note):
    return sec("repo", "Code and how to reuse it", None,
               P(f"The code is public: [{repo} on GitHub]({GH}{repo}). {note}"),
               P("Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. "
                 "The repo's own context file is the place to start if you want to continue the build."), nav="Code")


# ---------------------------------------------------------------- 1 Aangan
mk("aangan-inbound-calls-agent", "Aangan-Inbound-Calls-Agent", "Aangan Leads",
   "Project case study · voice agent · phone enquiries for a design studio",
   "An AI voice agent answers every call to an interior design firm, qualifies the caller, and hands the right people a booked consultation, a brief and a CRM deal.",
   "Phone enquiries were being missed or handled inconsistently. This build puts a voice agent on the line day and night, scores each call against a written rubric, and runs a post-call pipeline that books, briefs, alerts and logs. "
   "It was built phase by phase with Claude Code from a written build prompt, with project memory kept in the repo.",
   [("19/19", "Eval agreement"), ("0", "False negatives"), ("0", "Price overreach"), ("6", "Dashboard pages")],
   "Case study of a voice agent for an interior design firm: call qualification against a rubric, post-call webhook, consultation booking, designer brief on Telegram, CRM deal, review queue, dashboard and evals.",
   [
       sec("why", "The brief", "A design firm gets enquiries by phone, at any hour, from very different callers.",
           P("The firm needs every call answered, the right callers booked quickly, existing clients treated as urgent, and nobody who is turned away lost without a human seeing them. "
             "The goal of the build: no missed enquiry, no price ever quoted by the system to a caller, and a clear paper trail for every call."),
           table(["Caller type", "What the system does"], [
               ["Qualified new caller", "Booked into a consultation, a designer brief is written and sent, a contact and deal are created in the CRM"],
               ["Existing client", "An urgent alert goes to the owner on Telegram"],
               ["Declined caller", "Goes to a review queue for the front desk, never deleted or hidden"]])),
       sec("how", "How it works", None,
           steps(("The voice agent takes the call.", "It asks the intake questions, qualifies the caller against a written rubric, and collects an email and two preferred times from qualified callers."),
                 ("The platform posts the finished call to a webhook.", "The agent has no outside access during a live call, so everything else happens after it ends."),
                 ("The webhook saves the call and re-scores it.", "Gemini scores the transcript again against the same rubric, as an independent check."),
                 ("Each follow-up step runs on its own.", "Booking, brief writing, the Telegram message and the CRM entry each have their own error handling, so one failure never stops the others."),
                 ("People see it in a six-page dashboard.", "Designers and the front desk work from the dashboard; the owner watches the funnel in the CRM.")),
           callout("The same call processed twice must never double-book or double-send, so the webhook is idempotent on the call id.", label="Design rule")),
       sec("stack", "Stack and parts", None,
           table(["Part", "What it does"], [
               ["Next.js app on Vercel", "Webhook endpoint and the dashboard"],
               ["Postgres (Neon) with Drizzle", "Calls, scores, bookings and logs"],
               ["Gemini", "Re-scoring and designer briefs"],
               ["Voice platform", "Answers the phone and runs the conversation"],
               ["Calendar booking, Telegram, CRM", "Consultation, alerts and briefs, deal tracking"],
               ["Auth.js", "Sign-in for the dashboard"]], mono=[0])),
       sec("guard", "Guardrails", None,
           limits(("Never states a price", "Prices appear only in the designer's internal brief, labelled never to share."),
                  ("Never hides a decline", "Every declined caller lands in a human review queue."),
                  ("Failures stay local", "A failed booking does not stop the alert or the CRM entry."),
                  ("Idempotent webhook", "Repeat deliveries of the same call change nothing."),
                  ("Secrets only in env vars", "Only the example file is committed; sensitive connections are server-side only."),
                  ("Content safety", "The voice platform's strict content-safety setting is on."))),
       sec("tests", "Testing and what I learned", None,
           P("The re-score was evaluated against 19 labelled test calls: 19 of 19 agreed with the expected outcome, with no false negatives and no case where the system overreached on price. "
             "The dashboard was filled with that demo data so every page could be checked."),
           callout("This was an internal capability-testing build with no real customer data. The login was left in an open test mode on purpose and the repo notes say to set an allow-list before any real use.", label="Honest note"),
           lst(("open", "Finish verifying the live phone webhook end to end (a signature problem was fixed but not re-verified when the notes were last updated)."),
               ("open", "Lock the login to an allow-list before real use."))),
       case_sec('AI and its Application', 'Term 1 Case 03: Unanswered Enquiries', '7 Oct 2026', "A design studio with 60 people and 14 designers gets enquiries by phone, WhatsApp and a web form, but its front desk covers only 10am to 7pm and a third of enquiries arrive outside those hours. The founder's own numbers showed an enquiry answered within an hour converts at about four times the rate of one answered the next day, and roughly half get no reply within 48 hours. When an enquiry does reach a designer it is a forwarded message with no context, so the first call is spent re-asking what the front desk already asked. The task: build an agent that answers, qualifies and hands over cleanly.", [['Problem statement (PDF, 2 pages): the studio, its numbers and the ask', 'Brief'], ['Seed data (external link folder)', 'Data'], ['Platform invite codes (spreadsheet)', 'Access']]),
       repo_sec("Aangan-Inbound-Calls-Agent", "Start with `CLAUDE.md`, then `docs/CONTEXT.md` and `docs/DECISIONS.md`."),
   ])

# ---------------------------------------------------------------- 2 Kargo
mk("kargo-hr-dashboard", "kargo-hr-dashboard", "Hiring Dashboard",
   "Project case study · hiring decision support · human always decides",
   "A ranked-shortlist tool that scores CVs against a rubric built from past best hires, explains each score with evidence, and never sends anything without a human confirming.",
   "Hiring managers drown in CVs and the loudest CV is not the best one. This tool strips personal details before any AI sees a CV, scores against a rubric derived from what the best past hires actually showed, "
   "and gives enough reasoning per candidate to decide in minutes. It was built against a hard three-hour deadline, and the cuts are written down.",
   [("2", "Role rubrics"), ("8", "Past-hire profiles used"), ("8", "Safety tests"), ("0", "Auto-sends")],
   "Case study of a hiring dashboard: CV upload, PII redaction before AI, duplicate detection, rubric scoring with evidence quotes, human confirmation before any message, prompt injection scan.",
   [
       sec("why", "The brief", "Shortlisting from a pile of CVs is slow, inconsistent and easy to bias.",
           P("The principle: the system recommends, a person decides. The rubric comes from the people who actually did well in past hires, never from the job description. "
             "Nothing goes to a candidate unless a human explicitly confirms it."),
           table(["Goal", "How the build serves it"], [
               ["Fair, explainable scores", "Each criterion needs a word-for-word evidence quote from the CV or the score is rejected and retried"],
               ["Protect candidates", "Name, email, phone and personal links are removed before any AI call"],
               ["No wrong rejections", "No auto-rejection; every decision is a human confirmation"]])),
       sec("how", "How it works", None,
           steps(("Upload.", "CVs go into a private store with no public link."),
                 ("Extract and redact.", "Text is pulled from the PDF, then personal details are stripped."),
                 ("Check for duplicates and tampering.", "Duplicates are flagged and a prompt-injection scan runs on every CV."),
                 ("Score.", "Gemini scores against the role's rubric, with an evidence quote per criterion."),
                 ("Decide.", "A focus view shows one candidate at a time with the reasoning; the reviewer records a decision."),
                 ("Confirm, then send.", "A decision record must exist before any message is attempted; a unique constraint stops a double send."))),
       sec("stack", "Stack and parts", None,
           table(["Part", "What it does"], [
               ["Next.js on Vercel", "The app and the authenticated file route"],
               ["Neon Postgres", "Candidates, scores, decisions"],
               ["Private blob storage", "CV files, served only through a signed-in route"],
               ["Gemini", "Rubric derivation and scoring"],
               ["Email service", "Sending, currently stubbed"],
               ["zod", "Validating every model output"]], mono=[0])),
       sec("guard", "Guardrails", None,
           limits(("Redact before AI", "Personal details never reach the model; verified with a test CV containing a real-format phone, email and profile link."),
                  ("The model never sees the job description", "Rubrics are derived from past-hire profiles."),
                  ("Evidence or no score", "A criterion without a verbatim quote is rejected."),
                  ("Human confirmation", "No message is ever sent on the model's say-so."),
                  ("Private files", "No public URL exists for any CV."),
                  ("Injection scan", "Flags suspicious CV text instead of silently changing the score."))),
       sec("tests", "Testing and what I learned", None,
           P("Eight automated tests cover the rules that must never break: redaction, the decision state machine, double-send protection and rubric weights. The core loop was run end to end against real services, locally and on the live deployment."),
           table(["Cut for time", "Why it was safe to cut"], [
               ["Rubric approval screen", "The rubric was derived once and inserted pre-approved by a script"],
               ["Writing-style signals on CVs", "Advisory only, not part of the safety loop"],
               ["Bias-check page, cost dashboard, retention job", "Needed time, not safety"],
               ["Real email sending", "No sending key was available; sends are logged and recorded with a stub id"]]),
           callout("This was a course assignment, so the repo also holds the course's case data. The page here describes the build in my own words.", label="Note")),
       case_sec('AI and its Application', 'Term 1 Case 02: the Hiring Backlog', '28 Sep 2026', 'A Series A logistics software company growing from 40 to 70 people has no HR function, so its founder is the hiring manager for every role. Two product roles have been open for eleven weeks: sixty applications, nineteen opened, no offers, and two strong candidates lost to slow replies. The problem is not volume but that every review starts from scratch. The task: build a tool that screens CVs against the role and the profile of past successful hires, and leaves the decision with the founder.', [['Problem statement (PDF, 3 pages)', 'Brief'], ['Components map (PNG): the blank map to fill in', 'Template'], ['Seed data: resumes, job descriptions, past hires (three link folders)', 'Data'], ['Session deck (PDF)', 'Slides']]),
       repo_sec("kargo-hr-dashboard", "Read `CONTEXT.md` first; it has the full build log, every deviation and every bug found."),
   ])

# ---------------------------------------------------------------- 3 Meera bot
mk("meera-voice-bot", "meera-voice-bot", "Voice Bot",
   "Project case study · Telegram bot · drafting LinkedIn posts in someone's own voice",
   "A Telegram bot that turns a raw note into a LinkedIn post draft in the writer's own voice, and refuses to draft anything not worth posting.",
   "The writer sends a rough thought as a text message. The bot filters junk, scores whether the note deserves a post, optionally checks the news for a relevant, verifiable fact, drafts in her voice profile, and sends the draft back. It never posts anything itself.",
   [("0-10", "Worth-it score"), ("6", "Draft threshold"), ("4", "Pipeline steps"), ("0", "Auto-posts")],
   "Case study of a Telegram bot that drafts LinkedIn posts: junk filter, scoring threshold, optional Google News check with a verify block, Gemini drafting, serverless webhook on Vercel.",
   [
       sec("why", "The brief", "Good ideas arrive as messy notes at inconvenient times, and generic AI posts sound like nobody.",
           P("The goal is to keep the writer's voice and her judgment. The bot saves time on the first draft, but she is always the last check before anything reaches LinkedIn."),
           table(["Problem", "Choice made"], [
               ["Not every note deserves a post", "A 0 to 10 score; below 6 she gets a one-line reason and no draft"],
               ["A fact published in her name that she did not check", "If news is used, a verify block (headline, source, date, link) is added to the draft"],
               ["Spam and misuse", "A cheap filter before any model call, and an optional lock to one chat"]])),
       sec("how", "How it works", None,
           steps(("She sends a note on Telegram.", "Telegram calls a webhook on Vercel for every message, so there is no polling loop."),
                 ("Junk filter.", "Too short, spam or too long is rejected without a model call."),
                 ("Score.", "Gemini Flash rates the note; under 6 stops here with an explanation."),
                 ("Search phrase and news.", "If the note has a real-world topic, the top Google News result is fetched (no key needed). This step is best effort."),
                 ("Draft.", "The voice profile plus the note, and the news only if genuinely relevant."),
                 ("Send back.", "The draft returns in the same chat."))),
       sec("stack", "Stack and parts", None,
           table(["File", "What it does"], [
               ["api/telegram.js", "The webhook; runs the pipeline in order"],
               ["lib/guardrails.js", "Cheap checks and the optional chat lock"],
               ["lib/scoring.js", "Scores a note and gives a reason; threshold is 6"],
               ["lib/keywords.js, lib/googleNews.js", "Search phrase and the news verify block"],
               ["lib/gemini.js, lib/telegram.js", "Drafting and sending"],
               ["prompts/", "The voice profile and instructions"]], mono=[0])),
       sec("guard", "Guardrails", None,
           limits(("Draft only", "It never posts on her behalf."),
                  ("Reason on rejection", "A low score always comes with one line on why."),
                  ("Verify block", "Any news-based claim is shown with its source for her to check."),
                  ("Best-effort extras", "News failing never blocks a draft."))),
       sec("tests", "Testing and what I learned", None,
           P("It was checked by hand against real notes while building. The repo has no automated test suite yet, which is the first thing I would add: the scoring threshold and the junk filter are easy to pin down with tests."),
           lst(("open", "Add tests for the junk filter and the scoring threshold."),
               ("open", "Log rejected notes so the threshold can be tuned from real data."))),
       case_sec('AI and its Application', 'Term 1 Case 01: the Content Backlog', '22 Sep 2026', 'The founder of a skincare brand has a strong, science-led voice and a LinkedIn post that drove 340 profile visits in two days, but has not posted in eleven weeks. She drops two or three notes a week into a Telegram channel (about sixty captured fragments in eight months, none became posts) and has forty abandoned drafts; a hired writer did not fix it. She wants to keep the Telegram habit and have a system pick the notes worth developing, draft a post that references something current, and aim for three posts a week. The task: write an automation brief, work through the nine checks, map the components, and set up a Telegram bot.', [['Problem statement (PDF, 2 pages) with four deliverables: automation brief, nine checks, components map, Telegram bot', 'Brief'], ['Solution template (DOCX)', 'Template'], ['Telegram setup guide (PDF)', 'Pre-read'], ['Seed data (PDF) and a test cases folder', 'Data']]),
       repo_sec("meera-voice-bot", "The README has the file map and the pipeline diagram."),
   ])

# ---------------------------------------------------------------- 4 Phlatbot
mk("phlatbot", "Phlatbot", "Phlatmatch",
   "Project case study · group decision tool · flat hunting for three flatmates",
   "A flat-search helper that captures each flatmate's constraints, filters listings with plain rules, and runs a blind vote. It never picks a flat for them.",
   "Three people looking for one flat means three sets of constraints and endless group chats. Each person gets a private link to set theirs; listings arrive by forwarding them to a Telegram bot; "
   "a deterministic engine does the filtering; and the vote is revealed only once everyone has voted.",
   [("3", "People, 3 private links"), ("3", "Narrow AI jobs"), ("Top 3", "Shortlist for voting"), ("6", "Test files")],
   "Case study of a flat-hunting group decision app: per-person private links, hard and soft constraints, deterministic listing filter, Telegram listing intake, blind vote reveal, installable web app.",
   [
       sec("why", "The brief", "Group decisions fail when preferences stay implicit and the loudest person wins.",
           P("The tool makes each person's constraints explicit up front, applies them the same way to every listing, and structures a blind vote. The decision stays with the group."),
           table(["Decision", "Choice"], [
               ["Rent limit", "Each person's share, compared against the monthly rent divided by three"],
               ["A factor the listing does not mention", "Counts as zero and shows as no data, distinct from an explicit no"],
               ["Missing must-have details", "The bot asks the person who submitted the listing, in one message"],
               ["Shortlist", "Top 3 go to a vote; other qualifying listings appear as also qualified"]])),
       sec("how", "How it works", None,
           steps(("Everyone sets constraints.", "A private link per person opens an installable web app with Home, Constraints, Shortlist and History."),
                 ("Listings come in through Telegram.", "Forward or paste a listing; the bot extracts the fields, asks about anything missing, then waits for a yes or edit."),
                 ("Rules do the filtering.", "Hard constraints are checked deterministically, with fuzzy matching on no-go words that the person confirms in the app."),
                 ("A digest goes out.", "A web push notification tells everyone the shortlist is ready; an empty day says so honestly."),
                 ("Blind vote.", "Votes are revealed together, and the group decides."))),
       sec("stack", "Stack and parts", None,
           table(["Part", "What it does"], [
               ["Next.js on Vercel", "The web app; installable to a phone home screen"],
               ["Supabase Postgres", "All data, service role only, with migrations in the repo"],
               ["Gemini", "Only three jobs: extract listing fields, write the narrative from computed results, classify whether a custom factor is about housing"],
               ["Telegram bot", "Listing intake only"],
               ["Leaflet maps, web push", "Location view and the digest alert"]], mono=[0])),
       sec("guard", "Guardrails", None,
           limits(("Never picks a flat", "It structures the choice and stops there."),
                  ("AI kept narrow", "Verdicts are computed by code; the model only extracts and explains."),
                  ("Data locked down", "Row-level security is on with no policies, so only the server can read data."),
                  ("Preview before production", "Work happens on a dev branch with a Vercel preview; main is release only."))),
       sec("tests", "Testing and what I learned", None,
           P("The repo has a Vitest suite covering the rules and the engine. The decisions table in the repo records every choice agreed with the group, which turned out to be the most useful part to write down."),
           lst(("open", "Real-world listing formats vary a lot, so extraction needs more samples over time."))),
       repo_sec("Phlatbot", "The README has the full decisions table and the development commands."),
   ])

# ---------------------------------------------------------------- 5 Movie Match
mk("movie-match", "Movie-Match", "Movie Match",
   "Project case study · consumer app · two people, one movie, tonight",
   "A movie and series matchmaker for two people who can never agree: each answers independently, both swipe, and a match shows exactly where to stream it in India.",
   "The product is the mechanic: two people set preferences separately, an AI step reconciles them into one search brief, and both swipe the same 30 titles in a different order. A match appears on both screens at once with the streaming platforms.",
   [("2", "People per session"), ("30", "Titles per round"), ("2", "Rounds, then top 5"), ("4", "External connections")],
   "Case study of a two-person movie picker: independent preference forms, QR code join, AI-generated search brief, swipe cards, simultaneous match, Indian streaming availability, history-based refinement.",
   [
       sec("why", "The brief", "Two people, endless scrolling, no decision.",
           P("This is not a recommendation engine and not a solo watchlist. The independent-then-reconciled, swipe-to-consensus mechanic is the product. Every design choice serves one outcome: stop scrolling, stop negotiating, watch something tonight."),
           table(["Design goal", "How it shows up"], [
               ["Fast to start", "A QR code or link puts the second person in the same session"],
               ["Honest preferences", "Neither person sees the other's answers"],
               ["A match feels like an event", "Both screens show it at the same moment, with where to watch"],
               ["Gets better with use", "Past sessions and post-watch ratings refine future pools"]])),
       sec("how", "How it works", None,
           steps(("Partner A sets preferences.", "Mood (with a free-text option), language, movies or series, minimum rating and era."),
                 ("Partner B joins by QR code or link", "and fills in the same form without seeing A's answers."),
                 ("An AI step writes one search brief", "from both profiles, structured fields and free text together; 30 titles are pulled to fit."),
                 ("Both swipe the same titles", "in an independently randomised order."),
                 ("A match shows on both screens", "with full details and the streaming platforms in India, each linked."),
                 ("No match?", "A second pool leans on what both liked; after that, the top 5 by combined score for a manual pick."))),
       sec("stack", "Stack and parts", None,
           table(["Part", "What it does"], [
               ["Next.js", "The app, mobile first"],
               ["Supabase", "Sessions, swipes, history"],
               ["Gemini", "The search brief and learning from watch history"],
               ["A film database API", "Titles, posters and ratings"],
               ["A streaming-availability API", "Where each title streams in India"],
               ["Framer Motion, QR code library", "Swipe feel and the join code"]], mono=[0])),
       sec("guard", "Design rules and limits", None,
           limits(("Keys in env vars", "Every external key is an environment variable, an explicit requirement."),
                  ("Project memory in the repo", "A standing context file keeps the project continuous across Claude accounts and sessions."),
                  ("Honest rating caveat", "A 9+ minimum shows a note that very few titles qualify, based on a verified constraint."),
                  ("Simple by default", "Every element on screen has to earn its place."))),
       sec("tests", "Testing and what I learned", None,
           P("It was verified by hand during the build, and the repo's context file logs the bugs found and fixed. There is no automated test suite yet."),
           lst(("open", "Add tests for the matching logic and the round transitions."))),
       origin_sec('A starter build, not tied to a case brief I could find. It is kept here as a worked example: two people who cannot agree what to watch.'),
       repo_sec("Movie-Match", "`CLAUDE.md` holds the full flow, the design philosophy and the build notes."),
   ])

# ---------------------------------------------------------------- 6 Signal monitor
mk("account-signal-monitor", "account-signal-monitor", "Account Signal Monitor",
   "Project case study · sales intelligence · fresh buying signals, ranked every morning",
   "A monitor that watches 50 target accounts daily, finds verified trigger events in the news, ranks each account from 1 to 10, and emails a Hot List every morning.",
   "Reaching out with no reason is noise, and two weeks late is too late. This app finds real events, scores them in code (not by the model), explains why an account matters now, and never overwrites anything the seller wrote. "
   "Notes, CRM fields and system fields are separated and the separation is enforced three ways.",
   [("50", "Accounts watched"), ("2", "Daily jobs"), ("6+7", "Gates plus validators"), ("3", "Ways ownership is enforced")],
   "Case study of a B2B account signal monitor: daily news ingest, verification gates, Gemini fact extraction, scoring in code, time decay, morning Hot List email, CRM sync, write-safety guarantees.",
   [
       sec("why", "The brief", "A seller of workforce software needs to know the moment an account has a reason to talk.",
           P("The target was a seller of time, attendance, shifts, leave and payroll software to mid-market companies in India. The tool had to be trustworthy enough to act on: verified events only, a stored reason for every score, and no surprises in the seller's own data."),
           table(["Goal", "How the build serves it"], [
               ["Timely", "Ingest at 06:00 and a morning job at 08:00 India time, every day"],
               ["Verified", "Six gates in code, then fact extraction into a fixed schema, then seven validators"],
               ["Explainable", "Every score has a stored breakdown shown as why this rating"],
               ["Respectful of the seller's work", "The system can only write its own columns"]])),
       sec("how", "How it works", None,
           steps(("Discover.", "News is found through RSS search, with a fallback source, then fetched from the publisher, respecting robots rules and throttling."),
                 ("Verify and extract.", "Gates reject weak items; Gemini extracts facts into a fixed JSON schema; validators check the result."),
                 ("Cluster.", "One story from several outlets counts once."),
                 ("Score in code.", "Best event plus half the second best, plus fit, relationship, activity, convergence and competitor mention, with time decay. Bands: Hot, Warm, Cold."),
                 ("Lanes.", "Prospects get outreach; customers get churn risk, expansion or re-engage."),
                 ("Morning email.", "A Hot List of the top 10, never padded: new accounts, updates on accounts already sent, and a one-line still on the list. A send lock prevents doubles."))),
       sec("stack", "Stack and parts", None,
           table(["Part", "What it does"], [
               ["Next.js on Vercel with scheduled jobs", "Dashboard, ingest and the morning job"],
               ["Supabase Postgres (with an in-process Postgres for local runs)", "Accounts, events, scores"],
               ["Gemini Flash", "Fact extraction only"],
               ["cheerio, XML parser, robots parser", "Fetching and reading publisher pages politely"],
               ["Resend", "The morning email"],
               ["GSAP", "Dashboard motion"]], mono=[0])),
       sec("guard", "Guardrails", None,
           limits(("Three column groups", "Seller-owned, CRM-owned and system-owned, each written by one party only."),
                  ("Enforced three ways", "In code (it throws), in the database (a trigger) and in a test that checks notes stay byte-identical after a full run."),
                  ("Scoring is not AI", "The model extracts facts; code decides the score."),
                  ("Hot needs a fresh confirmed event", "No Hot rating from fit alone."),
                  ("CI protects the context file", "The build fails if code changes without the project context file."))),
       sec("tests", "Testing and what I learned", None,
           P("The repo has a test suite including the write-safety test, an eval folder, and a documented checklist, decisions log, components map and demo script. The components map is kept as an image in the docs."),
           lst(("open", "The sign-in on the test build is open by design; real use needs proper auth."))),
       case_sec('AI and its Applications', 'Final examination problem statement: B2B Account Signal Monitor', '10 Oct 2026', 'A salesperson selling workforce management software in India manages ten accounts and loses on timing: outreach with no trigger is noise, and outreach two weeks after a trigger is too late. Triggers include headcount expansion, a new HR or operations head, workforce digitalisation statements, funding rounds and operational problems, scattered across news and posts. The system should watch accounts, tell him twice a week which are warm and why, let quiet accounts drop in priority, and email a Monday and Thursday Hot List with a one-line summary and a drafted outreach angle each. The key rule: it may write only signal-derived columns and must never overwrite his own notes, last-contact dates or commentary. Exam rules: live external data where possible, Gemini Flash for all AI tasks, deploy on Vercel with a GitHub repo and a components map.', [['Problem statement booklet (PDF, emailed by the instructor)', 'Brief'], ['End-of-term build details (document)', 'Instructions']]),
       repo_sec("account-signal-monitor", "Read `docs/PROJECT_CONTEXT.md` first, then `docs/DECISIONS.md` and `docs/BUILD_CHECKLIST.md`."),
   ])

# ---------------------------------------------------------------- 7 Glowleaf
mk("glowleaf-creator-outreach", "glowleaf-creator-outreach", "Creator Outreach",
   "Project case study · outreach automation · every invitation ends in one clear status",
   "Upload a creator roster and every creator gets an invitation, replies are handled within approved fees, and each invitation ends as confirmed, declined, no response or escalated.",
   "The manager uploads a sheet and gets one summary within two hours. The key design choice: the AI model only labels replies; a plain rules engine decides every action, so no clever email can talk the system into a higher fee.",
   [("4", "Final statuses"), ("2h", "To one summary"), ("14", "Test files"), ("9+", "Guardrails, each tested")],
   "Case study of a creator outreach automation: roster upload, invitation emails, reply labelling by a model, deterministic fee rules, escalation, opt-out handling, idempotency, evals and cost limits.",
   [
       sec("why", "The brief", "Negotiating fees with dozens of creators by email is repetitive and easy to get wrong.",
           P("The system sends the invitations, reads the replies and either confirms, counters once within the approved fee, or hands the case to a human. The manager gets one clear summary of where everyone ended up."),
           table(["Final status", "Meaning"], [
               [{"pill": "CONFIRMED", "kind": "yes"}, "Agreed within the approved fee"],
               [{"pill": "DECLINED", "kind": "no"}, "Creator said no or opted out; no more emails"],
               [{"pill": "NO_RESPONSE", "kind": "gap"}, "No reply after one reminder"],
               [{"pill": "ESCALATED", "kind": "partial"}, "Needs a human"]])),
       sec("how", "How it works", None,
           steps(("Upload.", "A spreadsheet or JSON with a Creators sheet and an Invitations sheet. An incomplete file blocks all emails and tells the manager."),
                 ("Invite.", "Each creator gets an invitation email, with idempotency keys so nothing sends twice."),
                 ("Label replies.", "The model labels what a reply means. It never sees the maximum fee."),
                 ("Decide.", "A rules engine chooses the action: confirm, one counter, one clarification, one reminder, or escalate."),
                 ("Summarise.", "One creator outreach summary, in the manager's required line format, within two hours."))),
       sec("stack", "Stack and parts", None,
           table(["Part", "What it does"], [
               ["Next.js on Vercel", "App, API and scheduled timers"],
               ["Supabase Postgres", "Invitations, counters, outbox, suppression list"],
               ["Model labeller with an offline fallback", "Labels replies; falls back to rules if no model answers"],
               ["Gmail through OAuth, or an email API", "Real sending, or a sandbox that stores and never sends"],
               ["zod, Vitest, GitHub Actions", "Validation, tests, CI"],
               ["xlsx, GSAP", "Reading rosters and dashboard motion"]], mono=[0])),
       sec("guard", "Guardrails", "Each guardrail exists in code and has a test or an eval.",
           limits(("Fee cap", "Never agree above the maximum; every outgoing email is scanned and blocked if it states a higher fee."),
                  ("Model kept blind", "The model never receives the maximum fee, and its output is validated; invalid output escalates."),
                  ("One chance each", "One counter, one clarification and one reminder per invitation, enforced in the database."),
                  ("Opt-out is final", "A suppression list is checked before every send."),
                  ("Prompt injection", "Replies cannot change the rules because the model only labels."),
                  ("Cost limits", "A cost log per call with an alert level and a kill level."))),
       sec("tests", "Testing and what I learned", None,
           P("Unit tests cover the rules, outbox, labeller and retries, and end-to-end evals run against a local sandbox. A sandbox mode stores emails instead of sending them, so the demo is safe, and a separate live mode sends from the manager's own mailbox. "
             "A 54-second demo video and a full set of docs (architecture, guardrails, runbook, API, cost, testing) sit in the repo."),
           lst(("done", "Guardrail table verified against tests and evals."),
               ("open", "More real reply wording to widen the labeller's examples."))),
       case_sec('AI with Mihirr Sose', 'Term 2 Mid-term Build: Glowleaf Skincare', '28 Nov 2026', "A Mumbai skincare brand runs about four influencer campaigns a month, each needing 12 to 15 micro-creators. The brand manager emails every creator herself and negotiates fees one by one, so locking a campaign takes about nine days and roughly one deal in four closes above the approved rate. The owner wants deals closed in a day. The manager uploads a roster workbook (creators with standard and maximum fees, plus the campaign invitations) and hears back once. Rules: offer the standard fee, agree up to a creator's approved maximum, never beyond it; treat unclear replies as a no after one clarification; send one reminder; respect opt-outs; escalate anything the brief does not cover, such as exclusivity or content reuse. Output is one email per escalation and a single summary with one line per invitation. An incomplete file means nothing is sent.", [['Problem statement (PDF), one per section', 'Brief'], ['Input template (spreadsheet)', 'Template'], ['Evaluation rubrics (document)', 'Rubric'], ['Submission form', 'Form']]),
       repo_sec("glowleaf-creator-outreach", "The README has the API table and quick start that needs no keys."),
   ])

# ---------------------------------------------------------------- 8 Franchise engine
mk("franchise-engine", "franchise-engine", "Franchise Partner Engine",
   "Project case study · hackathon build · fair, explainable franchise selection",
   "An engine that screens franchise applicants, enforces a never-two-stores-in-one-pin rule and territory limits, and explains every decision in a reason ledger. AI explains; it never decides.",
   "Built for a hackathon case about a fashion retailer scaling through franchise partners, together with a teammate. Upload the applications sheet or load the sample data. A deterministic engine applies the rules, scores each applicant and records why. "
   "The app works fully with no AI at all.",
   [("30", "Synthetic applicants in the demo"), ("3", "Demo onboarding records"), ("0", "Status changes by AI"), ("5", "Test files")],
   "Case study of a franchise partner screening engine: Excel upload, deterministic rules, territory capacity, reason ledger, AI explanations that never change a status, onboarding timeline and fallbacks.",
   [
       sec("why", "The brief", "Choosing franchise partners by hand is slow, uneven and hard to defend.",
           P("The business rule: never two stores in one pin code. Beyond that, territory capacity limits and editable checks. Every applicant needs a status, a score and a plain reason that a reviewer can read and challenge."),
           table(["Goal", "How the build serves it"], [
               ["Consistent", "One deterministic engine applies the same checks to everyone"],
               ["Explainable", "A reason ledger lists every check and its result"],
               ["Safe with AI", "AI rewrites explanations, rates business relevance (reviewers can override), and powers chat. It never changes a status or score"],
               ["Always demo-able", "Every external dependency has a fallback, so the page never errors"]])),
       sec("how", "How it works", None,
           steps(("Load applications.", "Upload the Excel in the template format or load the sample data."),
                 ("Run the engine.", "Rules, territory capacity and editable checks produce statuses and scores."),
                 ("Read the ledger.", "Each applicant has a reason ledger; AI can rewrite it in plain language."),
                 ("Review.", "Reviewers can override relevance ratings and confirm flagged contradictions."),
                 ("Onboard.", "Selected partners move into an onboarding timeline across stores, shown as a Gantt view."))),
       sec("stack", "Stack and parts", None,
           table(["Part", "What it does"], [
               ["Next.js on Vercel", "App and guide page"],
               ["Neon Postgres, private blob storage", "Data and files, with browser storage as a fallback"],
               ["An AI gateway", "Explanations, relevance ratings, chat; validated with zod"],
               ["shadcn/ui, zustand, GSAP", "Plain UI, state, motion"],
               ["xlsx", "Reading and exporting the applications sheet"]], mono=[0])),
       sec("guard", "Ground rules", None,
           limits(("No invented facts", "Gaps stay blank and editable; nothing is made up."),
                  ("Official sources only", "General reference material comes from official sources, else the answer says to confirm with the brand's legal or accounting team."),
                  ("AI never decides", "The engine always wins; model output is validated and only changes wording."),
                  ("No login, no paywall", "The link must keep working for reviewers, so every dependency has a fallback."),
                  ("Secrets never committed", "The example env file lists names only."))),
       sec("tests", "Testing and what I learned", None,
           P("The repo has unit tests plus demo and end-to-end checks, a synthetic 30-applicant sheet with deliberate traps, and a change log that every change must update. "
             "The most useful lesson: writing the ground rules first made later decisions fast."),
           lst(("open", "Money terms in the onboarding demo are blank on purpose, because no real terms were given."))),
       case_sec('Operations and Supply Chain', 'AI x Ops Hackathon, Case 1', '26 Oct 2026', 'A team hackathon: submit a working MVP, a one-minute demo and an eight-slide deck, with the MVP kept live for judges to test with their own data.', [['Hackathon overview document', 'Brief'], ['Submission format: doc with demo, MVP and deck links', 'Instructions']]),
       repo_sec("franchise-engine", "`CLAUDE.md` is the project context file: architecture, decisions, env vars, how to run and deploy, and the change log."),
   ])
print("wrote 8 specs")
