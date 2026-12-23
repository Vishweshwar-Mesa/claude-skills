# SUBMISSION CHECKLIST (what to create, what to push or upload, what to submit)
Source: the MRS 4 brief ("What you submit") and the exam guidelines ("What to submit by 2:00 PM"). Walk it one item at a time (WALK ORDER S7 to S9). Each row: what it is, where it comes from, how to check it.

## A. Due BEFORE you leave to test (cannot go out without these)
| # | Item | What it is | Where it comes from | Check |
|---|---|---|---|---|
| 1 | Pitch deck | 10 slides (outline in templates.md section 10) | Document 2, from the pack | The deck link opens in a private window |
| 2 | Eval set | The list of test cases (templates.md section 7), written once in V5 | Document 1, V5 | At least 10 cases; each has scenario, caller says, expected tool calls, pass rule |

## B. Files to create (the repo or the Drive folder)
README.md (prompt, tool JSON with the key replaced by `Bearer <SANDBOX_KEY>`, architecture diagram, test log, setup steps); prompts/agent_prompt.md; tools/ (one JSON per tool); evals/eval_set.md; evals/test_log.md; docs/ARCHITECTURE.md plus the components map image; docs/ONE_PAGER.md; CHANGELOG.md. With the script route these exist as a skeleton; with the web or Drive route the student creates each file from Document 2.

## C. Push or upload
1. GitHub web route: new PUBLIC repo, Add file, Upload files, Commit. Repeat after every change.
2. Script route: after every change run `scripts/scan_secrets.py`, then commit and push.
3. Drive route: one folder with the same files, shared so the graders can open it (ask the exam team what sharing they accept). Save often.
4. Before every push or upload: search every file for `mesa-s1-` and `Bearer`; the repo must be public and clean.

## D. The submission form (by 2:00 PM; use the 1:30 to 2:00 slot)
| Field | What goes in | How to get it | Check |
|---|---|---|---|
| Use case | The domain, level and one line (say "design document, no code" for D-Hard) | V0 | Matches the case |
| Bolna agent ID | The agent's ID | Shown for the agent in Bolna; with the connector, `list_agents` returns it | Matches the agent you tested |
| BOLNA API KEY | Your Bolna API key | Bolna dashboard, Developers, API Keys, "Create a new API Key" (page: platform.bolna.ai/developers; seen live 23 Dec) | Create it before the exam so it is ready. Paste it ONLY in this form; never in GitHub, Drive, chat, screenshots or the README. Testing in Bolna (chat, web call, get a call) does not need it |
| Call link | A web-call link or a test phone link the grader can open | Bolna Test tab, Web Call (or your test number) | Opens in a private window and the agent answers |
| Pitch deck | Link to the deck | A (1) | Opens without login |
| Eval set | The eval set | A (2) | Same file as in the repo |
| GitHub repo | Your repo link, PUBLIC (or the Drive folder link if you chose Drive) | Route C | Opens in a private window; no keys |
| One-pager | A folder with your prompt, tool JSON and test log | Same files as the repo | Folder opens; no keys |
| Claude history | Link to the one chat you used for the exam | The chat's share option (use the app's own menu; wording differs) | The link opens for someone else |

## E. Final checks (in this order)
1. Agent link works in a private window; the agent is not paused (a broken link at grading: 24 hours to fix, then 0; retest is out of 80).
2. Repo is public; scan finds no key; README has prompt, tool JSON, diagram and test log.
3. Bolna wallet still has credit for the grader's calls.
4. Every form field filled; the Bolna API key is only in the form.
5. Submitted before 2:00 PM. After submitting, do not change the agent.
