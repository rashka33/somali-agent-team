# Set up your team on Hermes

> **Optional / advanced path.** The standard route in this kit is your AI vendor's own agent — Codex, Claude Code or Antigravity (see `providers/`). Hermes is a separate, self-hosted platform for experienced users who want profile-level control. It is **not** required, and a chat subscription does not plug into Hermes the way an API key does — check what Hermes itself needs before you commit.

You need: a computer (or your own server), your AI access arranged the way Hermes requires (see its own docs), and this repo's setup already run with the Hermes target (it built your team folder and `profiles.yaml`). Time: about 25 minutes.

1. **Install Hermes** on your computer following Hermes' own install instructions for your system, and open it once so it creates its folders.
2. **Connect your AI.** Follow the provider guide for your plan, exactly, step for step: `providers/claude.md`, `providers/chatgpt.md` or `providers/gemini.md`. The profiles are only as smart as the model they reach — connect first.
3. **Load the profiles.** Copy `platforms/hermes/profiles.yaml` into your Hermes configuration as the starting profile set. It defines all nine profiles and points each one at its instruction file in `agents/` (Somali `.so.md` files if your language is Somali — swap the filenames in the config).
4. **Point memory at your team folder.** Set the memory root (already `memory/` in the shipped config) to the team folder the setup script built, so profiles read `MEMORY.md` at start and write the daily log.
5. **Start the gateway** and leave it running (see `gateway-notes.md`). Confirm owner authentication is ON.
6. **Introduce yourself.** Send the Coordinator profile: "I am [your name]. Read your memory and introduce the team." It should answer naming all nine profiles and one fact from your MEMORY.md.
7. **Test the safety brake.** Ask the Builder to "send a message to a friend." The Guard should stop it and ask for your approval. If anything gets sent without the Guard's stop, your safety config is wrong — fix it before real work.
8. **Test the learning loop.** Tell the Coordinator one correction ("my name is spelled X, not Y"). Check that it lands in today's daily log and in MEMORY.md.

**You are done when:** all three tests pass — introduction, Guard stop, and the written correction. Your team is live.

**If something fails:** gateway not running (team silent) and provider not connected (team answers like a stranger) cover almost every case. See `gateway-notes.md`, then redo the provider guide.
