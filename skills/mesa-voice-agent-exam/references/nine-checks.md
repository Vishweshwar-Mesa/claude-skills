# The 9 checks (self-contained copy, voice-adapted)

Table columns: # | Check | Group | Question | Evidence from the case | Yes / No / Uncertain.

Kill switches (any No = do not build as asked; build the smaller version and say why):
- 01 Problem Real: is there documented, ongoing evidence of pain (call volume, cost per call, missed bookings)?
- 02 Workflow Repeated: does the call type recur regularly?
- 03 Input Available: do the data and endpoints the agent needs exist and work now (Sandbox API, seed records)?

Sizing (any No = build something smaller):
- 04 Output Valuable: would the buyer pay for or act on a finished call (claim registered, slot booked, ticket created)?
- 05 Impact Measurable: can you track improvement with a number (baseline per call, target)?
- 08 ROI Worth It: does the saving per resolved call clearly beat cost per call? Use Uncertain, not Yes, if the numbers are examples.

Boundary (any No = the agent assists, a human stays at that step):
- 06 Failure Risk OK: if the agent gets it wrong on the phone, what is the consequence (wrong booking, false promise)?
- 07 Judgment Protected: does a human own anything consequential (approvals, refunds, compensation, medical or legal advice)? The transfer rule lives here.
- 09 Owner Clear: is one person accountable for the agent's output at the buyer?

Then name the voice Cut: the one thing the case asks for that a check says not to build (for example, promising an approval amount or fix time) and what to build instead.

# Components map without the script
If `scripts/draw_components_map.py` cannot run (chat only), give the lane table instead: one row per actor, columns Trigger, Input, Context, Processing, AI, Output, one box per row with 2 to 3 short lines, the human row marked GATE. Claude Code draws the PNG in V8.
