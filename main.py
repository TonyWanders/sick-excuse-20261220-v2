"""One Line: The Funniest Excuse for Calling in Sick.

Writes the one-line entry (at most 160 characters) to /output/entry.txt
by default, or to a path given as the first argument.
"""

import os
import sys

ENTRY = (
    "Sorry boss, I have a fever and a throat like sandpaper, and I just "
    "coughed up something that asked for its own sick day."
)


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
