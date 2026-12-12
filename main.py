#!/usr/bin/env python3
"""Write the entry text to the output file."""

import argparse
import os
import sys

ENTRY = "Crispy chili eggs on salted yogurt: fry eggs in chili oil until lacy, spoon over yogurt, drizzle the hot oil — restaurant drama, three ingredients."


def validate(entry):
    if not entry or not entry.strip():
        raise ValueError("entry must be non-empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def write(entry, output_path):
    validate(entry)
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    os.chmod(output_path, 0o644)
    with open(output_path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise ValueError("written output does not match entry byte for byte")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the entry text.")
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args(argv)
    try:
        write(ENTRY, args.output)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
