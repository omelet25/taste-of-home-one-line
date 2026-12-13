#!/usr/bin/env python3
"""Write a one-line home recipe to the output file."""

import os
import sys

ENTRY = (
    "Grandma's steaming tomato soup tastes like home because she fries a "
    "spoonful of tomato paste in butter until it darkens and sputters, and "
    "we still dunk our grilled cheese until the crusts go soft."
)


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
