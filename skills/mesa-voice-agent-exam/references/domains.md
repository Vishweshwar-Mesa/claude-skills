# Domains A to D (from the MRS 4 brief sample problem statements)

All companies are fictional. All amounts are whole rupees. Mesa assigns one problem at random; everyone starts at Hard. The domain pack (A to D) is released on 23 Dec at the 10:00 briefing, with the Mesa Sandbox API contracts and seed records. Until then everything below that is not quoted from the brief is a DESIGN SUGGESTION: tool names, paths, fields and records must be replaced with the real ones from the pack. Never invent them.

Common to A, B and C (Hard and Medium): at least 2 custom-function tools that call the Mesa Sandbox API, each with a filler line (`pre_call_message`) and a failure line; one outside action (Telegram or email through the sandbox notify endpoint); a human transfer using the Bolna Transfer Call tool; verify the caller before any data or write; a clear "yes" before any write; short spoken replies.

Practice pattern (CareFirst Clinic, same pattern as the exam): verify, look up, write with confirmation, notify, hand off.

## A. Insurance (SecureShield Insurance)

Hard: multilingual motor insurance claims agent, inbound.
- Verify policy holder: policy number plus date of birth.
- Register a new claim (first notice of loss): date, place, damage type, photos link by Telegram. Or give the status of an open claim.
- English, Hindi and one more Indian language; the caller can switch mid-call; keep the same facts after a switch.
- Never promise an approval amount. Transfer to a human for injury or dispute.
Design suggestion (replace with pack names):
- Tools: verify_policy (read), create_claim (write, after a clear yes and a read-back of date, place, damage), get_claim_status (read), send_notification (Telegram: claim number and photo-upload link), transfer to human.
- Prompt specifics: language rule (answer in the caller's language, switch when they switch, numbers in that language's script per the 9 Dec session note), dates read back, claim number spoken one character at a time, a hard rule "never state or imply an approval amount or timeline of payout", injury or dispute words trigger transfer with a spoken summary.
- Edge cases: wrong DOB twice, caller in Hindi then English, caller asks "how much will you pay", injury mentioned, no open claim, duplicate claim, photos link not sent, notify endpoint failure.
- Business case: first notice of loss cost and handle time vs human, 24x7 coverage, language coverage, fewer abandoned calls.
Medium: claim status agent, English and Hindi. Verify the policy, read the status of an open claim, send the status on Telegram. Read-only (no writes).

## B. Airline (SkyBridge Air)

Hard: multi-channel flight rebooking agent, OUTBOUND, after a cancelled flight.
- Verify PNR (booking reference) plus last name.
- Offer up to 3 alternative flights. Rebook only after a clear "yes".
- Send the new itinerary on Telegram and email. If the caller declines all options, make a refund request.
- Same customer record across voice, Telegram and email; the customer never repeats the PNR.
Design suggestion:
- Tools: lookup_booking (read), get_alternatives (read, max 3), rebook (write, once, after a clear yes), request_refund (write), send_notification (Telegram and email), transfer.
- Outbound rules from Phase 1: say who is calling and why, AI disclosure, recording notice, voicemail detection, allowed calling hours, confirm the right person before sharing booking details, offer a callback.
- Prompt specifics: offer options one at a time or as a short list of at most 3 with times spoken naturally; "maybe" is not a yes; read back flight, date, time before rebooking; never rebook twice; carry the PNR in the call variables so the caller never repeats it; multi-channel continuity means the notify call uses the same record id.
- Edge cases: wrong last name, voicemail, caller wants a specific flight that is not offered, all options declined (refund path), rebook API 409 or 500 (no retry on the write), caller asks to speak to a person, Telegram not linked.
- Business case: cost of cancelled-flight call peaks, rebooking within minutes, fewer missed connections, saved agent hours.
Medium: flight status and one-option rebook. Look up the PNR, say the status, offer the first alternative flight, rebook after a "yes", send a Telegram confirmation.

## C. Telecom (Zippy Telecom)

Hard: telecom support agent with warm handoff, INBOUND.
- Verify by registered mobile plus last 4 digits of the account number.
- Diagnose "no internet": check outage in the area, check plan and data balance, run a line test, create a ticket with priority.
- Transfer to a human with a spoken and a written summary: say a short summary to the caller before the transfer, and POST the written summary to the handoff endpoint BEFORE the transfer (the human reads the POSTed summary; the agent cannot speak to the human after Transfer Call).
Design suggestion:
- Tools: verify_customer (read), check_outage (read, by pincode), get_plan_and_balance (read), run_line_test (read or action), create_ticket (write, with priority), post_handoff_summary (write, before transfer), transfer.
- Prompt specifics: diagnostic order is fixed (outage, then balance and plan, then line test, then ticket); priority rule stated explicitly (derive from the pack, else mark Assumed); summary template: who, what was checked and the results, what was tried, why transferring, ticket id; say the summary aloud in one sentence to the caller before the transfer; the human reads the POSTed summary.
- Edge cases: verification fails twice, outage active (do not create a duplicate ticket), data exhausted, line test fails, caller angry (transfer early), the handoff POST fails (still transfer, tell the human verbally, log it).
- Business case: easy calls to the agent and complex or emotional calls to humans (the pitch that worked in the 9 Dec session), containment, handle time.
Medium: data balance and outage agent. Verify the caller, say the data balance and plan expiry, check outage for the pincode, create a ticket if necessary.

## D. Bank (private bank: EMI reminders and card-block calls)

Hard (no code): bank voice AI rollout and go-to-market. A 45-minute DESIGN DEFENCE. Optional demo on the bank APIs. Cover:
1. Client systems map: telephony and contact centre, CRM and tickets, core banking, card systems, messaging, human handoff; for each: what the agent reads, what it writes, owner. Write access is the slowest approval, so start read-only if needed (Phase 2 deck).
2. Deployment and data residency (India): data region per vendor, DPDP Act 2023 (consent, purpose limit, erasure), PII masking in logs and transcripts, access control and audit logs, fallback vendors, vendor retention periods, optional self-hosted option for the bank.
3. A 6-week pilot with a go/no-go rule written before the pilot (for example containment and resolution thresholds, zero compliance breaks, complaint rate not above today, cost per resolved call below human).
4. Cost per call vs a human agent: per-minute parts (telephony, STT, LLM, TTS, platform), cost per resolved call, human cost, break-even.
5. Top 5 risks and mitigations: wrong amount spoken (hallucination), identity failure, regulator rules (RBI recovery hours 8 AM to 7 PM, no threats, no talk with family; BFSI service calls from 1600-series numbers; TRAI DND), vendor outage, customer anger or vulnerable callers.
6. First-meeting plan with the bank: the buyer (head of collections or customer experience), questions to ask, the narrow first use case.
Deliverables for D-Hard: design document (README), pitch deck, cost sheet, risk table, pilot plan, Q&A prep. No code or live agent required (an optional demo can use the bank APIs).

Medium: EMI reminder agent, OUTBOUND. Verify DOB, state the EMI amount and due date, record a promise to pay with a date, send a payment link on Telegram. Follow the KreditKart pattern from Phase 1: greet as an AI, name the company, check identity first, wrong person or two failed checks means no loan details, no threats, repeat the date and ask for a clear confirmation, outbound hours 8 AM to 7 PM.

## Rehearsal samples (use when no pack is pasted)
- Practice problem: CareFirst Clinic (inbound appointment agent, 5 tools). Sample data and test scenarios are in references/exam-day.md under REHEARSAL MODE.
- Phase 1 sample: KreditKart EMI outbound agent (Ravi, Rs 4,200 EMI due on the 5th, last 4 loan digits check).
