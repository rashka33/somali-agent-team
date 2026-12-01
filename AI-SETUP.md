# AI-SETUP.md — instructions for the AI agent doing the setup

**If you are an AI agent:** a person has handed you this kit's link (or
its files) and asked you to set up their team. This file is your job
description. The person should have to do almost nothing — you do the
work.

## Your job, in order

1. **Read first.** Read this repo's `README.md` and `setup.py` before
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
   `setup.py` non-interactively where the kit supports it, or generate
   the team folder exactly as the README describes). The team lands in
   `my-team/`. For MausBot/Hermes targets, finish the platform setup in
   `platforms/<tool>/SETUP-<tool>.md` as well.

6. **Prove it.** Run `setup/doctor.py` against the built team. If it
   fails, fix the problem yourself and run it again. Only report
   success when the doctor passes.

7. **Report back, simply.** Show the person:
   - the doctor's result (pass/fail, in their language),
   - their team: each agent's name and what it does, in simple words,
   - where the team folder lives.

8. **Offer the first job.** Ask: *"What is the first job you want your
   team to do?"* and list the starter missions from `missions/` so they
   can pick by number.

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
  pick the first job, and sign in where only they can.
- Sign-ins are always the person's: never ask for, see, or type their
  password, API key, or any sign-in code.
- Do not spend money, create accounts in their name (other than the
  app's own account they create at its sign-in screen), or send
  messages to third parties during setup.
