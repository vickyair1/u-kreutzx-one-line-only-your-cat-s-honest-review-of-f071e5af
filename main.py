#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes exactly one 98-character sentence to /output/entry.txt.
The cat reframes its dead mouse from a gift into a performance
review of its human, then lands the kicker: no raise.
"""

import os

ENTRY = (
    "He thinks my dead mouse was a gift; it was a performance review, "
    "and he should not expect a raise."
)
MAX_CHARS = 120


def validate_entry(entry: str) -> None:
    """Fail loudly if the line would miss this bounty's sealed gate."""
    # Gate guard: UTF-8 text, 1-120 characters, not only whitespace,
    # written as one tight sentence on one line. The line is plain
    # ASCII, so it is 98 characters / 98 UTF-8 bytes.
    encoded = entry.encode("utf-8")
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-120 characters"
    assert len(encoded) == len(entry), "entry must stay plain ASCII"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry.endswith(".") and entry.count(".") == 1, "entry must be one sentence"
    assert "!" not in entry and "?" not in entry, "entry must be one sentence"
    assert entry.startswith("He thinks my dead mouse"), "entry must open on the mouse"


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
