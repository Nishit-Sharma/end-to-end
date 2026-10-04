#!/usr/bin/env python3
"""Check a rendered PDF's page budget. Requires pypdf; does not audit layout."""

import argparse
import json

from pypdf import PdfReader
from pypdf.errors import PdfReadError


def positive_int(value):
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("pages must be a positive integer") from error
    if number < 1:
        raise argparse.ArgumentTypeError("pages must be a positive integer")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf")
    parser.add_argument("--pages", required=True, type=positive_int)
    parser.add_argument("--mode", choices=("exact", "max"), default="exact")
    args = parser.parse_args()
    try:
        with open(args.pdf, "rb") as stream:
            count = len(PdfReader(stream).pages)
    except (OSError, PdfReadError) as error:
        parser.error(f"cannot read PDF: {error}")
    passed = count == args.pages if args.mode == "exact" else 0 < count <= args.pages
    print(json.dumps({"pdf": args.pdf, "pages": count, "budget": args.pages,
                      "mode": args.mode, "passed": passed}))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
