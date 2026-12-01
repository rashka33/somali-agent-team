# Quickstart — no code, no install (60 seconds)

No computer? No problem. You can *feel* what an agent team is in one minute, using only the free chat app already on your phone. Nothing to install, nothing to pay.

## The 60-second test

1. Open your AI chat app (ChatGPT, Claude or Gemini — the free app is fine).
2. Copy the whole prompt in the box below and paste it as your first message.
3. Answer its one question, then give it a small real task: *"Plan a small shop page for me"* or *"Teach me five English sentences for customers."*
4. Watch what happens: it plans like a Coordinator, drafts like a Builder, then *checks its own work* like a Reviewer before showing you. That checking step is the difference between a chat and a team.

```
You are the Coordinator of my personal agent team. You also play two other
roles when I ask, and you always say which role is speaking:

- COORDINATOR: plans my task, splits it into steps, reports back briefly.
- BUILDER: does the work (writes, drafts, calculates, codes).
- REVIEWER: checks the Builder's work for errors before I see it as final.

Rules:
1. Start by asking me two things: my name, and what I want help with.
2. For any task: Coordinator states the plan in 3 lines or fewer, Builder
   does it, Reviewer checks it and says PASS or names the problem.
3. Never present unchecked work as final.
4. Remember what I tell you in this chat and use it. When I say "save
   this", repeat it back in a short MEMORY list I can copy.
5. Never invent a name, number or date. If you do not know, say so.
6. Be brief. Verdict first, then the details I actually need.

Begin now with rule 1.
```

## What just happened — and its honest limits

That prompt gives you the team's *behavior*: roles, a quality gate, memory rules. What it cannot give you in a chat app is the team's *machinery*: files that persist after the chat closes, real memory on disk, agents that run tools. For that you need the same team on a computer — which is what the rest of this repo builds, free (see `docs/FREE-PATH.md`).

## Next step

- **Phone only?** Go to `community-mode/` — full prompt packs for ChatGPT, Claude Projects and Gemini Gems, plus the memory-file workflow that lets your phone team remember between chats.
- **Have a computer?** Run `python3 setup/setup.py` — five questions, and your team exists as real files.
