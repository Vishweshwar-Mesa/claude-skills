# Attendance threshold alerts
**Schedule:** nightly about 21:50 `{{TIMEZONE}}` · **Purpose:** proactive attendance alerts, and keeping the tracker page's embedded snapshot fresh overnight.

**Sources:** LMS connector, memory, artifact tools. Lean: no exploration.

**Standing rule:** "classes I can miss" is always measured against the 75% line only. The 50% line is only the marker for the re-exam fee alert. Never report a "can miss to stay above 50%" number.

**Steps**
1. Get today's date. Read the status file `{{MEMORY_PROJECT_PATH}}/areas/attendance-status.md`. If missing, treat as a first baseline: compute rows, write the file, refresh the snapshot, skip alerts.
2. Fetch the attendance summary, the course list and the schedule for the next 60 days. Count remaining attendance-required, non-cancelled sessions per course. Build one row per tracked course (attended, totalSoFar, remaining, status), plus an "untracked" row for courses that have sessions but no tracked attendance.
3. Refresh the tracker snapshot: get the artifact `{{ATTENDANCE_TRACKER_ARTIFACT_SLUG}}`, read its `index.html`, copy the exact `SNAPSHOT` block, and replace only that block with the new rows (same shape, new date and time). If the block doesn't match closely enough to build an exact edit, skip silently, note it in the status file, and continue. Confirm the edit produced a new version.
4. Alerts (compare with the previous status): newly below 75%; newly unrecoverable at 75% even if every remaining class is attended; a course ended below 75%; at or below 50% (re-exam fee line). Skip anything already in the dedup log inside its window (72 hours, or 7 days for the 50% line). New items: one chat message with plain numbers and a link to the tracker, one email to `{{ALERT_EMAIL}}`, and dedup lines.
5. Deep check only if the last one is missing or 2+ days old: recent announcements mentioning "attendance" or "mandatory", cancelled sessions or holidays in the next 14 days, any new course. Report only new items.
6. Write the status file: date, last deep check, whether the snapshot refresh worked, one line per course.

**Guardrails:** touch only that one artifact and only its `SNAPSHOT` block, never markup, styling or script. Never email a bulk address. If the LMS is unavailable, say so once and don't mark the run done. Don't change thresholds without being asked. A succeeded run is not proof: sanity-check one real number.
