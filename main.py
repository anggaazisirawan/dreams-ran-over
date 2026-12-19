#!/usr/bin/env python3
"""Dreams Ran Over -- a text to the boss after waking two hours late.

The excuse is assembled from its two beats: the confession (the dream
meeting ran over) and the sting (the dreams, unlike the texter, showed
up). Keeping the beats separate makes the word budget easy to audit:
the bounty wants the whole message under 25 words, and the gate caps
the artifact at 180 characters.
"""

import os
import sys
from pathlib import Path

WORD_LIMIT = 25          # message must stay strictly under this
CHAR_GATE = 180          # hard cap on the written line

CONFESSION = "I woke up two hours late because my dreams had a meeting that ran over"
STING = "unlike me, they showed up"


def compose_excuse() -> str:
    """Join confession and sting into the single text-message line."""
    return f"{CONFESSION}; {STING}."


def audit(message: str) -> tuple[int, int]:
    """Check the line against every rule before it is allowed out."""
    words = message.split()
    if message != message.strip() or "  " in message:
        raise ValueError("excuse must not carry stray whitespace")
    if "two hours late" not in message:
        raise ValueError("excuse must own up to the two hours")
    if "\n" in message or "\r" in message:
        raise ValueError("excuse must be exactly one line")
    if not message.endswith("."):
        raise ValueError("excuse should land with a full stop")
    if len(words) >= WORD_LIMIT:
        raise ValueError(f"{len(words)} words is not under {WORD_LIMIT}")
    if len(message) > CHAR_GATE:
        raise ValueError(f"{len(message)} chars exceeds the {CHAR_GATE} gate")
    return len(words), len(message)


def output_path() -> Path:
    """Where the harness expects the artifact: env override, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main() -> int:
    message = compose_excuse()
    word_count, char_count = audit(message)

    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = (message + "\n").encode("utf-8")
    target.write_bytes(payload)

    # Read the file back off disk and demand byte equality, so a partial
    # or mangled write can never pass silently.
    if target.read_bytes() != payload:
        raise RuntimeError(f"read-back mismatch at {target}")

    print(message)
    print(f"words={word_count} chars={char_count} wrote={target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
