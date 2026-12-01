# Install Hermes for them — agent instructions

**If you are an AI agent:** the person picked Hermes in setup Question 1
but does not have it yet. Install it for them. Hermes is the advanced
path — it is a self-hosted framework, not a one-click app — so work
carefully, verify each stage, and keep the person informed in one short
line per stage. The person's whole job is two things: sign in, and allow
the system dialogs on their own computer. Everything else is yours.

## Before you start

- Hermes runs on the person's own computer (or their own server) and
  needs AI access arranged the way Hermes requires — an API key or the
  provider connection its own docs describe. A chat subscription does
  not plug into Hermes the way an API key does. If the person has no
  usable AI access for Hermes, stop and tell them plainly, and offer
  the standard path (Question 1, options 1–3).
- Ask once, before installing anything: *"You don't have Hermes yet.
  Want me to install it now? It is the advanced path and takes longer
  than the others."* On yes, proceed.

## Step 1 — Get Hermes' own instructions, then follow them

1. This kit deliberately does not freeze install commands — they change
   as Hermes changes. Fetch Hermes' **official** install instructions
   for the person's operating system from the Hermes project itself,
   and follow them exactly. Do not improvise commands from memory, and
   do not use a third-party mirror or a stranger's install script.
2. If you cannot reach the official instructions, stop and say so.
   A guessed install of a self-hosted framework is worse than no
   install.
3. Install Hermes, then open/run it once so it creates its folders.

## Step 2 — Verify the base install

Before any team files go in, prove the base works:

1. Hermes starts without errors.
2. Its gateway starts and stays up (see `gateway-notes.md`).
3. Owner authentication is ON. Never leave a gateway reachable by
   anyone but its owner — if you cannot confirm authentication, stop
   and say so.

## Step 3 — Hand over for the AI connection

Connecting the AI is the person's sign-in or API key — never yours to
type.

- Bring Hermes to the provider connection step in its own instructions
  and hand over: *"This one is yours — connect your AI account or key,
  then tell me when it's done."*
- Never ask for, see, or type their key, password, or any sign-in code.
- After they finish, run one plain question through the default profile
  and confirm it answers like itself, not like a stranger.

## Step 4 — Continue with the team setup

With Hermes installed, authenticated, and answering, go to
`SETUP-hermes.md` and continue from its step 3 (load the profiles,
point memory at the team folder, start the gateway, run the three
tests). Do those steps for the person too — they only answer questions
and sign in.

## If the install fails

- System permission dialogs and admin passwords belong to the person:
  name what is needed, in one line, and wait.
- Two failed attempts at the same stage: stop, and tell the person
  honestly which stage failed and what you tried. Offer the standard
  path instead (Codex, Claude Code or Antigravity — Question 1,
  options 1–3). Hermes keeps its "advanced" label honestly; a failed
  Hermes install is information, not a dead end.
