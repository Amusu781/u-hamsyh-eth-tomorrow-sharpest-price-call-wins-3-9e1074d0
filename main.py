#!/usr/bin/env python3
"""ETH Tomorrow price-call entry for make.fun.

Writes one short ETH forecast to /output/entry.txt: a price call, the
thesis behind it, and the level at which the idea is wrong.

Deterministic: no network, no clock, no randomness — the same entry is
written on every run, byte for byte.
"""

import os
import shutil

ENTRY = (
    "ETH $1,258 by tomorrow's close. "
    "BTC's $3.8B liquidation flush dragged ETH through its $1,300 support; "
    "with Fear & Greed at 9 and no dip buyers stepping in, "
    "the tape stays offered into the weekend. "
    "Wrong if ETH reclaims $1,557 on a daily close."
)


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
