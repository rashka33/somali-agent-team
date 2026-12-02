# START HERE — Send one link. Your AI builds your team.

You do **not** build this team yourself, and you do not follow a long
tutorial. You send your AI one link and one line — the same way you would
ask a person: *"set this up for me."* Your AI does the rest.

## What you need

An AI agent tool on your computer — **Codex**, **Claude Code**,
**Antigravity**, **MausBot**, or **Hermes** — on the plan you already have
(paid, or the free paths at the bottom).

## The whole setup

**Step 1.** Open your agent tool and start a new chat.

**Step 2.** Paste this line and send it:

```
Set up my AI team from this kit: https://github.com/rashka33/somali-agent-team — read the kit first, then ask me its setup questions one at a time in my language, build the team for me, run the local setup check, then verify the first mission in the configured tool. Report both results separately.
```

**Step 3.** Answer its questions — a few short ones, one at a time
(which tool, Somali or English, small team or full team, a name, what
you'll use it for). There are no wrong answers.

**Setup passed** means the files and configuration passed the local doctor check.
**First mission passed** means the configured tool actually built and reviewed
the [Somali shop demo](docs/FIRST-MISSION.md) ([Soomaali](docs/FIRST-MISSION.so.md)).
If the tool needs your sign-in or cannot write files, the mission is not yet
verified. Once it passes, give the team your first job or pick a starter mission.

That's everything. The kit itself teaches your AI how to do the setup —
the instructions live inside the kit, not in your paste.

---

## If you only have a chat app (ChatGPT / Claude / Gemini in the browser)

A chat app can't fetch the kit by itself, so it needs one extra step:

1. Download the kit ZIP (green **Code** button on the repo page →
   **Download ZIP**).
2. Start a new chat, attach the ZIP (paperclip button), and paste the
   same line from Step 2 above.
3. A chat app with file tools may be able to prepare a downloadable folder.
   That does not verify a desktop AI tool. If you're staying in the chat app,
   use the [no-install quickstart](docs/QUICKSTART_NO_CODE.md) instead.

## If your AI needs more detail

Most agents only need the one line. If yours asks what to do, paste this
longer version instead:

```
You are my setup agent. Get the kit "somali-agent-team" from
https://github.com/rashka33/somali-agent-team (clone it, or use the
files I attached). Build my team FOR me — do not give me instructions
to follow; do the work yourself:

1. Read the kit's AI-SETUP.md and README first. Follow them, not your
   guesses.
2. Ask me the kit's setup questions ONE AT A TIME, in my language
   (Somali or English — match how I write). Never invent an answer.
3. Build my team with my answers.
4. Run the kit's doctor check and report the local setup status.
5. In the configured tool, run the mission from docs/FIRST-MISSION.md
   (or the Somali version). Verify the actual file and the review.
   Report the mission status separately. If you cannot run it, tell
   me why; don't count the doctor's result as a mission pass.
6. Ask me: "What is the first job you want your team to do?" and show
   me the starter missions.

Keep every message short and simple. If a step fails twice, tell me
honestly instead of pretending it worked.
```

## If you want to build it yourself instead

Run `python3 setup/setup.py` from the starter kit folder and answer the questions in
the terminal. The README explains every option.

## Free paths

- **Codex** on a free ChatGPT account (desktop app, limited use)
- **Antigravity** with a free Google account + a free Gemini API key
  (AI Studio) — if the model stalls, switch with `/model` to a Flash-Lite
  model

## Stuck?

Open an issue on this repo and describe where it stopped. Real answers,
from a real person.
