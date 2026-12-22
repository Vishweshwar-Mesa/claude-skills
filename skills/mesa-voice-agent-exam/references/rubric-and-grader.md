# Rubric, grader questions and answer shapes

Source: MRS 4 brief (rubric, grader questions, low-score reasons) and the Phase 2 deck (defend-your-build slides). Out of 100.

## Rubric and how to earn each line

| Line | Pts | What the grader checks | Evidence to have ready | Common loss |
|---|---|---|---|---|
| Working agent | 25 | Main task completes end to end in a LIVE call | Web-call link that works in a private window; one recorded full call; the Call History row | Works only in a quiet room with a script; link paused or broken (24 h to fix, else 0) |
| Conversation quality | 15 | Short turns, natural speech, interruption handling, tone | Transcript with one or two sentences per turn, one question per turn, numbers spoken as words, ids one character at a time | Long robotic replies, markdown read aloud, three options in one turn |
| Tool calls and integrations | 15 | Correct API calls, error handling, data saved correctly | Execution logs showing each tool request and reply; error map in the prompt; writes only after a clear yes | Wrong tool fires (vague description), retry loop on a write, agent invents data |
| Latency and reliability | 10 | Fast replies, no silence, fallbacks when a provider fails | Per-turn latency (median and worst) from Call History Timeline; filler line on every tool; fallback line when a tool or provider fails | 3 s or more of silence during a tool call; cannot explain where the time goes |
| Edge cases and safety | 10 | Off-topic, compliance, no invented facts, human transfer | Eval rows for each; refusal rule; transfer trigger; "I do not know" rule | Promises the case forbids (for example an approval amount); no transfer path |
| Architecture, code, components map | 10 | Clear diagram, clean repo, simple setup | Swim-lane map in README; tidy repo; setup in 5 steps; key placeholders | Map does not match the build; secrets in repo (0 marks risk); messy repo |
| Testing and metrics | 10 | Test cases, simulated calls, pass rates, metrics | Eval set, test log of 10 or more with pass or fail, pass rate, metrics table | One happy path only; all green with no failures shown |
| Business understanding | 5 | ROI, buyer, fit | One-page note: buyer, pain, cost per call vs human, pilot rule, price | Talks about the stack, not the result |

Level scale used in class (Phase 2): 1 weak (tools do not fire or the agent invents data), 3 good (main flows pass, failures handled), 5 excellent (all of 3 plus numbers, honest limits and a clear defence).

## The six grader questions and strong answer shapes

Answer with one number and one trade-off. Name limits; do not hide them.

1. Why this stack, and what changes at 10,000 calls a day?
   - Stack: cascade (STT then LLM then TTS), because tool calls, strict rules and Indian languages are more reliable than speech-to-speech today (Phase 1 trade-off slide). Managed platform (Bolna) for a pilot; move to an open framework (Pipecat, LiveKit) or Bolna self-hosted when volume, cost or data rules require it.
   - At 10,000 calls a day: concurrency limits per vendor (ask each for the limit and data region), telephony channel capacity, queueing and retry policy for outbound, per-minute platform fee becomes the largest line so negotiate volume pricing, fallback vendors for STT, LLM and TTS, rate limits and timeouts on the Sandbox or client API, monitoring and alerts, evals rerun on every change. Session notes: price per minute drops with volume (about Rs 6 standard, about Rs 4 at 10,000+ minutes, far lower at 1 lakh+), and switching cost is the moat once deployed.
2. Latency of each hop and where the time goes?
   - Formula from the deck: latency = endpointing + STT + LLM time to first token + TTS first audio + network. Bolna docs ranges: endpointing 50 to 300 ms, STT 50 to 150 ms, LLM first token 100 to 400 ms, TTS first audio 80 to 200 ms; target under 600 ms total; realistic 1.5 to 3 s on a real call (session notes). Tool calls add their own time, hidden by the filler line.
   - Give YOUR measured median and worst from Call History Timeline, the slowest hop, and the one fix you made (for example, "endpointing 300 ms cut latency but cut off slow speakers, so I set 450 ms"). Median and p95; callers remember slow turns.
3. What if the LLM or STT provider goes down?
   - Fallback vendor per layer (second STT, second LLM, second TTS), a spoken fallback line ("Sorry, our system is slow, let me connect you to a colleague"), route to the human queue via Transfer Call, no retry loop on writes, alert on error rate. Say what you built and what you only designed.
4. How is hallucination stopped?
   - Grounding: speak only facts from a tool result or the prompt; the API `message` field is the thing to say. Read-back for numbers, dates and ids, wait for a clear yes. "I do not know" rule and refusal plus transfer for out-of-scope. Low temperature (0.2 to 0.4; 0.1 to 0.2 preferred for strict rules). Short prompt. Prove it with one test that tries to make it invent (for example, asks for a free slot the API did not return) and the result.
5. How do you know it is good?
   - Fixed eval set (10 or more), pass rate per scenario, rerun after each change, honest failures and the fix; latency and cost measured, not guessed; LLM judge or manual check of transcripts for unsupported claims. Say what did not work.
6. How to sell it: buyer, cost per call, client saving?
   - Buyer: head of support or customer experience for inbound; head of collections, growth or sales for outbound. Sell the result, not the model ("we call every late borrower before day 3"). Cost per resolved call vs the human cost per resolved call; pilot with a pre-agreed rule; start with one narrow high-volume call type; the agent helps the human team (easy calls to the agent, complex or emotional calls to humans).

Also expect: "What happens when the API is down?" and "What did you try that did not work?"

## Low-score checklist (from the brief), each with the fix

| Low-score reason | Fix |
|---|---|
| Demo works only in a quiet room with a script | Test with noise, interruptions, an unscripted caller, a different accent; turn noise cancellation on |
| Long robotic replies, markdown read aloud | Max tokens 300, two short sentences, no symbols or lists, numbers as words |
| 3 s or more silence during a tool call | Filler line on every tool, warm fallback if the tool is slow |
| Cannot explain latency or cost | Have the numbers from voice_metrics.py and the hop formula ready |
| No tests or only one happy path | 10 or more rows covering failures, edges and safety |
| Hidden limits not named | State limits in the README and one-pager (language coverage, seed-data only, no real payments, write retries) |
