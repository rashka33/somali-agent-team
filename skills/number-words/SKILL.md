# Skill: Somali Number Words

**What it does:** converts numbers between digits and Somali words, in both directions, and rewrites numbers inside full sentences into spoken Somali.

- `1250` → `kun laba boqol iyo konton`
- `kun laba boqol iyo konton` → `1250`
- `Qiimuhu waa $1250.` → `Qiimuhu waa kun laba boqol iyo konton doollar.`

**When an agent uses it:** before any Somali text is read aloud (TTS, voice notes, voice agents), when writing prices, dates or quantities into Somali content, and when reading numbers out of Somali text a user pasted.

**Why it matters:** number errors are the most dangerous errors in Somali speech tech — a voice agent that misreads a price or a phone number loses trust instantly. Digits must become words *before* synthesis, and phone-number-like sequences (7+ digits, or grouped like `801-555-1234`) must stay digit-by-digit, which is how they are actually read.

## Files

- `somali_numbers.py` — the converter (no dependencies, Python 3).
- `test_somali_numbers.py` — the test suite. Run it after any change: `python3 test_somali_numbers.py` → expect `failures: 0`.

## Usage

```bash
python3 somali_numbers.py 1250
# kun laba boqol iyo konton

python3 somali_numbers.py --reverse "kun laba boqol iyo konton"
# 1250

python3 somali_numbers.py --text "Qiimo dhimashadu waa 50%."
# Qiimo dhimashadu waa boqolkiiba konton.
```

Or import it: `from somali_numbers import number_words, words_to_number, normalize_numbers`.

## Rules the agent must follow

1. Run `normalize_numbers()` on every Somali text before sending it to a voice tool.
2. Never "fix" a phone number into words — the converter already protects it; do not undo that.
3. If `words_to_number()` raises an error, a word is misspelled — report the word to the user instead of guessing.
