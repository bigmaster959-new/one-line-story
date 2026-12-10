"""One Line, One Whole Story — make.fun entry.

Writes a single original one-line story to /output/entry.txt.
The story: a lighthouse keeper, a thirty-year vigil, and the one
night it mattered.

The program validates its own output against the competition gate
before finishing: the file must be UTF-8 text of 1 to 240 characters,
a single line, and not only white space.
"""

import os
import sys

STORY = (
    "For thirty years after the last ship passed, old Elias kept the "
    "lighthouse burning \u2014 and the one night he let it go dark, "
    "his son's boat never came home."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 240


def validate(text: str) -> None:
    """Enforce the competition gate; fail loudly instead of writing bad output."""
    if not text.strip():
        raise ValueError("story must not be only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"story is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text.strip():
        raise ValueError("story must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(STORY)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(STORY)
    # Re-read what was written and re-check it, so a bad write cannot slip through.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != STORY:
        raise ValueError("written output does not match the story")
    validate(written)
    print(f"wrote {OUTPUT_PATH}: {len(written)} chars, gate OK")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
