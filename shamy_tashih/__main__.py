"""Command line entry point: ``python -m shamy_tashih "thilm rw]d"``."""

from __future__ import annotations

import argparse
import sys

from . import __version__, fix, looks_mislaid


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="shamy_tashih",
        description="Repair common Arabic typing mistakes.",
    )
    parser.add_argument("text", nargs="*", help="text to repair; reads standard input when empty")
    parser.add_argument("--layout", action="store_true", help="also decode wrong-keyboard-layout text")
    parser.add_argument("--digits", action="store_true", help="convert Arabic-Indic digits to ASCII digits")
    parser.add_argument("--version", action="version", version="shamy-tashih " + __version__)
    args = parser.parse_args(argv)

    text = " ".join(args.text) if args.text else sys.stdin.read()
    if not text:
        parser.error("nothing to repair: pass text or pipe it in")
    result = fix(text, layout=args.layout, digits=args.digits)
    if args.layout and not looks_mislaid(text):
        print("note: the input does not look like wrong-layout text, so no layout change was made", file=sys.stderr)
    sys.stdout.write(result if result.endswith("\n") else result + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
