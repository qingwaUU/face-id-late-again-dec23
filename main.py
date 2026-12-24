"""Not Secretly My Neighbour — Late Again (att2, record-gate rewrite).

A one-line excuse for the make.fun "Late Again" bounty. Running this
script writes the entry line to /output/entry.txt by default, or to
whatever path is passed as the first command-line argument, which is
handy for local testing without touching /output.

The joke: a small neighbourly favour — signing for a parcel — turns
into a lobby identity interrogation, because the courier decides the
helpful signer might secretly be the neighbour in disguise. The whole
entry is a single sentence, kept under the 160-character limit and
checked with an assertion so it can never silently grow too long.

Pure Python standard library only; no third-party dependencies.
"""

import os
import sys

# The entry line, exactly as submitted. The em dash and the apostrophes
# are part of the joke's rhythm, so keep them intact when editing.
ENTRY = (
    "Sorry I'm late — I signed for my neighbour's parcel, then had "
    "to prove to the courier I wasn't secretly my neighbour."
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
