#!/usr/bin/env python3
"""Write the smart fridge's 2 AM family group-chat message."""

import os

LINE = (
    "@Mom, 2:06 AM, fourth opening: he's in his socks whispering "
    "'just looking' at the cake in my light, so I'm putting the "
    "whipped cream in witness protection."
)


def main() -> None:
    text = LINE + "\n"
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(text, end="")
    print(f"({len(text)} characters including newline)")


if __name__ == "__main__":
    main()
