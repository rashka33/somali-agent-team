# Set up your team on MausBot

> **Optional / advanced path.** The standard route in this kit is your AI vendor's own agent — Codex, Claude Code or Antigravity (see `providers/`). MausBot is a separate, always-on platform for experienced users who want it. It is **not** required, and a chat subscription does not plug into MausBot the way an API key does — check what MausBot itself needs before you commit.

You need: a computer, your AI access arranged the way MausBot requires (see its own docs), and this repo's setup already run with the MausBot target (it built your team folder and `team-config.yaml`). Time: about 20 minutes.

1. **Get MausBot.** Go to **mausbot.com** and download the version for your computer (Mac, Windows or Linux). Install it like any other app and open it.
2. **Sign in to MausBot** with the account you create on the first screen. This is MausBot's own account — separate from your AI plan.
3. **Connect your AI.** Follow the provider guide for your plan, exactly, step for step: `providers/claude.md`, `providers/chatgpt.md` or `providers/gemini.md`. Do this now, before the team — a team with no brain is just folders.
4. **Create your team** in MausBot and name it the name you gave the setup script.
5. **Add the nine agents.** For each role, create an agent and paste in its file from `agents/` — use the `.so.md` files if your language is Somali, the plain `.md` files for English. The order matters only for the first one: Coordinator first.
6. **Give the team its memory.** Point the team's shared files/workspace at your team folder (the one the setup script built) so every agent can read `memory/MEMORY.md` and write the daily log. If MausBot asks for a "team document," create one using the shape in `bridge-protocol.md` and paste its link into your team config's `channels.team_doc`.
7. **Set the channel.** Connect the chat channel your team will use for doorbells (see `bridge-protocol.md`) and paste its link into `channels.chat`.
8. **First order test.** In the team doc's TASKS, write: "Test — Coordinator: introduce the team and today's date." Send the doorbell in chat. You should get a REPORTS entry from the Coordinator naming all nine agents.

**You are done when:** the Coordinator's test report is in the doc and names all nine roles. Your team is live — give it a real task from `examples/` to watch the full flow once.

**If something fails:** the most common cause is step 3 — the AI connection. Redo the provider guide slowly; a team that cannot reach its AI cannot answer, and no other step fixes that.
