#!/usr/bin/env python3
"""Somali number-words converter.

Turns digits into Somali words and Somali words back into digits:

    1250  ->  "kun laba boqol iyo konton"
    "kun laba boqol iyo konton"  ->  1250

Also normalizes numbers inside full sentences (for text-to-speech and
voice agents): prices, percentages and decimals become spoken Somali,
while phone-number-like sequences stay digit-by-digit.

Usage:
    python3 somali_numbers.py 1250
    python3 somali_numbers.py --reverse "kun laba boqol iyo konton"
    python3 somali_numbers.py --text "Qiimuhu waa $1250."
"""
import re
import sys

ONES = ["eber", "kow", "laba", "saddex", "afar", "shan", "lix",
        "toddoba", "sideed", "sagaal"]
TENS = {2: "labaatan", 3: "soddon", 4: "afartan", 5: "konton", 6: "lixdan",
        7: "toddobaatan", 8: "sideetan", 9: "sagaashan"}

_ONE_VAL = {w: i for i, w in enumerate(ONES)}
_TEN_VAL = {w: k * 10 for k, w in TENS.items()}


def _w99(n):
    if n < 10:
        return ONES[n]
    if n == 10:
        return "toban"
    if n < 20:
        return ONES[n - 10] + " iyo toban"
    t, r = divmod(n, 10)
    return TENS[t] + (" iyo " + ONES[r] if r else "")


def _w999(n):
    h, r = divmod(n, 100)
    parts = []
    if h:
        parts.append("boqol" if h == 1 else ONES[h] + " boqol")
    if r:
        parts.append(_w99(r))
    return " iyo ".join(parts)


def number_words(n):
    """Integer 0..999,999,999 -> Somali words.

    Scale groups are joined with a space: 1250 -> 'kun laba boqol iyo konton'.
    Beyond the millions range, falls back to digit-by-digit instead of failing.
    """
    if n == 0:
        return "eber"
    if n >= 1_000_000_000:
        return " ".join(ONES[int(d)] for d in str(n))
    mil, rem = divmod(n, 1_000_000)
    parts = []
    if mil:
        parts.append("milyan" if mil == 1 else _w999(mil) + " milyan")
    th, rem2 = divmod(rem, 1000)
    if th:
        parts.append("kun" if th == 1 else _w999(th) + " kun")
    if rem2:
        parts.append(_w999(rem2))
    return " ".join(parts)


def words_to_number(text):
    """Somali number words -> integer. 'kun laba boqol iyo konton' -> 1250."""
    total = 0
    group = 0
    for tok in text.lower().replace(",", " ").split():
        if tok == "iyo":
            continue
        if tok in _ONE_VAL:
            group += _ONE_VAL[tok]
        elif tok in _TEN_VAL:
            group += _TEN_VAL[tok]
        elif tok == "toban":
            group += 10
        elif tok == "boqol":
            group = (group or 1) * 100
        elif tok == "kun":
            total += (group or 1) * 1000
            group = 0
        elif tok == "milyan":
            total += (group or 1) * 1_000_000
            group = 0
        else:
            raise ValueError(f"not a Somali number word: {tok!r}")
    return total + group


def _decimal_words(intpart, fracdigits):
    return number_words(int(intpart)) + " dhibic " + " ".join(
        ONES[int(d)] for d in fracdigits)


def _num_token_words(tok):
    tok = tok.strip()
    if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", tok):
        tok = tok.replace(",", "")
    if "." in tok:
        ip, fp = tok.split(".", 1)
        return _decimal_words(ip, fp)
    if "," in tok:
        ip, fp = tok.split(",", 1)
        return _decimal_words(ip, fp)
    return number_words(int(tok))


_PHONE_CONTIG = re.compile(r"\d{7,}")
_PHONE_GROUPED = re.compile(r"\d[\d\- ]{4,}\d")
_NUM_CORE = r"(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+|\d+)"
_PERCENT = re.compile(_NUM_CORE + r"\s*%")
_MONEY = re.compile(r"\$\s*" + _NUM_CORE)
_NUMBER = re.compile(r"(?<!\w)(\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+|\d+,\d{1,2}(?!\d)|\d+)(?!\w)")


def normalize_numbers(text):
    """Spoken form of a sentence: numbers become Somali words.

    Phone-like sequences (7+ digits, or grouped like 801-555-1234) are
    left as digits, which is how they should be read aloud.
    """
    protected = []

    def _tag(i):
        s = ""
        i += 1
        while i:
            i, r = divmod(i - 1, 26)
            s = chr(97 + r) + s
        return f"\x00{s}\x00"

    def stash(m):
        s = m.group(0)
        if sum(c.isdigit() for c in s) >= 7:
            protected.append(s)
            return _tag(len(protected) - 1)
        return s

    out = _PHONE_GROUPED.sub(stash, text)
    out = _PHONE_CONTIG.sub(stash, out)
    out = _PERCENT.sub(lambda m: "boqolkiiba " + _num_token_words(m.group(1)), out)
    out = _MONEY.sub(lambda m: _num_token_words(m.group(1)) + " doollar", out)
    out = _NUMBER.sub(lambda m: _num_token_words(m.group(1)), out)
    for i, s in enumerate(protected):
        out = out.replace(_tag(i), s)
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    if args[0] == "--reverse":
        print(words_to_number(" ".join(args[1:])))
    elif args[0] == "--text":
        print(normalize_numbers(" ".join(args[1:])))
    else:
        print(number_words(int(args[0])))
