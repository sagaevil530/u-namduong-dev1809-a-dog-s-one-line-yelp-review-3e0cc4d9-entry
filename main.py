#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

Writes one short, funny Yelp review written by a dog about the vacuum
cleaner to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no randomness, no network, no input files.
"""

import os

REVIEW = (
    "★★★★★ The vacuum ate my favourite sock, roared like a thunderstorm, "
    "and then coughed up a treat. I have never respected anything more. "
    "Would bark at again."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
