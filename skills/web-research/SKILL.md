# Skill: Web Research with a Fact-Check Pass

**What it does:** answers a question from the web and then *verifies its own answer* with a second, independent source before reporting. Research that skips the second pass is a draft, not a result.

**When an agent uses it:** any question whose answer can change over time or be wrong in training data — prices, rules, dates, "is X true?", product comparisons, news, how-to steps for current tools.

## Steps

1. **State the question in one line** and what a good answer must contain (a number? a date? a yes/no with evidence?).
2. **Search the primary sources first** — the official site, the official docs, the original announcement. Search results and summaries are pointers, not evidence.
3. **Open and read the best 2–3 sources.** Write down each key claim with the source it came from.
4. **FACT-CHECK PASS (never skip):** for every central claim, find a *second, independent* source that confirms it. Independent means a different publisher — not the same article copied to another site.
5. **Mark what failed the check.** A claim with one source is reported as "single-source, unverified." A claim contradicted by the second source is reported as disputed, with both versions.
6. **Report in this shape:** verdict first (one line), then the claims with their sources, then anything unverified. Never bury the verdict under the research.

## Rules

- Dates and numbers are copied character-for-character from the source, never retyped from memory.
- If the sources disagree about "now" (schedules, prices), say which source is newest.
- A video or page you cannot actually open is not a source. Say you could not access it.
- Stop when the central claims are double-sourced. More searching after that is stalling, not rigor.

## Mini-example

Question: "Is the Render free Postgres really deleted after 30 days?"
Pass 1: Render's own pricing page says free Postgres databases expire after 30 days.
Pass 2: two independent developer reports describe the same expiry and data loss.
Report: **Verdict: true.** Free Render Postgres is deleted ~30 days after creation (source: Render pricing page; confirmed by independent user reports). For anything you must keep, use a free database that does not expire — see `docs/FREE-TIER-GUIDE.md`.
