#!/usr/bin/env python3
"""Tests for somali_numbers.py — run: python3 test_somali_numbers.py"""
import sys
from somali_numbers import number_words, words_to_number, normalize_numbers

CASES = [
    (0, "eber"), (1, "kow"), (2, "laba"), (7, "toddoba"), (9, "sagaal"),
    (10, "toban"), (11, "kow iyo toban"), (19, "sagaal iyo toban"),
    (20, "labaatan"), (45, "afartan iyo shan"), (90, "sagaashan"),
    (100, "boqol"), (145, "boqol iyo afartan iyo shan"),
    (999, "sagaal boqol iyo sagaashan iyo sagaal"),
    (1000, "kun"), (1250, "kun laba boqol iyo konton"),
    (2000, "laba kun"), (2025, "laba kun labaatan iyo shan"),
    (1000000, "milyan"), (2500000, "laba milyan shan boqol kun"),
]

TEXT_CASES = [
    ("Qiimuhu waa $1250.", "Qiimuhu waa kun laba boqol iyo konton doollar."),
    ("Qiimo dhimashadu waa 50%.", "Qiimo dhimashadu waa boqolkiiba konton."),
    ("Waa 3.5 kiilo.", "Waa saddex dhibic shan kiilo."),
    ("Wac 801-555-1234.", "Wac 801-555-1234."),
    ("Waxaa jira 2000 oo qof.", "Waxaa jira laba kun oo qof."),
]

bad = 0
for n, want in CASES:
    got = number_words(n)
    ok = got == want
    bad += (not ok)
    print(("OK  " if ok else "FAIL"), n, "->", repr(got), "" if ok else f"(want {want!r})")
    back = words_to_number(want)
    ok2 = back == n
    bad += (not ok2)
    print(("OK  " if ok2 else "FAIL"), repr(want), "->", back, "" if ok2 else f"(want {n})")

for src, want in TEXT_CASES:
    got = normalize_numbers(src)
    ok = got == want
    bad += (not ok)
    print(("OK  " if ok else "FAIL"), repr(src), "->", repr(got), "" if ok else f"(want {want!r})")

# Round-trip sweep: every number 0..9999 plus samples above
for n in list(range(0, 10000)) + [123456, 999999, 1000000, 7654321, 999999999]:
    if words_to_number(number_words(n)) != n:
        bad += 1
        print("FAIL roundtrip", n, number_words(n))

print("failures:", bad)
sys.exit(1 if bad else 0)
