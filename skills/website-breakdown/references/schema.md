# Inventory schema: website-breakdown/1

A single JSON file. The explorer reads it directly.

```
{
  "schema": "website-breakdown/1",
  "meta":   { site, url, captured, summary, stack{framework, assets[], fonts, techniques[], notes}, pages[], mapLabel? },
  "tokens": { easings{}, durations{}, breakpoints[], css-vars[], not-extracted },
  "kinds":  { motion, interaction, system, ui, content, a11y },   // id -> one-line meaning
  "items":  [ Item, ... ]
}
```

## meta.pages[]
`{ id, label, path, inspected }`. `id` is a short slug used by items (`global`, `home`, `projects`...). `inspected` says exactly what was done: "live + source", "live", "source code", "not opened".

## Item
| field | required | meaning |
|---|---|---|
| id | yes | Stable. Prefix by page: G global, H home, P projects, C case, M method. Number within page. Never reuse. |
| page | yes | A `meta.pages[].id`. |
| section | yes | Visible section name or system name. Rows group by page and section. |
| name | yes | Short and specific: what a person would call it. |
| kind | yes | One of `kinds`. motion = animation or scroll effect; interaction = control or input; system = engine used by many; ui = static layout; content = copy or data pattern; a11y = accessibility or motion safety. |
| trigger | yes | load, scroll, hover, click, wheel, pointer move, enters viewport, keyboard, environment. |
| what | yes | Plain-language description of what the user sees and feels. 1 to 3 sentences. |
| spec | yes | Object of exact values from source: durations, easings, thresholds, margins, selectors, attributes, storage keys, breakpoints, states. Keys are short labels. |
| code | no | The core of the technique in 1 to 3 lines. Not a full copy of the site's code. |
| difficulty | yes | 1 easy (CSS or small JS), 2 medium (scroll maths, state), 3 hard (WebGL, audio, layout engine). |
| lib | yes | Libraries that do it, plus "none needed" when vanilla is fine. |
| search | yes | 1 to 3 search queries that find good references. Used in Phase 2. |
| also | no | Repeated features: array of `{shot,box,label}`, one per other place the same feature or component is used (same backend or template with different text). The explorer draws a dashed spot at each, lights all of them when the item is picked, and lists them under 'Also used at' with click-to-jump. Use it for fixed badges, section labels, headers, footers, CTA bars, captions, list rows, counters. |
| similar | no | Focus mode: array of `{title,url,why}` links to similar effects found in design or code banks. Only real links that came back from search. |
| demo | no | Integer key into `assets/demos.js` `D`, or null. |
| responsive | no | What changes at phone, tablet, desktop, touch. |
| a11y | no | Reduced motion, focus, ARIA, screen-reader treatment. |
| portkey | no | How to reuse it in the user's own project. Field label comes from `meta.mapLabel`. Rename per project, keep the key. |
| shot, box | no | Screenshot index and `[x%, y%, w%, h%]` hotspot. |

## Rules
1. One item per behaviour. A button that opens a dialog is an item; the dialog is another.
2. Shared engines live under `global`. Page items point to them in `spec` ("reveal: G04").
3. Numbers over adjectives. If unknown, omit the key and note it in `tokens.not-extracted`.
4. Never include the site's copy beyond short labels needed to identify an element. Never include logos or images.
5. Keep ids stable across re-runs so a user's earlier selections still match.

## SHOTS.json (input to build_explorer.py)
A list, one entry per captured screen, in the order items refer to by index (`shot`):
`{ "label": "Home: hero", "group": "Home", "file": "/abs/path/s0.jpg" }`.
`group` is the page name (one explorer tab per group). `file` must exist when the explorer is built. Paths in `examples/tysha.shots.example.json` are relative to the original capture folder and need rewriting.
