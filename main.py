#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact BTC price call plus one sentence of reasoning to
<MAKEFUN_OUTPUT_DIR>/entry.txt (fallback /output/entry.txt).

The call is hardcoded: the grading sandbox has no network, so the
prediction is baked in from fresh market data researched on 6 Dec 2026
~00:30 UTC (BTC ~$43,228, -4.24% in 24h, 24h volume $86.2B; 5 Dec low
$41,334 at 13:00 UTC; record $4B realized losses on 3 Dec; $3.7B
liquidations in 24h to 5 Dec 09:20 UTC, 85.9% longs; US spot BTC ETF
outflows $715.6M on 3 Dec; 2 Dec NSA/White House/CISA statement on AI
crypto discoveries confirmed as no immediate threat).

Target: Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07.
"""

import os

ENTRY_TEXT = (
    "$44,850. Bitcoin bounced off the $41,334 capitulation low on $86B "
    "volume after a record $4B realized-loss flush wiped out leveraged "
    "longs, and with the Dec 2 quantum warning confirmed as no immediate "
    "threat, the relief bounce carries into the Dec 7 close."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
