# Skill: Low-Bandwidth Web Audit

**What it does:** the Reviewer's checklist for one question — *will this page load fast and cheaply on the phones and data bundles your visitors actually have?* In much of Somalia and the region, data is expensive, networks are 3G/4G on a good day, and a heavy page is a page that never opens.

**When an agent uses it:** reviewing any website, page or file the Builder produces for real people (mission: first website, a shop page, a landing page) — before it is published, not after the complaints.

## The budgets (a normal content page)

| Thing | Budget |
|---|---|
| Total page weight (first load) | **≤ 200 KB** — aim lower; 100 KB is a good page |
| Images, total | ≤ 100 KB, and every image must earn its place |
| Single image | ≤ 50 KB after compression |
| Fonts | System fonts, or **one** font file ≤ 30 KB |
| JavaScript | Only what the page truly uses; zero is a valid amount |
| Requests | The fewer the better; every request is a chance to fail on a weak network |

## The checklist

- [ ] **Weigh it.** Add up the HTML + CSS + JS + images actually loaded. Over budget = FAIL with the number named, not "a bit heavy."
- [ ] **Images compressed and sized.** Photos resized to the size they are shown at (never a 4000px photo in a 400px box), compressed (WebP/JPEG), with `alt` text so a failed image still explains itself.
- [ ] **No autoplay anything.** Video and audio start only when the visitor taps — their data, their choice.
- [ ] **Works with JavaScript off.** Text, phone number and prices readable with scripts blocked. JS may improve a page; it may not *be* the page.
- [ ] **Tap-to-call and WhatsApp links** use the correct number, digit-for-digit (check against memory, never from memory).
- [ ] **No giant frameworks for small pages.** A one-page site does not need a library bigger than the page.
- [ ] **Test like a visitor:** throttle to a slow-3G profile (browser dev tools) or open it on a cheap phone with mobile data. If it is not usable in ~5 seconds, it fails — the visitor will not wait longer than you did.
- [ ] **Repeat visits are cheap:** static files, cacheable, no re-download of the same images on every visit.

## Verdict format

The Reviewer reports: total weight (KB), the heaviest single item, and PASS / FAIL against the table — plus the one change that saves the most KB. Numbers, not adjectives.
