# Guardrails for {name}
Fill every section. Empty means not decided yet; say so rather than leaving it out.

- **Purpose and boundary:** what it does, what it never does.
- **Tools and data it may use:** and nothing else.
- **Hard rules:** things that must never happen (no bulk email, no spending, no deleting data it did not create).
- **Verification:** how a run proves its real outcome, not just that it fired. Read back every write.
- **Evals:** five real inputs with the expected result, and how often they run.
- **Cost:** expected cost per run and the cap.
- **Feedback loop:** what is measured and who reviews it.
- **Failure behaviour:** what it says and does when a tool fails (tell the owner once, stop, never guess).
