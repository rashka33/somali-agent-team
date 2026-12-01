# Install MausBot for them — agent instructions

**If you are an AI agent:** the person picked MausBot in setup Question 1
but does not have it yet. Do not send them off to install it themselves —
install it for them, the way you would run any other setup step. The
person's whole job is two things: sign in, and allow the system dialogs
on their own computer. Everything else is yours.

## Before you start

- MausBot is a free, open-source desktop app (mausbot.com) for Mac,
  Windows and Linux. The phone apps are companions only — the install
  happens on the computer.
- MausBot runs agents through the person's own AI account (for example
  their Claude or ChatGPT plan) or an API key. If they have neither,
  stop and tell them plainly — installing the app alone gives them an
  empty shell.
- Ask once, before downloading anything: *"You don't have MausBot yet.
  Want me to install it now?"* On yes, proceed without further questions
  until a sign-in or a system dialog needs them.

## Step 1 — Download and install

1. Detect the person's operating system.
2. Download the desktop installer for that system from
   **mausbot.com/download** ("Choose your computer's installer").
   Installer filenames may still carry the project's original name,
   **OpenMausBot** — that is the same app, not a mistake.
3. Install it the standard way for that system and open it once.
4. If the download or install fails, retry once from the GitHub releases
   page linked on the download page. If it fails again, stop and report
   honestly what failed — do not improvise a different source. Never
   download MausBot from anywhere except mausbot.com or its official
   GitHub releases.

## Step 2 — Hand over for the MausBot account

MausBot asks the person to create/sign in to a MausBot account on the
first screen. That account is MausBot's own, separate from their AI plan.

- Bring the app to that screen and hand over: *"This one is yours — create
  your MausBot account, then tell me when you're in."*
- Never ask for, see, or type their password or any sign-in code.

## Step 3 — Connect their AI (the engine check)

1. MausBot's onboarding runs an **engine check** (also in App settings →
   Agent engines). It installs and signs in to one supported agent
   engine — Claude Code or Codex.
2. Run the check. When it reaches the engine's own sign-in screen, hand
   over again: the person signs in to the AI plan they already have.
3. After they are in, refresh the engine check and confirm it passes.
   A MausBot with no connected engine cannot run any team — do not
   continue until this passes.

## Step 4 — Continue with the team setup

With MausBot installed and an engine connected, go back to
`SETUP-mausbot.md` and continue from its step 4 (create the team, add
the agents, give the team its memory, set the channel, run the first
order test). Do those steps for the person too — they only answer
questions and sign in.

## If the install fails

- System permission dialogs (Mac Gatekeeper, Windows SmartScreen, an
  admin password prompt) belong to the person: name the dialog, tell
  them the one click or password it needs, and wait.
- Two failed attempts at the same step: stop, and tell the person
  honestly what failed and what you tried. Offer the standard path
  instead (Codex, Claude Code or Antigravity — Question 1, options
  1–3), which needs no extra install.
