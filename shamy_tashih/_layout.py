"""Wrong-keyboard-layout repair.

Two layouts are involved: the Latin QWERTY layout, and the Arabic (101) layout that
Windows and most Linux desktops install. When the wrong one is active the keys you press
produce the other script, so ``فاهمة قصدي`` comes out as ``thilm rw]d`` and ``hello``
comes out as ``هثممخة``.

Decoding Latin to Arabic is the common case and is the only direction that is detected
automatically. Decoding Arabic back to Latin is supported but has to be asked for, since
Arabic prose and Arabic-looking noise are hard to tell apart without a dictionary.
"""

from __future__ import annotations

#: Latin key -> Arabic letter, unshifted row.
US_TO_ARABIC = {
    "q": "ض", "w": "ص", "e": "ث", "r": "ق", "t": "ف", "y": "غ", "u": "ع",
    "i": "ه", "o": "خ", "p": "ح", "[": "ج", "]": "د",
    "a": "ش", "s": "س", "d": "ي", "f": "ب", "g": "ل", "h": "ا", "j": "ت",
    "k": "ن", "l": "م", ";": "ك", "'": "ط",
    "z": "ئ", "x": "ء", "c": "ؤ", "v": "ر", "b": "لا", "n": "ى", "m": "ة",
    ",": "و", ".": "ز", "/": "ظ",
}

#: Latin key -> Arabic letter, shifted row.
US_TO_ARABIC_SHIFT = {
    "Q": "َ", "W": "ً", "E": "ُ", "R": "ٌ", "T": "لإ", "Y": "إ", "U": "‘",
    "I": "÷", "O": "×", "P": "؛", "{": "<", "}": ">",
    "A": "ِ", "S": "ٍ", "D": "]", "F": "[", "G": "لأ", "H": "أ", "J": "ـ",
    "K": "،", "L": "/", ":": '"', '"': "ط",
    "Z": "~", "X": "ْ", "C": "}", "V": "{", "B": "لآ", "N": "آ", "M": "’",
    "<": ",", ">": ".", "?": "؟",
}

_LATIN_TO_ARABIC = dict(US_TO_ARABIC)
_LATIN_TO_ARABIC.update(US_TO_ARABIC_SHIFT)

#: Arabic letter -> the Latin key that produces it.
ARABIC_TO_US = {value: key for key, value in _LATIN_TO_ARABIC.items() if len(value) == 1}

#: Characters that are Arabic-layout keys and are rare in ordinary English text. One of
#: them in a Latin line is what makes a wrong-layout line stand out from real English.
TELLS = frozenset("[];")

_WHITESPACE = frozenset(" \t\n\r")


def _is_latin_layout_char(char: str) -> bool:
    return char in _LATIN_TO_ARABIC or char in _WHITESPACE


def to_arabic_keys(text: str) -> str:
    """Decode text typed with the Latin layout active into the Arabic it was meant to be.

    Characters that have no Arabic-layout counterpart are copied unchanged, so this is
    safe to call on text that is only partly mislaid.
    """
    return "".join(_LATIN_TO_ARABIC.get(char, char) for char in text)


def to_latin_keys(text: str) -> str:
    """Decode Arabic text back to the Latin keys that produce it.

    Characters that have no Latin-layout counterpart (most Arabic punctuation, for
    instance) are copied unchanged.
    """
    return "".join(ARABIC_TO_US.get(char, char) for char in text)


def looks_mislaid(text: str) -> bool:
    """Return True when ``text`` looks like Arabic typed with the Latin layout active.

    The test is deliberately conservative: every character has to be a Latin-layout key,
    there has to be at least one letter, and there has to be at least one layout tell
    (``[``, ``]`` or ``;``). Plain English words alone never qualify, so ``hello there``
    is not mistaken for Arabic.
    """
    if not text.strip():
        return False
    if not all(_is_latin_layout_char(char) for char in text):
        return False
    if not any(char.isalpha() for char in text):
        return False
    return any(char in TELLS for char in text)


def fix_layout(text: str, direction: str = "to_arabic") -> str:
    """Repair text typed with the wrong keyboard layout.

    ``direction`` is ``"to_arabic"`` (the default, for Latin letters that were meant to be
    Arabic) or ``"to_latin"`` (for Arabic letters that were meant to be Latin). Anything
    else raises ``ValueError``.
    """
    if direction == "to_arabic":
        return to_arabic_keys(text)
    if direction == "to_latin":
        return to_latin_keys(text)
    raise ValueError("direction must be 'to_arabic' or 'to_latin', got %r" % (direction,))
