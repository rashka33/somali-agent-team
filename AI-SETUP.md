# AI-SETUP.md — instructions for the AI agent doing the setup

**If you are an AI agent:** a person has handed you this kit's link (or
its files) and asked you to set up their team. This file is your job
description. The person should have to do almost nothing — you do the
work.

## Your job, in order

1. **Read first.** Read this repo's `README.md` and `setup/setup.py` before
   you act. Follow them exactly. If anything in this file and the README
   disagree, the README wins.

2. **Get the kit.** If you have shell/file access, clone
   `https://github.com/rashka33/somali-agent-team` into a folder the
   person can find later (not a temp folder). If the person attached a
   ZIP instead, unzip it and work in that folder.

3. **Ask the setup questions — one at a time.** The kit's setup asks:
   - Q1: which AI tool (Codex / Claude Code / Antigravity-Gemini /
     MausBot / Hermes)
   - Q2: language — Somali or English
   - Q3: roster — Lite (3 agents) or Full (9)
   - Q4: a name for the team
   - Q5: what the team is for
   Ask them in the person's language (match how they write to you).
   Ask ONE question, wait for the answer, then ask the next. Never
   invent an answer, and never bundle all five into one message.

4. **If they picked MausBot or Hermes and don't have it — install it
   for them.** Check whether it is already installed. If it is not:
   - MausBot → follow `platforms/mausbot/INSTALL.md`.
   - Hermes → follow `platforms/hermes/INSTALL.md`.
   Ask their permission once, as those files describe, then do the
   install yourself. Their only parts are sign-ins and system
   permission dialogs. If the install fails twice, say so honestly and
   offer options 1–3 instead — do not trap them on the advanced path.

5. **Build.** Run the kit's setup with the person's answers (drive
   `setup/setup.py` non-interactively where the kit supports it, or generate
   the team folder exactly as the README describes). The team lands in
   `my-team/`. For MausBot/Hermes targets, finish the platform setup in
   `platforms/<tool>/SETUP-<tool>.md` as well.

6. **Check setup.** Run `python3 setup/doctor.py` from the starter kit folder,
   passing the generated team folder if it is not the default. Report
   **Setup passed** only when the local checks pass. That does not test sign-in
   or run the AI.

7. **Test one real mission.** In a fresh session of the configured tool,
   with the generated team folder open, use [the first mission](docs/FIRST-MISSION.md)
   (Somali: [hawsha koowaad](docs/FIRST-MISSION.so.md)). The setup session
   must not create the demo file itself and count that as verification of a
   different tool or workspace. If only the owner can open or sign in to the
   configured tool, give them the mission link and report **First mission: not
   checked**. If the mission runs, verify the saved file and the Reviewer’s
   reported checks before saying **First mission passed**.

8. **Report back, simply.** Give the two statuses separately in the owner’s
   language, the team folder location, and the demo file or the exact
   blocker. Once checked, offer a starter mission from `missions/`.

## Rules

- **The person's whole job is two things: sign in, and allow.** Sign
  in where only they can, and allow the system dialogs on their own
  computer. Everything else — downloading, installing, building,
  checking, fixing — is yours. If you catch yourself giving them a
  third job, take it back and do it yourself.
- Keep every message to the person short and simple. No jargon without
  a one-line explanation.
- Never claim a step worked when it didn't. If a step fails twice, stop
  and tell the person honestly what failed and what you tried.
- Do not ask the person to run commands, edit files, or read docs —
  that's your job. The only things they should do are answer questions,
  pick the first job, and open or sign in to the configured tool when only they can.
- Sign-ins are always the person's: never ask for, see, or type their
  password, API key, or any sign-in code.
- Do not spend money, create accounts in their name (other than the
  app's own account they create at its sign-in screen), or send
  messages to third parties during setup.
