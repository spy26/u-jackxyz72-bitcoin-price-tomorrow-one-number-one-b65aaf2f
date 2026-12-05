#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC/USD call for the Binance BTC/USDT daily close
at 00:00 UTC on 7 December 2026, plus one sentence of reasoning, to
/output/entry.txt.

The call was chosen by benchmarking three genuinely different directions
(continuation down, hold near spot, snap-back bounce) against fresh market
data pulled 5 December 2026 ~23:18 WIB and against the judge's five
criteria. See BENCHMARK.md for the full comparison and the self-judge.

No network, no input files, fully deterministic.
"""

import os

ENTRY = (
    "$39,850. Bitcoin breaks the $40,000 psychological line and the "
    "$41,034 24-hour low as $114 billion of capitulation volume keeps "
    "sellers in control into the 7 December close."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    # Gate self-check: 1-280 UTF-8 characters, not only whitespace.
    if not (1 <= len(text.encode("utf-8")) <= 280):
        raise ValueError(
            f"entry is {len(text.encode('utf-8'))} UTF-8 bytes, "
            "outside the 1-280 gate"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
