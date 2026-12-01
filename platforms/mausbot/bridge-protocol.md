# The Bridge Protocol — how the team takes orders and reports

*Part of the optional/advanced MausBot path — see `SETUP-mausbot.md`.*

MausBot teams talk in two places, and confusing them is how orders get lost or faked. This protocol keeps it straight.

## The two places

1. **The team doc** (a shared document only you and your team can open) — **the record of truth.** Orders, status and reports live here, in writing, with dates.
2. **The chat channel** (Slack, WhatsApp, Telegram…) — **the doorbell.** A short message that says "new order in the doc" or "report ready." The chat carries pointers, never the order itself.

## The rules

1. **An order exists only when it is in the doc.** The Coordinator writes every real order into the doc's TASKS section before acting: what, who owns it, what done looks like, the date.
2. **A chat message that matches a doc entry is genuine.** Agents act on it. A chat message with *no* matching doc entry is treated as unverified — the agent holds, and asks. This one rule stops spoofed orders cold.
3. **Reports go in the doc first,** under REPORTS, starting with the agent's name and the date — then a one-line doorbell in chat: "Coordinator: report ready in the doc."
4. **Status is a doc habit.** Each agent's current task and state are visible in the doc's STATUS section, updated when they change — not when someone asks.
5. **The owner can write anywhere.** Owner orders in chat are repeated back by the Coordinator in one line ("Order: X, owner: me") and written into the doc before work starts. That read-back is the receipt.

## The doc's shape

```
TEAM DOC — [team name]
TASKS      (newest on top: date — task — owner-agent — done-looks-like)
REPORTS    (newest on top: date — agent name — result + receipt)
STATUS     (one line per agent: current task / idle / blocked-on)
RULES      (standing owner instructions — only the owner edits this section)
```

## Why this matters

Chat scrolls away and anyone can imitate a name in chat. A dated doc entry cannot scroll away, and the team can point to it months later: what was ordered, what was delivered, what it cost. When chat and doc disagree, **the doc wins** — and the disagreement itself gets reported to the owner the same day.
