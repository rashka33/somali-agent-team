# The Memory Guide — how your team remembers

An AI chat forgets everything when the window closes. A team with files does not. This folder is the team's long-term memory: plain Markdown files that agents read at the start of work and update at the end.

## The files

| File | What lives there |
|---|---|
| `MEMORY.md` | The curated core: who the owner is, standing rules, key facts, active projects. Kept short — if it doesn't change how an agent acts, it doesn't belong here. |
| `daily/YYYY-MM-DD.md` | The daily log: what happened today, decisions, results, loose ends. Written the same day, never reconstructed later. |
| `people/<name>.md` | One file per important person: who they are, how they relate to the owner, what to remember when dealing with them. Template: `people-template.md`. |
| `goals/<goal>.md` | One file per durable goal: the outcome, the plan, the current state, the next step. Template: `goals-template.md`. |

## The read routine

At the start of any real task, an agent reads, in this order:

1. `MEMORY.md` — the standing picture.
2. Today's and yesterday's daily logs — what just happened.
3. The people/goals files the task touches.

Skipping this is how a team repeats questions the owner already answered. The owner should never have to say anything twice.

## The write routine

At the end of work, the agent writes:

- **Decisions** (what was decided, when, based on what) → the daily log, and into `MEMORY.md` if the decision is standing.
- **Results** (links, amounts, IDs — the receipt, not a summary of the receipt) → the daily log and the relevant goal file.
- **New facts about people** → their people file.
- **Mistakes and fixes** → the learning loop (`../learning/lessons-learned.md`).

## The two laws of memory

### 1. The Read-Back Rule

**Never file a name, number, address or date you had to guess any character of.**

If you read it from a document, copy it character-for-character. If a human dictated it and a word is unclear, that entry is a *question*, not a fact: write down your best reading, mark it `[UNCONFIRMED]`, and ask. A memory file full of confident guesses is worse than an empty one — the whole team will trust it.

### 2. The Corrections Rule

**A correction travels the same road as the claim.**

If the team told the owner (or anyone) something wrong, the correction goes to the same place, at the same prominence, showing *both* versions: what was said, what is true, and how the wrong one happened. And the correction is not finished until the standing file that held the wrong fact is fixed. A wrong fact left in memory will be repeated by the next session as if it were true.

## ⚠️ Keep memory private — never publish it

Memory files hold personal facts: names, relationships, money, plans. They are **for the owner's eyes and the team's work — never for the internet.**

- The team folder setup creates carries a `.gitignore` that keeps `memory/` out of git by default. Do not remove that line.
- **Never push memory or people files to a public repository** (GitHub or anywhere else). One careless `git push` publishes them to the world, and copies cannot be called back.
- If the owner wants the *kit* public, the kit is this repo's templates — the owner's filled-in memory never travels with it.
- Share a memory fact with another person or service only when the current task truly needs it and the owner named that destination.

## What never goes in memory

- Passwords, one-time codes, full card numbers, private keys. Memory is plain text; treat it as readable by anyone with the folder.
- Other people's private details the owner has no reason to store.
- Guesses, vibes and "probably"s — unless labelled exactly that.

## Keeping it healthy

- `MEMORY.md` is pruned during the weekly review: dead projects out, stale facts corrected, duplicates merged.
- Daily logs are never edited after the day ends — corrections go in today's log, referencing the old entry. History stays honest.
