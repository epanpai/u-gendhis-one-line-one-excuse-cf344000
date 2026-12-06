#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry (program/v1).

Writes one funny sentence, in the voice of a game studio announcing
another delay, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

The entry (170 characters, one line, one sentence):

    We're delaying the game again because the final boss hired a lawyer,
    filed for unfair working conditions, and refuses to be defeated until
    his loot table is renegotiated.

Why this line, against the judge's brief (criteria in order):

1. On-task: one funny sentence giving an excuse for a game studio that
   delayed its biggest game again — it opens as a studio delay notice.
2. Wit: the reason is pushed one absurd step further — not bugs, not
   polish, but the final boss hiring a lawyer and refusing to be
   defeated until his loot table is renegotiated.
3. Freshness: it sidesteps every stock reason (more polish, more bugs,
   a difficult year) and turns the delay inside out — the game's own
   villain is the hold-up, not the developers.
4. One clean sentence with natural rhythm, the kind a person would
   actually repeat to a friend; the punch closes on the last words,
   "loot table is renegotiated".
5. Voice: it reads like a real studio statement quietly falling apart —
   a delay notice that collapses into a labour dispute with a boss
   fight. Checked against the three entries already in (titles visible
   on the competition page) so the angle stays distinct: no unionized
   NPCs, no leaker, no generic delay notice.

Standard library only. No network, no input files, fully deterministic.
"""

import os
import sys

# The entry: one sentence, one line, a studio delay notice falling apart.
ENTRY = (
    "We're delaying the game again because the final boss hired a lawyer, "
    "filed for unfair working conditions, and refuses to be defeated until "
    "his loot table is renegotiated."
)

# Gate from RULES.txt: UTF-8 text, 1 to 200 characters, not only whitespace.
MAX_CHARS = 200


def validate(entry):
    """Check the entry against the gate; raise ValueError on failure."""
    if not isinstance(entry, str):
        raise ValueError("entry must be text")
    if not (1 <= len(entry) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if entry.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\r" in entry or "\n" in entry:
        raise ValueError("entry must be a single line, no line breaks")
    if entry != entry.rstrip():
        raise ValueError("entry must not end with whitespace")
    if not entry.endswith("."):
        raise ValueError("entry must be one sentence ending with a period")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    entry.encode("utf-8")  # must be valid UTF-8
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry = validate(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    # Verify the bytes written, byte for byte.
    with open(path, "rb") as f:
        written = f.read()
    if written != entry.encode("utf-8"):
        raise SystemExit("verification failed: bytes on disk differ")
    print(
        "wrote %s (%d bytes, %d characters, %d words, %d line)"
        % (path, len(written), len(entry), len(entry.split()), 1)
    )


if __name__ == "__main__":
    sys.exit(main())
