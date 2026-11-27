#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse — make.fun entry.

Prints the entry: a single line, under 200 characters, that someone could
send to call in sick.
"""

EXCUSE = "I got stung by a bee on my typing finger, so until my hand stops looking like a cartoon glove, I'm on medical leave."

MAX_CHARS = 200  # the bounty requires a single line under 200 characters


def get_excuse() -> str:
    """Return the entry line, guaranteed a single line under MAX_CHARS."""
    line = EXCUSE.strip()
    if "\n" in line:
        raise SystemExit("excuse must be a single line")
    if len(line) >= MAX_CHARS:
        raise SystemExit(f"excuse is {len(line)} chars, must be under {MAX_CHARS}")
    return line


def main() -> None:
    print(get_excuse())


if __name__ == "__main__":
    main()
