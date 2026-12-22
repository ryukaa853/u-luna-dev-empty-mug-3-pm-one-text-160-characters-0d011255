#!/usr/bin/env python3
"""Write one text (148 chars): an empty mug texts its owner at 3 PM.

The joke is a betrayal scene, not a pile of gags: the mug saw the 2 PM
decaf go into the blue mug, and offers a deal — refill me properly and
I'll pretend she doesn't exist. Personifying the blue mug as "she" makes
the final words carry the laugh. Deterministic, stdlib only, no network.
"""
import os
import sys

LINE = (
    "3 PM, your desk. Your mug here. I saw the 2 PM decaf in the blue "
    "mug, like I wouldn't notice. Refill me properly and I'll pretend "
    "she doesn't exist."
)


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
