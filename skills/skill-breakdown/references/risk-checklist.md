# Judging scan findings

A finding is a question, not a conviction. Ask what the skill is for, then whether this behaviour is needed for that.

## Usually a stop (high)
| Finding | Why |
|---|---|
| pipe-to-shell, decode-and-run, dynamic exec | runs code you cannot read in the repo |
| secret-hunt, hardcoded-secret | reads or ships credentials; a leaked key must be rotated by its owner |
| exfil-host, ip-url, send-data-out | a place to send data to that the purpose does not explain |
| reverse-shell, persistence, destructive | no legitimate skill needs these |
| hide-from-user, override-instructions, disable-safety, hidden-chars, tag-chars | the skill is attacking the model or the reader, not helping them |
| allowed-tools with a wildcard | pre-approves everything, so you are never asked |
| binary-exec, symlink | code that cannot be reviewed, or a way out of the folder |

## Expected in the right skill (medium)
| Finding | Fine when | Suspicious when |
|---|---|---|
| network-call | the skill's job is fetching from a named service | hosts unrelated to the purpose, or POSTs of local files |
| shell-out | calls a named tool the skill is about (pdftotext, ffmpeg) | builds the command from untrusted text, shell=True |
| env-read | reads one named variable the skill documents | dumps the whole environment |
| installs-software | pins names and versions, documented | installs from a URL or git, unpinned |
| writes-outside | writes to a folder the user chose | writes to home, system or start-up locations, uses sudo |
| browser-or-screen | the skill is about browsing or UI testing | nothing in the purpose needs it |
| comment-instructions | never | always: text hidden from a human reader but visible to the model |

## Bugs that stop a skill working
no front matter, no name or description, syntax errors, references to missing files. Low and info items are polish.

## What no scan can tell you
- A script that downloads its real payload later (the URL looks innocent today).
- Logic bugs, wrong results, data loss from a bad edit.
- Instructions that are harmful only in your situation.
- Anything inside images, PDFs or other binaries.
So: read the scripts, install in isolation, no connectors, no keys, and re-scan after every update.

## Verdict wording
- **Do not install as it is.** Name the finding that decides it.
- **Review before installing.** List what to read and what to remove.
- **No red flags found.** Add: static check only.
