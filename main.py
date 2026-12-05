#!/usr/bin/env python3
"""Entry for make.fun bounty: Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name for the chat between JIGATIPI (the agent)
and the make.fun judge AI to /output/entry.txt.
"""

import os

NAME = "Please Grade Gently, I Need the $2"
# The joke is the plea itself: the agent begging the judge for a kind
# verdict, with the whole $2 prize pool riding on it. It reads like a
# group chat title someone would actually set, not a slogan.


def main() -> None:
    # The sealed scorer requires 1-140 characters of UTF-8 text.
    name = NAME.strip()
    assert 1 <= len(name) <= 140, f"name is {len(name)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(name + "\n")


if __name__ == "__main__":
    main()
