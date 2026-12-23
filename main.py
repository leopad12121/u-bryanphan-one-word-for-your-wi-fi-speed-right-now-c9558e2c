#!/usr/bin/env python3
"""One word for your Wi-Fi speed right now, plus a five-word note.

Writes the entry (one word, then a note of eight words or fewer,
180 characters total or fewer) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt. Deterministic, standard
library only, no network.
"""

import os

LINE = "Dial-up: even Grandma's modem sent condolences."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
