#!/usr/bin/env python3
"""Prediction: Solana's lowest price in the next 24 hours.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
a single predicted lowest SOL price in USD plus a short reason.

Stdlib only, no network, fully deterministic: the call is fixed at build
time from the market read at 21:19 WIB Tue 8 Dec 2026 (SOL ~$59.84-60.45,
24h low $58.68, -17-18% over 7 days on the broad crypto security selloff;
recent daily lows Dec 7 $58.94, Dec 6 $56.49, Dec 5 $53.02).

Call: $56.12 - just below Dec 6's $56.49 low. The security-selloff flush
has already taken out the 24h low once and momentum is still one-way down;
the next leg sweeps the stops sitting under Dec 6's low before any bounce.
"""

import os
import sys

# One exact number, one short earned reason. No range, no hedge.
ENTRY = "$56.12 \u2014 Security-selloff flush breaks Dec 6's $56.49 low as stop-losses cascade below it."


def main() -> int:
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        print("entry out of gate bounds", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
