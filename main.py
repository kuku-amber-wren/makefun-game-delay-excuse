"""Entry for One Line, One Excuse.

A single funny sentence excusing a game studio that delayed its
biggest game yet again. The program validates the 200-character gate
and writes the line to /output/entry.txt.
"""

import os


MAX_CHARS = 200


def build_entry() -> str:
    """Revised draft: sharper studio voice, crunch-coffee kicker."""
    return (
        "We're delaying the game again because the final build lives "
        "only on the office PS2 memory card HR confiscated in 2019 and "
        "now uses as a coaster for the coffee that fuels the crunch."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert entry.endswith("."), "entry must be one sentence"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
