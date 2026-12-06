# Contributing to shamy-tashih

Thanks for looking. This is a small library with a narrow promise: repair the mistakes that
come from typing Arabic, in pure Python, with no dependencies and no downloaded data.

## The rules that matter

1. **No dependencies.** The package must stay installable with `pip install shamy-tashih`
   and nothing else. Test-only tools are fine; add them to the `test` extra in
   `pyproject.toml`.
2. **Python 3.8 or newer.** CI runs the suite on 3.8 through 3.13, on Linux and Windows.
3. **Tests come with the change.** Every new function or behaviour change needs a test in
   `tests/test_tashih.py`, and the test has to fail without your change. If you cannot show
   that, the test is not testing anything.
4. **Mappings have to be real.** If you add a keyboard layout or a lookalike letter, say
   where the mapping comes from: the layout's own published key map, a dictionary, or your
   own typing with two example sentences. A wrong mapping silently corrupts other people's
   text, which is worse than a missing one.
5. **Nothing that guesses.** A repair that cannot be justified from the text itself belongs
   behind a flag, not in `fix()`. Silent changes to meaning are the one thing this library
   refuses to do.

## Setting up

```bash
git clone https://github.com/omarelshamy25x/shamy-tashih.git
cd shamy-tashih
python -m pytest -q
```

## Claiming an issue

Comment on the issue to say you are taking it. Small pull requests are welcome, one issue
per pull request. If someone else already opened a pull request for the same issue, the
maintainer will say so on the issue rather than leave you guessing.

## What a good pull request looks like

- The change is small and does one thing.
- The tests are in `tests/test_tashih.py` and they fail on `main` without your change.
- The commit message says what changed and why.
- You ran `python -m pytest -q` locally and it passed.
