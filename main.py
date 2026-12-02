#!/usr/bin/env python3
"""One-star review of Planet Earth.

Writes a single funny one-line 1-star review of Planet Earth to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output/entry.txt`` in the grader).

The review is a fixed string: no randomness, no network, no clock, so
every run writes the exact same bytes.
"""

import os

REVIEW = (
    "One star. Earth advertises a blue paradise, then charges rent, "
    "fills 70% of the floor with undrinkable water, and lets the sun "
    "run the thermostat."
)


def main() -> None:
    review = REVIEW.strip()
    if not (1 <= len(review) <= 159):
        raise SystemExit(f"review is {len(review)} chars, gate needs 1-159")
    if "\n" in review or not review.strip():
        raise SystemExit("review must be a single non-blank line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(review + "\n")
    os.chmod(path, 0o644)

    # Re-read what landed on disk and check the gate against those bytes,
    # not just the string in memory: the grader judges the file.
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != review + "\n":
        raise SystemExit("entry.txt on disk does not match the review")
    if not 1 <= len(written.strip()) <= 159:
        raise SystemExit("entry.txt fails the 1-159 character gate")


if __name__ == "__main__":
    main()
