"""Not Secretly My Neighbour — one-line excuse, make.fun att2 entry.

Writes the entry line to /output/entry.txt by default, or to the
path given as argv[1] (for local testing).
"""

import os
import sys

ENTRY = (
    "Sorry I'm late — I signed for my neighbour's parcel, then had "
    "to prove to the courier I wasn't secretly my neighbour."
)

assert len(ENTRY) <= 160, f"entry too long: {len(ENTRY)} chars"


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
