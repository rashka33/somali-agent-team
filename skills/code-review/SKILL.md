# Skill: Code Review Checklist

**What it does:** gives the Reviewer (and any agent) one fixed checklist to run over code before it is called done. Same list every time — quality must not depend on who is awake.

**When an agent uses it:** before any code is handed to the owner, merged, or deployed; and when reviewing someone else's code or a tutorial's code before copying it.

## The checklist

**Does it work?**
- [ ] It runs end-to-end on the main path without errors (actually run it — "looks right" is not a test).
- [ ] The edge cases named in the task were tried: empty input, zero, the biggest expected input, a missing file.
- [ ] Errors say what went wrong in plain words; nothing fails silently.

**Is it the smallest thing that works?**
- [ ] No speculative features, no "might need later" code.
- [ ] Every changed line traces to the task. Adjacent code was not "improved" unasked.
- [ ] Duplication is removed only when it is real duplication, not a coincidence.

**Is it safe?**
- [ ] No secrets in the code (keys, passwords, tokens) — they live in environment variables or a vault.
- [ ] User input is validated before it reaches a database, a shell command, or a payment.
- [ ] Anything destructive (delete, overwrite, send, spend) asks first or is behind a flag.

**Can the next person read it?**
- [ ] Names say what things are; comments explain *why*, not *what*.
- [ ] The README or the file header says how to run it and how to test it.
- [ ] Tests exist for the part that would hurt if it broke (money, numbers, data loss) — and they pass.

**Was it verified, not assumed?**
- [ ] The test output is quoted in the review, not summarized as "tests pass."
- [ ] If something could not be tested, the review says exactly what and why.

## How to report a review

Verdict first: **SHIP** / **FIX FIRST** / **RETHINK**. Then the failed checklist items, each with the file and the fix. Praise is optional; specifics are not. A review that finds nothing must say what it actually ran.
