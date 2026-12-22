# KNOW YOUR OWN BUILD (read this so you can explain every step to the grader)
The grader asks how you built it and "what would you change". Claude drafts; YOU must be able to say what each step does and do it by hand. Nothing here is magic. Each automatic step below has a by-hand twin.

## What each automatic thing really does
| Thing | What it does, in plain words | Do it by hand |
|---|---|---|
| The prompt Claude writes | A text instruction for the LLM inside Bolna: who the agent is, the steps, what never to say. You paste it into Agent tab, Prompt | Type or paste it yourself; change one line and re-test |
| Tool JSON | A short form that tells Bolna "when the caller needs X, call this web address with these fields and this key" | Tools tab, Custom Function, Write manually, paste, put the key after `Bearer ` |
| `scaffold_repo.py` | Makes a folder with the standard files (README, prompts, tools, evals, docs), scans them for keys, runs `git init` and a first commit, and optionally runs `gh repo create --public --push` | Make the folders and files yourself, create a public repo on github.com, upload (Add file, Upload files) |
| `scan_secrets.py` | Searches every file for things that look like keys (`Bearer <something real>`, `mesa-s1-...`, `.env` files) and stops you pushing them | Use the browser or editor's search for `mesa-s1-` and `Bearer` in every file before uploading |
| Components map script | Draws the swim-lane picture from a small JSON list of actors | Draw the same six columns by hand or in any drawing tool; the table in V3 is enough content |
| `voice_metrics.py` | Calculates median and worst latency and cost per call from numbers you copy out of Bolna | A spreadsheet: sort the per-turn delays, take the middle and the biggest; cost per min times minutes |
| Claude Code prompt | Gives a Claude Code session the instructions to do the repo steps above for you. Optional | Skip it; use the by-hand column |

## What is automatic and what is NOT
Automatic only if you choose it: the repo files and push (Claude Code or a terminal). Never automatic: creating your Bolna account, adding credit, building the agent in Bolna (you paste each part), Telegram `/start`, pasting keys, testing calls, the submission form. Claude in a chat cannot click in Bolna or GitHub for you.

## Make Bolna in your browser, click by click (one tab at a time)
1. Open platform.bolna.ai, log in, check the wallet shows credit.
2. Agent Studio, Build from scratch, name the agent.
3. Agent tab: paste the welcome message, paste the prompt, give each {{variable}} a test value, turn Hangup using a prompt ON.
4. Intelligence: pick the model, temperature, tokens per reply.
5. Languages: voice and transcriber per language; add name keywords.
6. Engine: endpointing, interrupt words, silence hangup, max call length.
7. Calling: noise cancellation ON.
8. Tools: for each tool, Custom Function, paste JSON, key after `Bearer `, Submit. Add Transfer Call.
9. Click Save agent. Test with Chat, then Web Call, then a real phone call.
10. Monitor: Call History, read Timeline and Execution logs. Fix one thing, Save, re-test.
If a screen looks different from these steps, trust the screen and tell Claude which tab you see (Guide mode).

## The viva in five lines (give this to the student after every pack)
1. What problem and whose cost: the buyer, the pain and the baseline.
2. How a call flows: greet, verify, tool, answer, transfer or close.
3. Why each tool and what happens when it fails (filler line, failure line, retry rule).
4. What I tested and what failed, with the numbers (median and worst latency, cost per resolved call).
5. What I changed after testing, and what I would change next.
