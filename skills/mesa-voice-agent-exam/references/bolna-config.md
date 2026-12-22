# Bolna configuration: every tab, defaults and traps

Source: Bolna tutorial deck (16 Dec), Phase 1 and Phase 2 decks, 9 Dec session notes, Bolna email of 17 Dec. Defaults below are class starting points, not rules. Mark anything you change with the reason and the measured effect (that is the defence).

## Flow (ten steps)
Create agent (Agent Studio, three ways: from scratch, template, Auto Build) then Agent tab (prompt) then Intelligence (LLM) then Languages (voice and transcriber) then Engine and Calling then Tools then Test (Chat, Web Call, Get a call) then Phone numbers then Calls and batches then Call History. ALWAYS click Save agent before every test: a test runs the last saved version.

## Tabs and defaults
Seen in the live UI on 22 to 23 Dec 2026 (the UI wins over the decks): new agents default to Hindi; the prompt is edited in a sectioned Canvas; the default voice is Eleven Turbo v2.5 (deprecated: use Eleven V4 Turbo). A Bolna connector exists in the directory (agents, call history, transcripts).


| Tab | Setting | Default / rule |
|---|---|---|
| Header | Voice engine | Cascaded (STT then LLM then TTS). Keep it |
| Header | Cost per min | Agent + telephony + platform. Changes when you change LLM or voice; note each change |
| Agent | Welcome message | Who is calling and why; say it is an AI assistant and that the call is recorded; variables in {{double braces}}. Welcome delay 0. "Ignore user speech" on if noise should not cut the greeting |
| Agent | Prompt (Canvas) | Four parts: Personality, Context, Instructions, Guardrails. Type `{{` for variables, `@` for a function, `#` for a section. Per-language prompts allowed; default language opens the call |
| Agent | Variables | Give every variable a test value or the agent says an empty name |
| Agent | Hangup using a prompt | ON. One rule per case (wrong number, task done, caller asks to end). Silent calls cost minutes |
| Intelligence | Provider and model | A fast model for simple flows (class example: openai gpt-4.1-mini). Smaller models can be much faster; larger follow long prompts better. Test both on the same 5 calls: time to first word and cost per minute |
| Intelligence | Temperature | 0.3 class default; checklist says 0.4 or lower; session note prefers 0.1 to 0.2 for strict industry rules |
| Intelligence | Tokens per reply | 300 (about 200 words). Shorter replies cut TTS cost and latency |
| Intelligence | Knowledge base | PDF or URL only. RAG adds a search step (delay): put facts every call needs in the prompt, long reference facts in the KB. Wait for status "processed" |
| Languages | Voice (TTS) | Per language. ElevenLabs or Cartesia or Sarvam. USE ElevenLabs V4 Turbo; Bolna emailed on 17 Dec that v2.5 Turbo is being deprecated. Compare two voices on cost and naturalness |
| Languages | Transcriber (STT) | Per language. Class: Deepgram (example nova-3) for English, Sarvam for Hindi. Switch rule: "requested or auto detected". Keywords: add brand, product, doctor, airline and place names so STT hears them |
| Engine | Endpointing | 250 ms class default (try 200 to 300; older callers 400 to 500). Deepgram only, not Sarvam. Too low interrupts callers on numbers and addresses |
| Engine | Linear delay | 400 to 500 ms for mid-sentence pauses |
| Engine | Words before interrupt | 2 (raise it in noise to avoid false barge-in) |
| Engine | User online detection | After 8 s of silence the agent asks "are you still there" |
| Engine | Hangup on user silence | 10 s class default; also set a max call length |
| Calling | Noise cancellation | ON; test from a noisy place. Noise suppression blocks steady sounds; background voice cancellation blocks other voices (a TV saying "cancel" can trigger a write) |
| Calling | Voicemail detection | ON for outbound; saves minutes |
| Calling | Allowed time window | Outbound only inside legal hours. Loan recovery 8 AM to 7 PM (RBI). "Bypass" appears when testing outside the window |
| Calling | Telephony provider | Plivo, Twilio, Exotel. Provider far from the caller adds about 100 to 200 ms |
| Tools | Custom function | JSON with `key: custom_task`; see templates. Write manually, or Generate from cURL |
| Tools | Transfer Call | Description (when to transfer), destination (phone number with country code, or SIP trunk), pre-tool message ("Please wait, I am connecting you") |
| Extractions | Webhook, summary, extraction categories | Use for structured outputs after a call (for example outcome, promised date, escalate) and the call summary; pre-defined answers keep outputs clean |
| Test | Chat with agent | Fastest prompt check |
| Test | Web Call (Beta) | Voice through the laptop mic; the exam link |
| Test | Get a call from agent | Real phone, best final check |
| Monitor | Call History | Transcript, recording, Hangup By and Cost, debug (bug icon), Timeline (delay of each turn, use for median and worst), Execution logs (each tool request and reply), the agent card (models that ran) |

## Latency facts (for the defence)
- Latency = endpointing + STT + LLM first token + TTS first audio + network.
- Bolna docs ranges: endpointing 50 to 300 ms; STT 50 to 150 ms; LLM first token 100 to 400 ms; TTS first audio 80 to 200 ms; target under 600 ms in total. Real calls land at 1.5 to 3 s; industry pitch range is 600 ms to 2 s.
- Levers (each with its trade-off): stream every step; faster LLM (may miss rules); short prompt and replies; lower endpointing (may interrupt); lower TTS buffer (speech may sound broken); servers near the caller.
- Report median and p95 (worst). Reduce endpointing first, then test with real callers who pause.

## Cost facts (for the one-pager)
- Example per minute (class example numbers): telephony 0.70, STT 0.60, LLM 0.40, TTS 1.20, platform 1.60 = Rs 4.50 per minute. A 3-minute call = Rs 13.50. At 70% resolved = Rs 19.29 per resolved call. Human call example Rs 45.
- Your real number: Cost per min in the Bolna header times call length, then divide by the resolution rate. TTS and platform fee are often the largest parts.
- Pricing models: per minute, per call, per outcome, platform plus usage.

## Traps (each cost marks or time in class)
- No Save before a test: the test uses the old version.
- CSV column name wrong in a batch: empty names go to every customer. Always run a 2-row batch with your own numbers first.
- Endpointing too low: interrupts on numbers.
- No hangup rule: silent calls cost minutes.
- Vague tool description: the tool fires at the wrong time. Write "Use this when..." with exact phrases, and test each tool with 3 phrases that must call it and 3 that must not.
- Special characters and Latin numerals in prompts: TTS reads them badly. Write numbers as words or in the target script, add pronunciation guides for hard names.
- Paused or broken agent at grading time: 24 hours to fix else 0; retest is out of 80.
- Wallet empty mid-exam: add credit before 10:00.
- Bolna accounts from earlier expired (9 Dec note): use an account that has credit.

## Custom function facts from Bolna's own docs (checked 22 Dec)
- Function calling follows the OpenAI spec. The LLM reads `name` and `description`, decides when to call, extracts parameters from the conversation, Bolna sends the HTTP request, the response goes back to the LLM. The description drives triggering: add synonyms and exact caller phrases.
- Mandatory fields: `name`, `description`, `key`, `method`. `key` is always `custom_task`. Names in `properties` and `param` must match exactly (case-sensitive). Mark only truly essential parameters as required.
- Schema extras: `value.pre_call_webhook_url` and `value.pre_call_webhook_param` notify your system before the tool's main call runs (the Transfer Call tool has the same pre-call webhook, for example to send a transfer reason). For domain C, use this or a separate summary tool to POST the handoff summary BEFORE the transfer; confirm the endpoint in the pack.
- Context variables such as {{agent_id}}, {call_sid}, {{from_number}}, {{to_number}} and any prompt variable can feed function parameters, so the agent never re-asks what it already knows (useful for the airline "never repeat the PNR" rule). Variable syntax differs between the deck ({{name}}) and one docs page ({name}): use what the Agent tab Variables panel shows and test it.
- Bolna calls from three fixed source IPs, shared with other customers; if the API sits behind a firewall allow them and add a secret header (for example X-Api-Secret) that your server checks.
- Troubleshooting: tool not firing means the description does not match caller phrasing (broaden it); API errors mean check URL, auth and headers; missing parameters mean a name mismatch; variables not substituted mean the variable is not defined in the prompt.
- Test the API with curl first, then paste into Bolna.
