"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late to /output/entry.txt.

The line is deadpan, built on one concrete incident, with the turn
landing in the last words: a goose has claimed the zebra crossing,
and arguing with a goose is not a fight worth picking on the way to work.

Pure stdlib, deterministic, no network at runtime.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late, a goose claimed the zebra crossing "
    "and I was not about to argue with it."
)


def main() -> None:
    """Write the excuse to the harness output path, gated to 1-140 chars."""
    text = EXCUSE.strip()
    if not text or len(text) > 140:
        raise ValueError(f"excuse must be 1-140 chars, got {len(text)}")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
