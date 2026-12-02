# Somali Agent Team

**Hal qof. Koox dhan.**
*One person. An entire AI team.*

**Clone it, answer five questions, and the AI you already use stops being a chat and becomes a team that plans, builds, checks its own work, remembers, and learns.**

One AI chat answers you. A *team* works for you: a coordinator who plans, a builder who makes, a reviewer who checks — and, when you unlock them, a researcher who verifies, a banker who watches the money, a teacher who makes *you* better, and more. All sharing one memory. All learning from their mistakes.

This repo gives you that team, in Somali or English, running inside your AI vendor's **own** agent — Codex, Claude Code or Antigravity — or, with no computer at all, inside the free chat app on your phone.

> 🎬 **Demo:** a 60-second recording of a real setup and a real task belongs here. Recording it is a perfect first contribution — see `docs/GOOD-FIRST-ISSUES.md`, item 12.

```
        YOU
         |
   +-----v------+        plans, splits the work, reports back
   | COORDINATOR|
   +--+--+--+---+
      |  |  |
  +---v+ +v---v+ +--------+
  |BUILDER| |REVIEWER| | MENTOR |   ... + RESEARCHER, SCRIBE,
  +---+--+ +----+----+ +---+----+       SCOUT, BANKER, GUARD
      |       |         |
   +--v-------v---------v--+
   |   SHARED MEMORY        |  MEMORY.md - daily logs - people - goals
   |   LEARNING LOOP        |  every mistake becomes a written lesson
   +------------------------+
```

## Start free, or start paid — honestly

| Mode | What it costs | What you get | The limit, stated plainly |
|---|---|---|---|
| **Community (phone)** | $0 | The team's behavior in the free chat app on your phone, via prompt packs (`community-mode/`) | Manual: you carry one memory file between chats; nothing runs while the app is closed |
| **Developer (free routes)** | $0 | The real team as files, run by Codex on a free ChatGPT account, Antigravity (free Google account), or Gemini CLI with a free API key | Light limits: free Codex is limited and desktop-only with no Codex Cloud; the free Gemini key is 250 requests/day on Flash models |
| **Full (paid plan)** | Your existing plan (e.g. ChatGPT Plus, Claude Pro/Max) | The same team with full limits, the strongest models, every surface (CLI, IDE, web, cloud) | Your plan's usage limits still apply — paid means roomy, not infinite |

Full details with sources: `docs/FREE-PATH.md`. The stack around the team (hosting, databases) can also be $0 — see `docs/FREE-TIER-GUIDE.md`.

## What you get

- **A team that starts at the right size** — setup defaults to the **Lite roster** (Coordinator, Builder, Reviewer): plan, make, check. One answer unlocks the **full 9 roles**: + Researcher, Scribe, Scout, Banker, Guard, and the **Mentor (Macallin)**, a teacher who helps you learn to code in Somali or English.
- **Built for the tools that actually run on your account** — setup generates `AGENTS.md` (Codex), `CLAUDE.md` + `.claude/agents/` (Claude Code), or `GEMINI.md` (Antigravity/Gemini) from one source. A chat subscription does not plug into third-party frameworks like an API key, so this kit doesn't pretend it does. MausBot and Hermes remain as **optional, advanced** packs in `platforms/`.
- **A memory system with privacy by default** — your team remembers people, goals, decisions and yesterday's work, under strict rules (never file a guessed name, number or date). The setup also git-ignores the memory folder and warns you, in both languages, never to publish it.
- **A learning loop** — every mistake becomes a written lesson; a weekly review turns lessons into rules. Your team in month three is smarter than your team in week one.
- **Missions, not just machinery** — ready-made paths with a concrete finish line: build your first website, learn Python in 7 days, fix an error, translate your site, build a GitHub portfolio. Plus a **first-7-days guide** (`docs/FIRST-7-DAYS.md`).
- **Somali-first skills** — a working, tested Somali number-words converter; a tech glossary with one fixed Somali word per concept; a **mock** mobile-money skill (EVC Plus / Zaad / Sahal flows, practiced safely — clearly labeled mock, no fake "public API"); a low-bandwidth audit so your pages load on expensive mobile data; research with a fact-check pass; translation; budgeting basics.
- **A doctor** — `setup/doctor.py` checks your install (config, agent files, memory, privacy) and prints the exact fix for anything wrong, in English and Somali.
- **Bilingual throughout** — every major document exists in English and Somali, and `scripts/check_parity.py` keeps the twins from drifting apart.

## Quickstart

**On a computer** (one Python file — the same on Windows, Mac, Linux, Termux):

```bash
git clone https://github.com/rashka33/somali-agent-team.git
cd somali-agent-team
python3 setup/setup.py
```

Five questions: your tool, your language, Lite or Full, your name, your purpose. The installer generates your team folder with memory and the learning loop enabled in its configuration.

1. **Setup passed:** run `python3 setup/doctor.py` from the starter kit folder. It checks the local files and configuration, not sign-in or AI execution.
2. **First mission passed:** open your team folder in your AI tool and follow the [first mission](docs/FIRST-MISSION.md). Verify the saved Somali shop page and the Reviewer’s checks before calling the mission a pass.

**On a phone only:** open `docs/QUICKSTART_NO_CODE.md` — a 60-second test of the team idea, then the full phone packs in `community-mode/`.

## The honest notes (kept from v1, corrected where v1 was wrong)

- **This repo is free. The AI is freemium.** You can start at $0 on the verified free routes in `docs/FREE-PATH.md`, within their real limits. A paid plan buys room, not entry.
- **Subscriptions are not API keys.** Your ChatGPT/Claude/Gemini plan signs in to that vendor's own agent. It does not plug into third-party agent frameworks, and this kit will never tell you otherwise.
- **Guard is guidance, not a lock.** Real stopping power is your tool's approval prompts — keep them on, and never let an agent auto-run commands unseen. The Guard agent file says this plainly, in its own text.

## Excellent by default

Zero customization still gives you the strongest configuration we know how to ship: the Lite team (or Full, one answer away), memory ON, learning loop ON, the Reviewer checking everything before it reaches you, research ending in a fact-check pass, and the Guard's rules — sends, posts, spends and deletes wait for your word. Change things later, when you know what you want. You never have to.

## Repo map

| Folder | What is inside |
|---|---|
| `setup/` | `setup.py` (the installer), `doctor.py` (health check), `setup.sh` (thin wrapper) |
| `providers/` | Connection guides: ChatGPT/Codex, Claude Code, Gemini/Antigravity (EN + SO) |
| `agents/` | The 9 role definitions (EN + SO) |
| `community-mode/` | Phone mode: prompt packs for ChatGPT, Claude Projects, Gemini Gems + the memory-file workflow (EN + SO) |
| `missions/` | Five ready-made missions with finish lines (EN + SO) |
| `memory/` | Memory templates + the memory guide (with the privacy rules) |
| `learning/` | Lessons log, weekly review ritual, starter AGENTS.md |
| `skills/` | Number-words converter, glossary, mobile-money (mock), low-bandwidth audit, research, translation, content, code review, budgeting |
| `platforms/` | MausBot and Hermes packs — **optional / advanced** (EN + SO) |
| `examples/` | One full task walked through the team, end to end |
| `docs/` | Free path, free-tier guide, quickstart, first 7 days, good first issues, FAQ (EN + SO) |
| `scripts/` | `check_parity.py` — bilingual structure checker |

## License

MIT — see `LICENSE`. Use it, translate it, build a business on it.

## Contributing

See `CONTRIBUTING.md` (Somali: `CONTRIBUTING.so.md`). Translations, new skills, better defaults and recorded demos are all welcome — `docs/GOOD-FIRST-ISSUES.md` lists where to start.
