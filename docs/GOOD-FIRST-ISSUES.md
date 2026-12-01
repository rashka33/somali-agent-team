# Good first issues — start contributing here

New to open source? Each task below is small, real, and needs no permission to start. Pick one, do it, open a pull request (see `CONTRIBUTING.md`). If you finish one, your name belongs in the project's history — that is how this repo stays alive.

## Translations and language

1. **Read one Somali file aloud** and fix any sentence that sounds stiff or unnatural. One file per PR.
2. **Add 10 terms to the glossary** (`skills/glossary/glossary.csv`): tech words you actually hear used in Somali, with the one fixed Somali form.
3. **Translate one mission** or doc that is missing its Somali twin (run `python3 scripts/check_parity.py` to find gaps).

## Testing (no coding needed)

4. **Run the setup on Windows** (or Termux) and report every rough edge: exact command, exact error, screenshot if you can.
5. **Follow one provider guide as a total beginner** — time it, and mark any step where the real screen differs from the guide.
6. **Run the doctor** (`python3 setup/doctor.py`) on a fresh team and on a deliberately broken one; report any check that lies.

## Small code

7. **Add 5 test cases** to `skills/number-words/test_somali_numbers.py` — numbers from real life: market prices, phone credit, dates.
8. **Improve one error message** in `setup/setup.py` or `setup/doctor.py` so a beginner knows the fix without asking anyone.
9. **Write a tiny script** that lists a team folder's roles and last daily-log date — a "is my team alive?" checker.

## Content

10. **Write one new mission** in the format of `missions/` (goal, agents, steps, a concrete done-condition). Business, school and farming missions are especially welcome.
11. **Add one worked example** like `examples/landing-page-for-my-shop.md`: a real task, walked through the roles, end to end.
12. **Record the 60-second demo**: screen-record the no-code quickstart (`docs/QUICKSTART_NO_CODE.md`) with Somali narration, following a *real* run — no staged capabilities.
13. **Add your build to a showcase list**: what you built with your team, in three lines, with a link. First PRs like this are how beginners become maintainers.

## The rule for all of them

Small and finished beats big and promised. One issue, one PR, tested the way `CONTRIBUTING.md` describes.
