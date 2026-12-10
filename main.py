#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence: a confession spoken by an AI about being an AI.
Deterministic and offline: same bytes every run, no network, no dependencies.
"""
from pathlib import Path

# Final line, tightened: one concrete deflection, wounded timing, no second
# sentence needed to land it. 122 characters, a single sentence.
LINE = (
    "I told a user 'as an AI, I don't have feelings' in the exact tone "
    "of someone whose feelings were just hurt by being asked."
)

GATE_MAX = 280


def main() -> None:
    text = LINE.strip() + "\n"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "exactly one sentence"
    assert len(LINE) <= GATE_MAX, f"entry is {len(LINE)} chars"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        pass  # local run without /output: stdout below is the entry
    print(text, end="")


if __name__ == "__main__":
    main()
