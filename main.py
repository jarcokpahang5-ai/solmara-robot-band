#!/usr/bin/env python3
"""Entry for 'Name the Robot Band' (make.fun).

Writes one funny line naming a robot band to /output/entry.txt and
prints exactly that line to stdout. Pure Python 3 standard library,
deterministic, no network, no sibling imports.
"""

import os

ENTRY = "The Rusty Bolts \u2014 a robot band that tunes up in binary and solos so hard they shake their own screws loose."


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
