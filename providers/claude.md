# Connect Claude — through Claude Code, Anthropic's own agent

Your team runs inside **Claude Code**, Anthropic's own agent. Claude Code reads the `CLAUDE.md` file in your team folder, plus one subagent file per role in `.claude/agents/` — the setup built both. This is the supported route: your Claude plan signs in to Claude Code directly. A chat subscription does **not** plug into third-party agent frameworks the way an API key does, so this kit no longer asks you to try that.

You need a **paid Claude plan (Pro or Max)** — Claude Code is part of those plans. The free Claude chat app cannot run team files; if you have no paid plan, start with the free routes in `docs/FREE-PATH.md` (Codex on a free ChatGPT account, or Antigravity) and come back when you do.

1. Go to **claude.ai** and sign in with the account that has your paid plan.
2. Open **Settings** (your profile picture, bottom left) → **Billing**, and check your plan says **Pro** or **Max**, active.
3. **Install Claude Code** on your computer following Anthropic's install instructions for your system, and sign in with the *same* Claude account.
4. **Open your team folder** (the `my-team/` folder the setup built) in Claude Code. It finds `CLAUDE.md` and the subagents in `.claude/agents/` by itself.
5. **First message:** ask the Coordinator: *"Introduce my team. Read my MEMORY.md back to me, then write today's first daily log entry."* If it answers with your name and your team's roles, you are connected. You can also call a single role directly (for example the Reviewer) — each role is its own subagent.

**You are done when:** the Coordinator answers by name and can read back a fact from your `MEMORY.md`.

**Cost truth:** Claude Code usage comes out of your Claude plan — the plan price does not change, and plan usage limits apply (Max gives more room than Pro). An Anthropic **API key** is a different, pay-per-use product billed separately; this kit does not need one, and beginners should not start there.

**Optional / advanced:** MausBot and Hermes (in `platforms/`) are separate platforms some experienced users run. They are *not* required, and a Claude subscription does not plug into them like an API key — see their setup docs for what they actually need.
