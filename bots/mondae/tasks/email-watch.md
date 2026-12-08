# Time-sensitive email watch
**Schedule:** 06:40, 12:40, 17:40 and 21:40 `{{TIMEZONE}}` · **Purpose:** catch genuinely time-bound email, log documents found inside them, and watch that the connectors and sibling tasks are healthy.

**Sources:** Gmail, Drive (read), memory, the scheduled-task list. Cloud only; no browser or device tools.

**Step 0a, sibling watchdog.** List only disabled scheduled tasks. If a device-bound LMS task is disabled because its device is absent, add one line to this run's message (report only; never try to re-enable it, because that needs an approval no one answers in an unattended run). Skip the line if the same flag is in the dedup log within 24 hours. A user-paused task is left alone.

**Step 0b, connector watchdog.** Call the LMS identity check. If it fails and no "connector flagged" entry exists in the dedup log within 24 hours, add one line telling `{{OWNER_NAME}}` to reconnect it, and log it.

**Step 1.** Read the status file for the last check time.

**Step 2.** Search Gmail for threads newer than the last check, excluding promotions and social. Read a thread only when its subject or snippet looks time-sensitive.

**Step 3, what counts as time-sensitive.** An explicit deadline, closing date, RSVP or opt-in date; a form or registration window; an invitation needing a reply soon; a payment or action due within 1 to 3 days. Excluded: receipts, marketing, automated security notices, newsletters, anything with no real time-bound action. School senders are higher priority.

**Document scan (every school email, urgent or not).** Extract every URL from the plain text, even ones mid-sentence. Open Google Doc, Sheet, Form and Drive links with the Drive reader (if it can't open one, just log the URL). Skim a document before looking for a nested level, and only go deeper if it has cues such as "here", "template", "form", "slot" or a per-course list. Append one line per document, nested ones prefixed with an arrow and the parent title, to the documents log: `<date> <time> - Email - <subject> - <url> - <note>`. Don't mention these individually in the chat message.

**Step 4, dedup.** Read the dedup log. If the same signature (deadline name plus due date) was logged in the last 72 hours by any task, skip alerting on it.

**Step 5, alert.** For each new item: a chat message with a warning flag, the deadline, one line of what is needed and the link; an email to `{{ALERT_EMAIL}}`; then append a line to the dedup log and confirm the append succeeded.

**Step 6.** Nothing new and both watchdogs clean: send nothing.

**Step 7.** Write the new last-check time and the threads already flagged. Confirm the write.

**Guardrails:** bulk and faculty distribution addresses (`{{BULK_ADDRESSES_NEVER_EMAIL}}`) are sources to read from, never to write to. The appends and writes are the proof; if one errors, say so in the output.
