#!/usr/bin/env python3
"""One word for the Wi-Fi speed right now, plus a short punchy note.

The entry is one word followed by a note of at most eight words, the
whole text inside 180 characters: the word damns the speed, the note
turns it into a race against a glacier.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is
set, otherwise to /output/entry.txt. Standard library only, no network,
same bytes on every run.
"""

import os

LINE = "Glacial: the glacier just lapped my download, twice."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
