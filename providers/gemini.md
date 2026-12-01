# Connect Gemini — through Antigravity (free) or an API key

Your team runs inside Google's own agent tools, which read the `GEMINI.md` file the setup built in your team folder. There are two honest routes. Both are verified against Google's own documentation (checked Nov 30, 2026).

> ⚠️ **Read this first — old guides are wrong.** On **June 18, 2026**, Google stopped serving "Login with Google" inside **Gemini CLI** for free accounts, Google AI Pro and Google AI Ultra (Google for Developers, Gemini Code Assist deprecations page). If a video or article tells you to sign in to Gemini CLI with your Google account, it is out of date — that door is closed. The routes below are the ones that work now.

## Route A — Antigravity CLI (free, recommended)

Antigravity is Google's successor tool for individuals, and it is **free with a Google account** (also included in AI Pro and Ultra).

1. Download **Antigravity CLI** from Google's Antigravity page and install it for your system.
2. Run it once and **sign in with your Google account** — a free account is enough.
3. **Open your team folder** (the `my-team/` folder the setup built). Antigravity reads `GEMINI.md` by itself.
4. **First message:** ask the Coordinator: *"Introduce my team. Read my MEMORY.md back to me, then write today's first daily log entry."* If it answers with your name and your team's roles, you are connected.

## Route B — Gemini CLI with a free API key

For people who prefer the classic Gemini CLI. It no longer accepts Google sign-in for individuals (see the warning above) — it needs an **API key**. Google AI Studio gives one free.

1. Go to **aistudio.google.com → Get API key → Create API key** and copy your key. Keep it secret — never share it, never put it in a public file.
2. Install **Gemini CLI** following Google's instructions, and give it your API key when it asks (choose the API-key sign-in, *not* "Login with Google").
3. **Open your team folder.** Gemini CLI reads `GEMINI.md` by itself.
4. Send the same first message as Route A, step 4.

**The free key's limit, honestly:** the free API tier is **250 requests per day, on the Flash models**. That is genuinely enough to learn the team and do light daily work — it is not enough for an always-on, all-day team. A paid API key removes the cap and bills per use; check AI Studio weekly if you go that way.

**You are done when (either route):** the Coordinator answers by name and can read back a fact from your `MEMORY.md`.

**Cost truth:** Route A costs $0. Route B costs $0 until the daily free limit; paid keys bill per use, separately from any Google plan. A Gemini *chat* subscription (AI Pro/Ultra) does not plug into third-party agent frameworks like an API key — the two routes above are the supported ways in.
