# Mission: Translate my business website

**Goal:** your existing site or page, in clean Somali (or clean English) that a customer actually understands — not word-for-word robot translation.

**Agents:** Scribe (translates) · Researcher (checks terms and facts) · Reviewer (checks meaning)

## Steps

1. **Collect the text.** Coordinator lists every visible string: headings, buttons, prices, captions. Nothing invisible ships untranslated by accident.
2. **Fix the terms first.** Scribe and Researcher agree the key words using `skills/glossary/glossary.csv` — one Somali word per concept, used everywhere (price, order, delivery, guarantee…).
3. **Scribe translates for meaning**, using the method in `skills/translation/SKILL.md`: short sentences, the customer's everyday Somali (or plain business English), numbers and prices copied exactly, never converted silently.
4. **Reviewer back-checks:** picks five sentences at random, translates them back, and compares meaning with the original. Any drift gets fixed, not debated.
5. **Builder** puts the translated text in, keeping layout, prices and phone numbers untouched.
6. **Coordinator** saves the agreed terms into the glossary notes and the result into memory.

## Done when

A Somali-speaking customer (or English-speaking, in reverse) can read the whole page, understand the offer, and the prices and phone number match the original digit-for-digit.
