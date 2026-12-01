# FAQ

**Is this really free?**
The repo is free (MIT license), and your team can genuinely **start at $0**: Codex is included on free ChatGPT accounts (with limits), Antigravity is free with a Google account, and a free Gemini API key gives 250 requests/day. What paid plans buy is *room* — higher limits, stronger models, more surfaces. Anyone who tells you free is unlimited is selling you something; anyone who tells you that you must pay to start is wrong too. See `FREE-PATH.md` for the three free routes with their real limits.

**I only have the free ChatGPT/Claude app. Can I still use this?**
Yes — two ways. On a computer: run the team free through Codex (free ChatGPT account) or Antigravity (free Google account) — see `FREE-PATH.md`. On a phone only: use Community Mode (`community-mode/`) — prompt packs that turn the free app into a small team, with a memory file you carry. The free Claude *chat* app cannot run team files (Claude Code needs a paid plan), but Claude Projects run the phone pack fine on a free account.

**Which AI should I pick — Claude, ChatGPT or Gemini?**
The one you already have. All three run the team through the vendor's own agent: Codex (ChatGPT), Claude Code (Claude), Antigravity/Gemini (Google). If you have none: start free with Codex on a free ChatGPT account or Antigravity — both verified in `FREE-PATH.md`. One warning: **Gemini CLI no longer accepts "Login with Google"** for individuals (Google ended it June 18, 2026) — use Antigravity, or Gemini CLI with a free API key.

**MausBot or Hermes — which platform?**
Neither is the default anymore. The standard route is the vendor's own agent (above), which is what the setup builds for. MausBot and Hermes remain in `platforms/` as **optional, advanced** paths for experienced users who specifically want an always-on, self-run platform — and a chat subscription does not plug into them the way an API key does, so read their setup docs for what they truly need.

**Do the agents really learn?**
They learn the way a good notebook teaches: every mistake becomes a written lesson, lessons that repeat become standing rules, and every session starts by reading the memory. They do not retrain the underlying AI model — no kit can do that. What improves is *your team's* instructions, memory and rules, which is where most real-world mistakes actually live.

**Is my information private?**
Your memory files live on your own computer (or your own server) as plain text. Your AI provider processes what your agents send it, under that provider's privacy terms. Keep secrets out of the files entirely — passwords and codes never belong in memory (the Memory Guide is strict about this).

**Can the team spend money or message people for me?**
Only within permissions you set. By default the Guard stops every send, post, spend and delete until you approve that specific action. You can grant standing permissions later, in writing, with limits — the Guard enforces their edges.

**My Somali is better than my English. Is the Somali version complete?**
Yes — the README, all nine role files, all three provider guides, the free-path and free-tier guides, the quickstart, the first-7-days guide, the missions, the community-mode packs and this FAQ exist in Somali. If you find a stiff or wrong phrase, a correction is a welcome contribution (see CONTRIBUTING.md).

**The team stopped answering. What do I check?**
Three things, in order: (1) Is the platform/gateway actually running? (2) Is the AI connection still signed in — redo your provider guide's steps. (3) Did a Guard rule stop something? Check the team doc / logs. These three cover almost every silence.

**Can I use this for my business / school / organization?**
Yes — MIT license. Use it, translate it, build on it. If it helps you, the kindest payback is contributing a fix or a skill back.
