# Worked example: "Build a landing page for my shop"

One real task, walked through the whole team, so you can see who does what. The owner runs a small clothing shop and sells through WhatsApp. Total owner time: about 10 minutes of decisions. Everything else is the team.

## 1. The owner → Coordinator

> **Owner:** I need a simple page for my shop. People should see what I sell and tap to order on WhatsApp.

**Coordinator** restates the task and splits it:

- Done = one mobile-friendly page: shop name, 6 products with prices, a WhatsApp order button, live at a link the owner can share.
- Researcher: check two free hosting options that do not expire.
- Builder: build the page.
- Scribe: write the product lines (Somali first — the customers are Somali).
- Banker: confirm the budget is zero and stays zero.
- Reviewer: check the page on a phone-sized screen before it ships.
- Guard: nothing to send or spend here — noted, no action needed.

## 2. Researcher → Coordinator (with fact-check pass)

> **Verdict:** Host on **Cloudflare Pages** (free, no card needed, does not expire). Backup: Netlify (also free, no card).
> Checked against the provider's own pricing page and one independent source, today. ⚠️ Not Render: its free database expires after 30 days, and its free sites sleep — fine for experiments, wrong for a shop page.

## 3. Scribe → draft (Somali first)

> Headline: "Dhar tayo leh, qiimo macquul ah — dalbo WhatsApp."
> ("Quality clothes, fair prices — order on WhatsApp.")
> Product line example: "Xijaab — $8" — price copied from the owner's list, not invented.

The English version follows for the shop's second audience. Both go to the Reviewer.

## 4. Builder → page + evidence

> Built: `index.html` (one file, no build step), deployed to Cloudflare Pages.
> Link: `https://ayaan-shop.pages.dev`
> Verified: opened the live link on a phone-sized viewport; WhatsApp button opens a chat to the owner's number with "Salaam, waxaan rabaa inaan dalbado" pre-filled; all 6 prices match the owner's list character-for-character.

## 5. Banker → one line

> Cost this month: $0. Hosting free, domain none (using the free pages.dev address). Nothing recurs.

## 6. Reviewer → verdict

> **SHIP.** Checked: live link loads, prices match the owner's list (6/6), WhatsApp number is the owner's (read back digit by digit), Somali headline reviewed — one word corrected ("macquul" spelling), page reads fine at phone width. One note: product photos are the owner's phone photos — acceptable for launch, better photos are a future task, not a blocker.

## 7. Coordinator → owner (the only message the owner had to read)

> ✅ Your shop page is live: https://ayaan-shop.pages.dev
> 6 products, prices exactly as your list, WhatsApp order button works, cost $0.
> One decision for you, when you have time: a real domain name (about $10/year) or keep the free address?

## 8. The learning loop closes

The daily log records the link, the $0 cost and the decision pending. The Reviewer's spelling catch goes into the lessons log; the Scribe's memory now holds "check 'macquul' spelling in headlines" — so next time it is right the first time.

**That is the whole point of a team:** the owner asked once, decided once, and everything else — research, writing, building, checking, remembering — happened in the open, with receipts.
