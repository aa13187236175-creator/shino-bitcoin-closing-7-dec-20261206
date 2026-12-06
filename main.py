#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes the entry text to /output/entry.txt when run.
"""

import os

LINE = "$44,150. Bitcoin steadies after the $40,832 washout: leverage is flushed and shorts cover into the Dec 7 close, with the bounce stalling under $45,000."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
