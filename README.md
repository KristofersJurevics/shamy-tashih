# shamy-tashih

Repair the mistakes that come from *typing* Arabic, not from the language.

`shamy-tashih` (تصحيح, "correction") is a small pure-Python library for the four things
that go wrong most often when Arabic is typed on a phone or a desktop keyboard:

1. **The wrong keyboard layout was active.** You meant `فاهمة قصدي` and got `thilm rw]d`.
2. **A neighbouring layout produced lookalike letters.** A Persian or Urdu keyboard gives
   `ک` and `ی` where Arabic uses `ك` and `ي`; the two look identical and do not match.
3. **Keys got held down.** `كتااااب` instead of `كتاب`.
4. **Spacing drifted.** `مرحبا , كيفك ؟` instead of `مرحبا، كيفك؟`.

It is not a translator. It does not convert between languages, it does not rewrite
diacritics, and it does not "correct" words into other words: deciding whether `انا` should
be `أنا` needs a dictionary and a grammar, and a library that guesses silently corrupts
text. It leaves Franco-Arabic (arabizi) exactly as written, because `3ayez a2ol 7aga` is
correct Arabizi, not a mistake.

Pure Python, no dependencies, Python 3.8 and newer.

## Install

```bash
pip install shamy-tashih
```

## Quick start

```python
>>> from shamy_tashih import fix, fix_layout, looks_mislaid

>>> fix_layout("thilm rw]d")          # Arabic typed with the Latin layout active
'فاهمة قصدي'

>>> fix("كتااااب   ,  مرحبا")
'كتاب, مرحبا'

>>> fix("مرحبا بك في القاهرة")        # already clean, nothing changes
'مرحبا بك في القاهرة'
```

The layout repair is also a command line tool:

```bash
$ python -m shamy_tashih --layout "thilm rw]d"
فاهمة قصدي
$ echo "كتااااب" | shamy-tashih
كتاب
```

## What each function does

| Function | What it repairs |
| --- | --- |
| `fix(text, layout=False, digits=False)` | Everything below, in one call, minus the layout unless you ask for it. Returns arabizi and plain English unchanged. |
| `fix_layout(text, direction="to_arabic")` | Decodes text typed with the wrong layout. `"to_latin"` goes the other way, for Arabic letters that were meant to be Latin. |
| `looks_mislaid(text)` | True when a Latin line looks like Arabic typed with the Latin layout active. |
| `to_arabic_keys(text)` / `to_latin_keys(text)` | The two directions on their own, without the guessing. |
| `fix_variants(text, digits=False)` | Folds `ک ی ھ ہ ے` to `ك ي ه`, removes tatweel and zero-width/bidi marks, optionally converts Arabic-Indic digits. |
| `fix_spacing(text)` | Collapses runs of three or more identical letters, drops spaces before punctuation, squeezes runs of spaces, keeps line structure. |
| `squeeze_repeats(text, keep=1)` | Only the repeated-letter part. |
| `is_arabizi(text)` / `has_arabic(text)` | The two tests the rest of the library uses to decide what to leave alone. |

## Why the layout repair is opt-in

Decoding the wrong layout is a guess about intent, and the guess is only safe when the line
carries evidence. `thilm rw]d` contains `]`, which is the Arabic `د` key and almost never
appears in English prose, so `looks_mislaid()` recognises it. `hello there` contains only
letters that are Arabic-layout keys too, so a decoder that always fired would turn real
English into Arabic noise. `fix()` therefore leaves the layout alone unless you pass
`layout=True`, and even then it only decodes lines `looks_mislaid()` recognises.

The reverse direction (Arabic letters that were meant to be Latin) is never detected
automatically; ask for it with `fix_layout(text, direction="to_latin")`.

## Limits, stated plainly

- **No dictionary.** Nothing here decides that a word is spelled wrongly. `انا` stays
  `انا`; `أنا` stays `أنا`.
- **Latin layout only.** The table maps the US QWERTY layout to the Arabic (101) layout.
  French AZERTY and the Arabic (102) Mac layout are not mapped yet.
- **Arabic-Indic digits are off by default.** `fix_variants(text, digits=True)` converts
  them; `fix(text, digits=True)` passes the flag through.
- **Text without Arabic is left alone** unless it looks mislaid and you asked for the
  layout repair.

## Development

```bash
git clone https://github.com/omarelshamy25x/shamy-tashih.git
cd shamy-tashih
python -m pytest -q
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for the rules, including how to claim an issue.

## بالعربي

مكتبة صغيرة لتصحيح أخطاء الكتابة العربية، وليست مترجماً:

- تصحيح النص المكتوب بلوحة مفاتيح خاطئة: `thilm rw]d` ← `فاهمة قصدي`
- توحيد الحروف المكررة من لوحات أخرى: `ک` و`ی` ← `ك` و`ي`
- حذف التطويل والعلامات غير المرئية
- ضغط الحروف المكررة وتنظيف المسافات
- لا تلمس الفرانكو-آرابيك ولا النص الإنجليزي، ولا تغيّر الهمزات لأن ذلك يغيّر المعنى

بلا أي اعتماديات، وبايثون 3.8 فأحدث.

## License

MIT, Copyright (c) 2026 Omar Elshamy.
