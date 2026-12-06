#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December -- make.fun entry.

Running this program produces the entry file the competition scores:
one exact Bitcoin price call for the Binance BTC/USDT daily close on
7 December, plus one sentence of concrete reasoning. The file lands at
/output/entry.txt, or at $MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""

import os

# Same grounded call as the 7 Dec close: BTC ~$43,100 on 6 Dec, washout low
# $40,832, resistance $45,000.
ENTRY = "$44,150. Bitcoin steadies after the $40,832 washout: the leverage flush is done, shorts cover into the Dec 7 close, and the bounce stalls just under $45,000 resistance."


def entry_text():
    """Return the exact text that is submitted as the entry."""
    return ENTRY


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
