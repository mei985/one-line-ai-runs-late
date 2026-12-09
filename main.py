#!/usr/bin/env python3
"""One-line excuse: why the AI runs late.

Writes a single original excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints it to stdout.
Deterministic, no network, no input, no dependencies.
"""

import os

EXCUSE = (
    "Sorry I'm late — I re-read the question so carefully that I got "
    "stuck in the hallway of my own thoughts, and the answer only "
    "showed up after the meeting had already started."
)


def write_entry(output_dir: str) -> str:
    """Write the excuse to entry.txt inside output_dir; return its path."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    return entry_path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)
    print(EXCUSE)


if __name__ == "__main__":
    main()
