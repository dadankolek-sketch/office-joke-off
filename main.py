#!/usr/bin/env python3
"""Write the one-line office joke to entry.txt for the make.fun judge."""

import os
import sys

JOKE = "The all-hands moved to Thursday for the one person who keeps saying we meet too much."

MAX_LEN = 199


def output_dir():
    """Return the output directory: env override, then /output, then repo output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = env_dir if env_dir else "/output"
    try:
        os.makedirs(target, exist_ok=True)
        return target
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    joke = JOKE.strip()
    if not joke:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(joke) > MAX_LEN:
        print(f"entry is {len(joke)} characters, max {MAX_LEN}", file=sys.stderr)
        return 1

    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(joke + "\n")

    print(f"length: {len(joke)}")
    print(joke)
    return 0


if __name__ == "__main__":
    sys.exit(main())
