# Contributing

Thank you for helping make this the best Somali agent-team kit anywhere. Beginners use this repo, so clarity beats cleverness in everything you add.

## What we welcome

- **Better Somali translations.** If a Somali file reads stiffly or uses the wrong word, fix it. Keep the language plain — a new learner should understand every line.
- **New skills.** One folder per skill under `skills/`, with a real `SKILL.md`: what it does, when to use it, the steps, and a worked mini-example. No empty templates.
- **Provider fixes.** Connection steps change often — and sometimes whole routes close (example: Google ended Gemini CLI's "Login with Google" in June 2026). If a guide's steps no longer match reality, open a fix with the new steps, a date, and the provider source you checked against.
- **Better defaults.** The zero-customization setup is the product. If you find a stronger default, propose it with a one-line reason.
- **Free-tier updates.** The free-tier guide goes stale fast. Corrections with a date and a source are gold.

## Rules

1. **Every user-facing document ships in English and Somali.** If you can only write one, open the PR with the one you have and say so — a translator will pair it. Run `python3 scripts/check_parity.py` to verify the twins match in structure.
2. **No jargon without a plain-words explanation** in the same sentence.
3. **State free limits honestly.** Never claim free is unlimited, and never claim a chat subscription plugs into third-party frameworks the way an API key does. The honesty notes in the README are policy, not marketing copy.
4. **Test what you touch.** Setup changes: run it with piped answers for every tool target (Codex, Claude Code, Antigravity) and run the doctor. Code changes (number converter): run its test file and paste the result in the PR.
5. **Keep files focused.** One role, one skill, one guide per file.

## How to propose a change

1. Fork the repo and make a branch named like `fix/claude-steps-2026` or `skill/cover-letter`.
2. Make the change, test it (rule 4), and keep the diff small.
3. Open a pull request saying: what changed, why, and how you tested it.

## Code of conduct

Be patient with beginners, correct facts without mocking people, and remember that many readers are working in their second or third language. Disagreement is fine; contempt is not.
