"""shamy-tashih: repair common Arabic typing mistakes.

The library fixes the mistakes that come from typing, not from the language: text typed
with the wrong keyboard layout, letters produced by a neighbouring keyboard layout, runs
of repeated letters, and stray spaces. It is not a translator, it does not convert between
languages, and it leaves Franco-Arabic (arabizi) exactly as written.

    >>> from shamy_tashih import fix, fix_layout
    >>> fix_layout("thilm rw]d")
    '\u0641\u0627\u0647\u0645\u0629 \u0642\u0635\u062f\u064a'
    >>> fix("\u0643\u062a\u0627\u0627\u0627\u0628")
    '\u0643\u062a\u0627\u0628'
"""

from __future__ import annotations

from ._detect import has_arabic, is_arabizi
from ._layout import fix_layout, looks_mislaid, to_arabic_keys, to_latin_keys
from ._spacing import fix_spacing, squeeze_repeats
from ._variants import fix_variants

__version__ = "0.1.0"

__all__ = [
    "fix",
    "fix_layout",
    "fix_spacing",
    "fix_variants",
    "has_arabic",
    "is_arabizi",
    "looks_mislaid",
    "squeeze_repeats",
    "to_arabic_keys",
    "to_latin_keys",
]


def fix(text: str, layout: bool = False, digits: bool = False) -> str:
    """Repair the common typing mistakes in ``text``.

    By default this folds keyboard-variant letters, removes invisible marks and tatweel,
    squeezes repeated letters and tidies spacing. It never changes the layout unless
    ``layout=True``, because decoding the wrong-layout direction on a line that was not
    mislaid turns real English into Arabic noise. With ``layout=True`` the line is decoded
    only when :func:`looks_mislaid` recognises it.

    Franco-Arabic is returned unchanged, and so is any text with no Arabic in it and
    nothing to repair.
    """
    if not isinstance(text, str):
        raise TypeError("fix() expects a str, got %s" % type(text).__name__)
    if is_arabizi(text):
        return text
    out = text
    if layout and looks_mislaid(out):
        out = fix_layout(out)
    out = fix_variants(out, digits=digits)
    out = fix_spacing(out)
    return out
