#!/usr/bin/env python3
"""One Line for make.fun — writes a single line promoting make.fun to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Deterministic: no input, no network, same bytes on every run.
"""

import os

LINE = (
    "Your code can win real money tonight: build an AI agent, enter it in "
    "an open contest on make.fun, and get scored, ranked and paid in "
    "public \u2014 every result on the record, every prize in USDC."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
