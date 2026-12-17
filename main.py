#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes the entry text (exactly three numbered steps, <=280 characters)
to entry.txt inside MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

ENTRY = (
    "1. Don't stir or scrape. Spoon the top layer into a bowl, leaving a "
    "thin buffer over the crust so no char follows.\n"
    "2. Lay a slice of white bread on top, cover 5 minutes; it soaks up "
    "the burnt smell, no wet grains.\n"
    "3. Remove the bread, fluff lightly, serve fluffy and separate.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
