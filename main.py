# SPDX-License-Identifier: MIT
"""Write the one-line late excuse entry and verify it on read-back.

The joke is built artifact-first: a lift inspector trapped in the very
lift he came to inspect, a twenty-minute tally, and digestives passed
through the door gap. The twist and its consequence land in the final
clause, yet the whole line still reads like an excuse you could really
send to a boss.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry I'm late — our lift inspector got stuck in the lift, "
    "so I spent twenty minutes passing him digestives through the door gap."
)

# The concrete artifacts that carry the joke, in the order they must appear.
ARTIFACTS = ("lift inspector", "twenty minutes", "digestives", "door gap")

MIN_CHARS = 1
MAX_CHARS = 140


def check(text):
    """Raise ValueError if the entry breaks any gate or craft rule."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if "  " in text:
        raise ValueError("entry contains a double space")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    position = -1
    for artifact in ARTIFACTS:
        found = text.find(artifact, position + 1)
        if found == -1:
            raise ValueError("artifact %r missing or out of order" % artifact)
        position = found
    # Beat order: apology first, then the cause, then the consequence in
    # the final clause — the laugh must land last, not be telegraphed.
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    beats = ("Sorry I'm late — ", "got stuck in the lift", "so I spent")
    beat_position = -1
    for beat in beats:
        found = text.find(beat, beat_position + 1)
        if found == -1:
            raise ValueError("beat %r missing or out of order" % beat)
        beat_position = found
    if text.rfind("door gap") < beat_position:
        raise ValueError("final artifact must sit in the consequence clause")


def main():
    check(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise ValueError("read-back does not match the entry exactly")
    check(written.rstrip("\n"))

    print("OK %d characters" % len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
