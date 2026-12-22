# SCREEN GUIDE: what to do on each Bolna screen, for this case
Use when the student says "guide me", "I am on the <tab> screen", "what do I do now", or pastes or describes a screenshot. Never guess the screen: if a screenshot or description is given, name the tab you see (from the table in bolna-config.md) and give only that tab's steps. If the screen does not match anything listed here, say so and give the closest tab. The Bolna UI can change; trust what the student sees over this file.

For each tab give four things: DO (exact values for this case), CHECK (how to see it worked), COMMON MISTAKE, THEN (next tab).

| Tab | DO | CHECK | COMMON MISTAKE |
|---|---|---|---|
| Agent: welcome and prompt | New agents default to Hindi (seen 22 Dec): in the Canvas, use the plus sign, add English, make it default. The prompt goes in the sectioned Canvas editor. Paste the welcome message and the prompt from the pack. Add a test value for every {{variable}}. Turn Hangup using a prompt ON and paste its rule | Chat with agent: greeting says AI and recording; no empty variable spoken | Forgetting Save agent; a variable with no test value |
| Intelligence | Pick the model and temperature the pack names; tokens per reply 300 | Cost per min in the header changed as expected | Large model chosen without testing speed |
| Intelligence: Knowledge base | Only if DATA PLACEMENT below says so. Upload PDF or URL; wait for status "processed" | Ask a question only the document answers | Testing before it is processed; putting per-customer data here |
| Languages | Voice and transcriber per language from the pack; add keywords (names of doctors, brands, places) | Speak a name from the keywords and read the transcript | Deprecated v2.5 Turbo voice |
| Engine | Endpointing, interrupt words, silence hangup, max call length from the pack | Pause mid-number in a test call: agent waits | Endpointing too low; the setting is not available for Sarvam |
| Calling | Noise cancellation ON; voicemail detection for outbound only | Test from a noisy place | Skipping the noise test |
| Tools | One custom function per tool: paste the JSON, put the real key only in the Bearer field; add Transfer Call and the outside action | Execution logs show the request and the reply | Key left in the repo copy; parameter names not matching the pack; no Content-Type on POST |
| Extractions | Add the outcome fields the pack lists | Call History shows them after a call | Skipping it |
| Test | Chat first, then Web Call, then a real phone call | Call History: Timeline per turn, Execution logs per tool | Testing without Save agent |
| Monitor | Read Timeline for median and worst latency; read Execution logs for tool errors | Numbers go to voice_metrics.py | Judging by feel |

# DATA PLACEMENT (decide per case, write the decision in V4 and V0)
For every file or data source the case or pack mentions, place it with this rule and say why in one line:
1. Facts every call needs (opening hours, a short policy, the escalation rule, 10 lines or fewer): in the PROMPT Context section.
2. Long reference text the agent looks up (policy document, price list, FAQ, T&C): Knowledge base (PDF or URL, wait for "processed"). It adds a search step, so only if the prompt would otherwise be too long.
3. Per-customer or changing records (patients, bookings, accounts, balances, claims): NEVER the knowledge base. Reach them through the Sandbox API tools, so the agent reads the real record.
4. Historical data (past calls, transcripts, old tickets, sample logs): not uploaded to Bolna. Use it to (a) write eval cases, (b) set the baseline (cost, handle time), (c) pick the prompt's edge cases. Keep it out of the public repo if it holds personal data; the case companies are fictional, but do not publish seed records beyond what the README needs.
5. Seed records and test phones from the pack: only in the eval set and test log.
6. Nothing in the pack about a source: write "not in the case", use rule 1 or 3, never invent a document.

# VERIFY WITH THE BOLNA CONNECTOR (read-only; fields seen on 23 Dec 2026)
| Step the student says "done" for | Read with | Check |
|---|---|---|
| Wallet credit | get_user_info | wallet balance is above the cost of the planned test calls |
| Agent exists | list_agents | name and status "processed" |
| Default language | get_agent: composition_by_language, tasks[0].task_config (language settings) and the transcriber language | the agent opens in the language the case needs (new agents default to Hindi) |
| Welcome message | get_agent: agent_welcome_message | AI disclosure and recording notice present |
| Prompt | get_agent: agent_prompts or composition_by_language | the four parts, the Objective line, no key; right language set as default |
| Model, temperature, tokens | get_agent: tasks[0].tools_config.llm_agent.llm_config (model, provider, temperature, max_tokens) | match the pack |
| Voice | get_agent: tasks[0].tools_config.synthesizer (provider, provider_config) | Eleven V4 Turbo, not v2.5 |
| Transcriber and keywords | get_agent: tasks[0].tools_config.transcriber (provider, model, language, endpointing, keywords) | keywords include the case names |
| Engine and calling settings | get_agent: tasks[0].task_config (hangup, silence, interruption words, noise cancellation) | match the pack |
| Tools | get_agent: tasks[0].tools_config.api_tools (extract names and methods only, never headers) and a test call | each tool appears; tool request and reply in the execution |
| A test call | list_agent_executions, get_execution | transcript, termination reason, cost, extracted data; pass or fail with the fix |
Verify means: it was done AND it serves the purpose (for example the prompt is present and the call follows it). Use screenshots or the page text only if the connector is not connected.
