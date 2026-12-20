#!/usr/bin/env python3
"""Write the single-sentence entry for One Packet, One Genius Upgrade."""

from pathlib import Path

ENTRY = (
    "Whisk the seasoning packet with a spoon of mayonnaise, an egg yolk "
    "and grated garlic, then add hot noodle water slowly: silky, golden, "
    "tonkotsu-rich broth clings to every strand."
)


def _guard_the_sentence() -> None:
    # One packet, one line: refuse anything that is not a single,
    # comfortably-under-the-cap sentence before it touches disk.
    assert 0 < len(ENTRY) <= 180, "entry must fit the 180-character cap"
    assert ENTRY.endswith("."), "entry should close with a full stop"
    assert ENTRY.count(".") == 1, "entry must stay a single sentence"
    assert "\n" not in ENTRY, "entry must not sprawl across lines"


def main() -> None:
    _guard_the_sentence()
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
