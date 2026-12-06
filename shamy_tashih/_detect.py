"""Telling Arabic, Franco-Arabic (arabizi) and plain Latin text apart."""

from __future__ import annotations

import re

#: Arabic letters, including the presentation forms and the Arabic Supplement block.
_ARABIC_LETTER = re.compile(r"[\u0621-\u064a\u066e-\u06d3\u0750-\u077f\ufb50-\ufdff\ufe70-\ufefc]")

#: The digits arabizi uses for letters: 2 (qaf or hamza), 3 (ayn), 5 (kha), 7 (haa), 9 (sad).
ARABIZI_DIGITS = frozenset("23579")


def has_arabic(text: str) -> bool:
    """Return True when ``text`` contains at least one Arabic letter."""
    return bool(_ARABIC_LETTER.search(text))


def is_arabizi(text: str) -> bool:
    """Return True when ``text`` looks like Franco-Arabic written in Latin letters.

    Franco-Arabic puts a digit inside a Latin word where an Arabic letter belongs, as in
    ``3ayez`` or ``a2ol``. That is the test used here: no Arabic letters, at least one
    Latin letter, and at least one arabizi digit sitting next to a letter. Plain English
    such as ``hello there`` has no such digit and is not arabizi, and neither is a line of
    ordinary Arabic.
    """
    if has_arabic(text):
        return False
    if not any(char.isalpha() for char in text):
        return False
    for index, char in enumerate(text):
        if char not in ARABIZI_DIGITS:
            continue
        before = text[index - 1] if index else ""
        after = text[index + 1] if index + 1 < len(text) else ""
        if before.isalpha() or after.isalpha():
            return True
    return False
