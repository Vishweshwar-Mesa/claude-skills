# End of day summary
**Schedule:** nightly about 21:40 `{{TIMEZONE}}`, after the day's other tasks · **Purpose:** one message listing everything surfaced today, including documents buried inside other documents. It compiles what other tasks logged; it does not re-scan anything.

**Sources:** memory files only. Cloud only.

**Steps**
1. Read the documents log. Keep lines dated today.
2. Read the audit snapshot; if its date is today, pull the notifications and community sections.
3. Read the email-watch status and dedup log; pull items logged today.
4. Send ONE message with three sections: documents and links found today (grouped by source, nested documents indented under their parent), announcements today, and school email alerts today. If there is nothing at all, send a one-line "nothing new today" so silence never has to be interpreted. If the documents log doesn't exist yet, say so and report what the other files hold.
5. Update the standing Documents Index doc `{{DOCS_INDEX_PROJECT_ID}}`: for each document found today (nested ones flattened into their own rows with the parent in the note), add a row to the matching table only if that exact URL isn't already there, newest first. Skip silently if the doc can't be read or written, and then never claim it was updated. Re-read the table and confirm the rows are present.
6. Trim the documents log to the last 7 days, only if step 5 succeeded.
7. Trim the dedup log to the last 14 days (double the longest dedup window), keeping its header. Leave out of the trim any line worth remembering longer, and say so. Skip if the read in step 3 failed.

**Guardrails:** never log in to the LMS, never email anyone, never touch the calendar. One message per day.
