"""Now We're a Committee — Late Again (att3).

A one-line excuse for the make.fun "Late Again" bounty. Running this
script writes the entry line to /output/entry.txt by default, or to
whatever path is passed as the first command-line argument, which is
handy for local testing without touching /output.

The joke: holding an elevator door is the smallest unit of everyday
politeness, and it is supposed to take two seconds. Here the favour
chains — the stranger who was held for holds it for the next stranger
— and the tiny courtesy quietly grows an organisation. Nobody decided
anything, nobody can leave, and the door is still open. The
punchline is the final word: a committee, formed entirely out of
good manners, with the narrator trapped inside it and running late.

Pure Python standard library only; no third-party dependencies.
"""

import os
import sys

# The entry line, exactly as submitted. The em dash sets the pause
# before the excuse, and the last word carries the whole twist, so
# keep both intact when editing.
ENTRY = (
    "Sorry I'm late — I held the elevator for a stranger, he held "
    "it for another stranger, and now we're a committee."
)

# Bounty rule: one line, at most 160 characters.
assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars"
assert "\n" not in ENTRY, "entry must stay on one line"


def write_entry(output_path: str) -> str:
    """Write ENTRY plus a trailing newline to output_path.

    Creates the parent directory first so /output does not need to
    exist beforehand. Returns the path written, for the caller's
    confirmation message.
    """
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return output_path


def main() -> None:
    """Entry point: argv[1] overrides the default /output/entry.txt."""
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    written = write_entry(output_path)
    print(f"wrote {len(ENTRY)} chars to {written}")


if __name__ == "__main__":
    main()
