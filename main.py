#!/usr/bin/env python3
"""Write the fridge-written dating profile line to entry.txt.

The fridge writes in earnest dating-profile voice ("Seeking something
serious"), grounds the joke in one specific, dated fridge observation
(a Tupperware from March), then lands two linked punchlines: the
leftovers are literally growing on him, and the fridge itself is the
third wheel in its own home. One sentence, one breath, 166 chars.
"""

import os

ENTRY = (
    "Seeking something serious: his longest commitment is a "
    "Tupperware from March that's literally growing on him, and "
    "I'm tired of being the third wheel in my own fridge."
)

MAX_CHARS = 200


def validate_entry(text: str) -> str:
    """Return the entry unchanged, asserting the competition limits."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text, "entry must be one line"
    assert text.endswith("."), "entry must end as one sentence"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    return text


def write_entry(text: str) -> str:
    """Write the validated entry deterministically; return its path."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(validate_entry(text) + "\n")
    return path


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
