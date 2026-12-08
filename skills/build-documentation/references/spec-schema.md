# Spec schema (build-documentation/1)

One JSON file per page.

```
{
  "title": "Browser tab title",
  "brand": "Short name in the top bar",
  "kicker": "Owner or context line above the headline",
  "headline": "One sentence that says the whole thing",
  "lead": "2 to 4 sentences. Supports `code`, **bold**, [text](https://url)",
  "pills": [ {"n": "10", "l": "Scheduled tasks"} ],          // 3 to 4 counts
  "search": "2 to 4 plain sentences for the page's search tag (under 600 chars)",
  "footer": "Left footer text",
  "updated": "2026-12-08",
  "sections": [ Section, ... ]
}
```

## Section
`{ "id": "why", "title": "Why this exists", "nav": "Why", "dek": "one lead-in paragraph", "blocks": [ Block, ... ] }`
`id` becomes the anchor and the nav link. `nav` is optional (defaults to the title).

## Blocks (`type`)

| type | fields | use |
|---|---|---|
| `p` | `text` | a paragraph |
| `steps` | `items: [{t, d}]` | numbered how-it-works steps |
| `cards` | `items: [{idx, title, tag, cadence, text, io}]` | parts, tasks, tools, files |
| `limits` | `items: [{title, text}]` | 2 by N grid of design limits |
| `table` | `head: [..]`, `rows: [[..] or {group, kind}]`, `mono_cols: [i]` | tools, jobs, checks, state files |
| `callout` | `text`, `label?`, `kind?` ("cut" for red) | incidents, where it leaves off |
| `list` | `items: [{mark: "open"/"done", text}]` | open items |
| `swimlane` | `stages?` (default Trigger, Input, Context, Processing, AI, Output), `lanes: [{name, role, stage, lines[] or text, gate?}]`, `arrows?: [[i,j]]`, `caption`, `alt` | component map |
| `prompt` | `text`, `button?`, `lang?` | copy-paste rebuild prompt or a file's content |

Table cells: a string, or `{"pill": "built", "kind": "built"}` for a status pill. Kinds: built, interactive, gap, deleted, yes, no, pass, fail, partial, unverified, done. A row `{"group": "Kill switches", "kind": "kill"}` makes a group header (kinds: kill, sizing, boundary).

Group rows and checks: the Nine checks table is `head: ["Check","Evidence","Yes/No"]` with group rows and `{"pill":"YES","kind":"yes"}` cells.

## Inline text
In every text field: `` `code` ``, `**bold**`, `[label](https://link)`. Everything else is escaped, so raw HTML is never rendered.

## Output
`python3 assets/render_doc.py spec.json out.html [--md README.md]` writes the page and the markdown. The page needs no build step and loads only Google Fonts from outside.

## Credit and feedback (optional top-level fields)
- `creator`: name shown in the hero and footer ("Created by ...") to establish ownership.
- `feedback_url`, `feedback_label`: a link for feedback, normally the repo's Issues page.
- `feedback_email_rev`: the email address written backwards. The page shows a "click to reveal" link that rebuilds it in the browser, so the address is not sitting in the page text for scrapers. Omit if the owner does not want an email.
