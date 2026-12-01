# Mission: Fix a programming error

**Goal:** take one real error that is blocking you and leave with it fixed *and* understood — so the same error never costs you an hour again.

**Agents:** Builder (fixes) · Reviewer (verifies the fix) · Mentor (teaches the lesson inside it)

## Steps

1. **Bring the whole error.** Paste the exact error message, the code that produced it, and what you expected to happen. Half an error gets half a fix.
2. **Mentor** translates the error into plain words first (Somali or English): what the computer is actually complaining about, and where.
3. **Builder** forms one guess about the cause, changes the smallest thing that tests the guess, and runs it. No guess, no change — random editing is banned.
4. Repeat step 3 until it works. If the same fix fails twice, the approach changes — never a third identical try.
5. **Reviewer** re-runs the original failing case and one nearby case, to prove the fix is real and broke nothing else.
6. **Coordinator** writes the lesson into `learning/lessons-learned.md`: the error, the cause, the fix, the one-line rule that prevents it.

## Done when

The original case passes, the nearby case passes, and you can say the cause in one sentence. A fix you cannot explain is a loan, not a fix.
