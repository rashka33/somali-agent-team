# The Free-Tier Guide — building from Somalia without a foreign card

The community's most repeated problem is not skill. It is rails: free tiers that expire, and paid tools that demand a foreign bank card. This guide is the survival stack — what genuinely works for free, what expires, and what to avoid putting anything precious on.

*Prices and limits change often. Everything below was checked against providers' own pages in late 2026 — re-check before you build something important on a limit.*

## The golden rules

1. **Never keep your only data on an expiring free tier.** If the database can vanish in 30 days, your project lives on borrowed time.
2. **"Free" that needs a card is not free for you** if you cannot get that card. Prefer no-card tiers.
3. **Static before servers.** A static site (HTML files) is free forever on several hosts. Reach for a server only when you truly need one.

## Hosting — sites and apps

| Tool | Free tier | Card needed? | Watch out |
|---|---|---|---|
| **Cloudflare Pages** | Generous, sites stay up | No | Best default for landing pages and static apps |
| **GitHub Pages** | Free for public repos | No | Static only; your code is public |
| **Netlify** | Free tier with monthly limits | No | Fine for small sites; watch build-minute limits |
| **Vercel** | Free "hobby" tier | No | For personal projects; commercial use needs paid |
| **Render** | Free web services + Postgres | No | ⚠️ **Free Postgres is deleted after 30 days.** Free web services sleep when idle. Experiments only — never your real data |
| **Hugging Face Spaces** | Free CPU spaces | No | Great for AI demos and small tools; spaces sleep |

## Databases that do not expire

| Tool | Free tier | Card needed? | Note |
|---|---|---|---|
| **Neon** | Free Postgres, stays | No | The direct answer to the Render Postgres problem |
| **Supabase** | Free Postgres + auth + storage | No | Pauses after a week of *total* inactivity; wakes on use |
| **Turso** | Free SQLite-based DB | No | Light and fast for small apps |
| **Cloudflare D1** | Free tier | No | Pairs with Pages/Workers |

## AI you can use while you save for a plan

- **Google AI Studio (Gemini API free tier)** — real, usable daily limits. Enough to learn agents and build prototypes. Too small for a full-time team.
- **DeepSeek** — cheap and capable; the free chat has limits that bite at busy times, and the API is pay-as-you-go at low prices. Availability varies.
- **Codex on a free ChatGPT account** — a real agent that runs this kit's `AGENTS.md` teams, free, with light limits (see `FREE-PATH.md`). The single biggest change for card-less builders.
- **Google Antigravity** — Google's free agent tool for individuals with a Google account; runs this kit's `GEMINI.md` teams.
- **ChatGPT / Claude free apps** — fine for learning and one-off questions, and they run this kit's phone mode (`community-mode/`) well. The free Claude *chat* app cannot run team files — Claude Code needs a paid plan.
- **Ollama (local models)** — free forever on your own computer, no card, no internet needed after download. On a modest laptop the models are small and noticeably weaker, and Somali support in local models is poor today. Good for private English drafting; not a team brain yet.
- **Lovable and similar builders** — the free tier is a tasting menu: a few builds, then it asks for payment. Prototype there if you like; do not let your only copy of a project live behind a paywall you cannot pay.

## The card problem — honest options

- Some builders use a **family member abroad** to hold the one paid subscription (the AI plan) while everything else stays on no-card free tiers. One card, one bill, minimal exposure.
- **Virtual dollar cards** exist in several markets; fees and reliability vary widely. If you try one, test it with the smallest amount first and never keep a balance on it.
- When a tool demands a card "just for verification" on a free trial, treat it as paid: trials convert silently. Set a calendar reminder before the trial ends — or skip it.

## What this means for your agent team

Your team itself can start at **$0** — the free agent routes in `FREE-PATH.md` (Codex on a free ChatGPT account, Antigravity, a free Gemini API key) run the same roles, memory and learning loop as paid. Everything around it — this repo, your files, static hosting for the things your Builder makes, a non-expiring free database — can also cost $0. A paid AI plan is an *upgrade for room* (higher limits, stronger models), not an entry ticket. Start free, keep the stack free, and never let an expiring tier hold the only copy of anything.
