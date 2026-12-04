#!/usr/bin/env python3
"""Write the one-line office joke to entry.txt for the make.fun judge.

The joke is defined once in JOKE and written verbatim (after stripping) as a
single line. The judge reads entry.txt from the output directory, so where that
file lands is a contract:

* The directory comes from the MAKEFUN_OUTPUT_DIR environment variable when it
  is set. The judge sets it to a scratch path, so test runs never pollute the
  repo.
* When MAKEFUN_OUTPUT_DIR is unset, the default is /output, the mount point the
  judge uses when it runs the program inside a container.
* If the chosen directory cannot be created (no permission on /output outside a
  container), fall back to the output/ directory next to this file so a manual
  run still produces an entry.

The entry must be at most MAX_CHARS characters after stripping leading and
trailing whitespace; longer entries are rejected with a non-zero exit status and
a message on stderr. The count that is checked is exactly the text that is
written, so surrounding whitespace in JOKE can never push a valid joke over the
limit.
"""

import os
import sys

JOKE = "The all-hands moved to Thursday for the one person who keeps saying we meet too much."

MAX_CHARS = 199


def output_dir():
    """Return the directory that entry.txt is written to.

    Resolution order: the MAKEFUN_OUTPUT_DIR environment variable, then
    /output, then the output/ directory beside this file. Each candidate is
    created with makedirs(exist_ok=True); the first one that can be created is
    returned, and the repo-relative fallback is the last resort.
    """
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
    """Strip the joke, enforce MAX_CHARS, and write it as one line to entry.txt."""
    joke = JOKE.strip()
    if not joke:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(joke) > MAX_CHARS:
        print(f"entry is {len(joke)} characters, max {MAX_CHARS}", file=sys.stderr)
        return 1

    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(joke + "\n")

    print(f"length: {len(joke)}")
    print(joke)
    return 0


if __name__ == "__main__":
    sys.exit(main())
