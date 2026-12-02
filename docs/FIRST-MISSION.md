# First mission: build a tiny Somali shop page

## 1. Check the setup

From the starter kit folder, run `python3 setup/doctor.py`. If you used a custom team folder, pass its path as an argument. **Setup passed** means the local checks passed. It does not test sign-in, run the AI, or prove a mission works.

## 2. Run the mission in your AI tool

Open your generated team folder (usually `my-team`) in the tool you set up. Start a new session there and paste this prompt. Phone-only users should use the [no-install quickstart](QUICKSTART_NO_CODE.md) instead; this mission tests a tool that can write files.

```text
Run this as my first team mission in this workspace.
Coordinator: plan a tiny shop page called Dukaanka Dayax.
Builder: create first-mission.html as a single standalone file.
Write the page in Somali and set the document language to so.
Include the shop name, a short welcome, and these two products:
Shaah — $2; Buskud — $3.
Reviewer: inspect the saved file against those requirements and
check that it loads no external assets. Fix anything that fails
and check again. Report what was checked and what actually ran.
Do not publish, use real customer data, or modify my memory files.
```

## 3. Verify what happened

- Confirm this run created or updated `first-mission.html` in your team folder and that it opens in a browser. Check the shop name, Somali welcome, both products, and both prices.
- Confirm the Reviewer inspected the saved file and reported what passed or what still needs fixing. If the tool played the roles in one session, report that; don't claim separate agents ran unless the tool shows it.
- Say **First mission passed** only after verifying the file and review. If sign-in, file access, or another step blocks the run, say what is blocked and leave the mission unverified. A chat response or the doctor's result alone is not a pass.
