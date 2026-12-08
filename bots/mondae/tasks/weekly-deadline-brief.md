# Weekly deadline brief (PDF)
**Schedule:** Sundays about 08:45 `{{TIMEZONE}}` · **Purpose:** a skimmable, shareable PDF of every open deadline and exam, branded Mondae, built from the data the API check already keeps.

**Data source (do not scrape the LMS):** the project-scoped audit snapshot and dedup log under `{{MEMORY_PROJECT_PATH}}/areas/`. Never read bare account-level copies of those files: they can be frozen, orphaned snapshots, and a brief built on one looks current but isn't.

**Freshness:** read the audit's "Full audit date" and any retry notes. If the data isn't from today or yesterday, or the LMS is logged out per the file, say so in a "Data freshness" callout on page 1 with the real date. Any past-due item whose submission status is ambiguous or contradictory gets a VERIFY tag, never a silent DONE or omission.

**Build (Python with reportlab, US Letter):**
- Dark navy header bars, a "where things stand right now" status table, the freshness callout, a master tracker ordered by due date with colored tags (MISSED red, VERIFY/EXAM/UPCOMING amber, DEADLINE gray, DONE green) and a one-line note per item, then a short plain paragraph per live assessment.
- Title "Mondae: Deadline and Assessment Brief"; footer "Mondae, generated <date>, Page N".
- Write "Rs." instead of the rupee glyph (it renders as a box in the built-in font). Don't combine a per-column left-padding override with a nested table in a cell (it raises a TypeError).
- Save as `Deadline_Brief_<YYYY-MM-DD>.pdf`.

**Deliver:** send the PDF as a proactive file with a one-line caption: how many items are VERIFY or MISSED, and whether the data is current or stale.

**Guardrails:** state only what the files say; never invent due dates, weights or statuses. A succeeded run is not proof the data was current.
