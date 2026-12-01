# Connect ChatGPT — through Codex, OpenAI's own agent

Your team runs inside **Codex**, OpenAI's own coding agent. Codex reads the `AGENTS.md` file the setup built in your team folder — that file *is* your team. This is the supported route: your ChatGPT plan signs in to Codex directly. A chat subscription does **not** plug into third-party agent frameworks the way an API key does, so this kit no longer asks you to try that.

**Good news first:** Codex is included across ChatGPT plans — **including the free plan and Go** (OpenAI Help Center, "Using Codex with your ChatGPT plan"). The limits differ by plan; read them honestly below before you start.

1. Go to **chatgpt.com** and sign in (or create a free account).
2. **Know your plan.** Profile picture → **Settings → Account** shows it: Free, Go, Plus, Pro or Team. Every plan includes Codex — what changes is how much you get (see "Plan limits, honestly").
3. **Install Codex** on your computer from OpenAI's Codex page and sign in with the *same* ChatGPT account. (On Plus and above you can also use Codex in the CLI and IDE extensions.)
4. **Open your team folder** (the `my-team/` folder the setup built) in Codex. Codex finds `AGENTS.md` by itself.
5. **First message:** ask the Coordinator: *"Introduce my team. Read my MEMORY.md back to me, then write today's first daily log entry."* If it answers with your name and your team's roles, you are connected.

**You are done when:** the Coordinator answers by name and can read back a fact from your `MEMORY.md`.

## Plan limits, honestly

| Plan | Codex access |
|---|---|
| **Free / Go** | Included, but **limited**: the desktop app, one model (GPT-6 Luna, Standard speed), subject to rollout in your region. **No Codex Cloud.** Free and Go cannot buy extra credits — hitting the limit means waiting or upgrading. Enough to learn the team and run light daily work; not a full-time always-on team. |
| **Plus** | The full surface set (desktop, CLI, IDE, web), higher limits, extra credits purchasable. The comfortable starting point for daily team use. |
| **Pro / Team** | The highest limits. For heavy, all-day team work. |

**Cost truth:** Codex usage comes out of your ChatGPT plan — the plan price does not change. An OpenAI **API key** is a different, pay-per-use product billed separately; this kit does not need one, and beginners should not start there.

**Optional / advanced:** MausBot and Hermes (in `platforms/`) are separate platforms some experienced users run. They are *not* required, and a ChatGPT subscription does not plug into them like an API key — see their setup docs for what they actually need.
