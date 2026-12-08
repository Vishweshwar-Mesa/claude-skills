# Phlatmatch: project case study

> Project case study · group decision tool · flat hunting for three flatmates

**A flat-search helper that captures each flatmate's constraints, filters listings with plain rules, and runs a blind vote. It never picks a flat for them.**

Three people looking for one flat means three sets of constraints and endless group chats. Each person gets a private link to set theirs; listings arrive by forwarding them to a Telegram bot; a deterministic engine does the filtering; and the vote is revealed only once everyone has voted.

**3** People, 3 private links | **3** Narrow AI jobs | **Top 3** Shortlist for voting | **6** Test files

## The brief

Group decisions fail when preferences stay implicit and the loudest person wins.

The tool makes each person's constraints explicit up front, applies them the same way to every listing, and structures a blind vote. The decision stays with the group.

| Decision | Choice |
|---|---|
| Rent limit | Each person's share, compared against the monthly rent divided by three |
| A factor the listing does not mention | Counts as zero and shows as no data, distinct from an explicit no |
| Missing must-have details | The bot asks the person who submitted the listing, in one message |
| Shortlist | Top 3 go to a vote; other qualifying listings appear as also qualified |

## How it works

1. **Everyone sets constraints.**: A private link per person opens an installable web app with Home, Constraints, Shortlist and History.
2. **Listings come in through Telegram.**: Forward or paste a listing; the bot extracts the fields, asks about anything missing, then waits for a yes or edit.
3. **Rules do the filtering.**: Hard constraints are checked deterministically, with fuzzy matching on no-go words that the person confirms in the app.
4. **A digest goes out.**: A web push notification tells everyone the shortlist is ready; an empty day says so honestly.
5. **Blind vote.**: Votes are revealed together, and the group decides.

## Stack and parts

| Part | What it does |
|---|---|
| Next.js on Vercel | The web app; installable to a phone home screen |
| Supabase Postgres | All data, service role only, with migrations in the repo |
| Gemini | Only three jobs: extract listing fields, write the narrative from computed results, classify whether a custom factor is about housing |
| Telegram bot | Listing intake only |
| Leaflet maps, web push | Location view and the digest alert |

## Guardrails

- **Never picks a flat**: It structures the choice and stops there.
- **AI kept narrow**: Verdicts are computed by code; the model only extracts and explains.
- **Data locked down**: Row-level security is on with no policies, so only the server can read data.
- **Preview before production**: Work happens on a dev branch with a Vercel preview; main is release only.

## Testing and what I learned

The repo has a Vitest suite covering the rules and the engine. The decisions table in the repo records every choice agreed with the group, which turned out to be the most useful part to write down.

- [ ] Real-world listing formats vary a lot, so extraction needs more samples over time.

## Code and how to reuse it

The code is public: [Phlatbot on GitHub](https://github.com/Vishweshwar-Mesa/Phlatbot). The README has the full decisions table and the development commands.

Secrets live in environment variables only; each repo ships a `.env.example` with names and no values. The repo's own context file is the place to start if you want to continue the build.

---
Created by Vishweshwar Gupta Komaravelli | Feedback: https://github.com/Vishweshwar-Mesa/claude-skills/issues

---
Last updated 2026-12-08
