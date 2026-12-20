"""Toddler's one-line negotiation: writes the entry line to entry.txt."""

import os

ENTRY = "One more page — the bear still has his shoes on, and nobody sleeps in shoes.\n"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
