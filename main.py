#!/usr/bin/env python3
"""A Wi-Fi router's confession: why it dies every night.

Writes the entry (max 160 characters, one line) to /output/entry.txt
by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"

# The confession is assembled from its beats: the admission, the
# motive, and the owner's long-running lie at the end.
OPENING = "I confess: I fake dying every night"
BEATS = [
    "because those 30 seconds unplugged are my only vacation",
    "and your 'one more video' hasn't been one since 2019",
]


def build_entry() -> str:
    """Assemble the router's confession from its component beats."""
    return f"{OPENING} {', '.join(BEATS)}."


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be exactly one line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    # The joke needs the confession, the fake-out, and the vacation.
    for cue in ("confess", "fake dying", "unplugged", "vacation", "one more video"):
        if cue not in line:
            raise ValueError(f"entry must keep the {cue!r} cue")
    if ".." in line or ",," in line or " :" in line:
        raise ValueError("entry must not contain doubled punctuation")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; maximum is {MAX_CHARS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the Wi-Fi router confession entry line."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    line = build_entry()
    try:
        validate(line)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
