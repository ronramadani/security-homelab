#!/usr/bin/env python3
"""Parse Suricata eve.json alerts into a short summary table."""
from __future__ import annotations
import argparse, json, sys
from collections import Counter

def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("eve", help="path to eve.json")
    p.add_argument("-n", type=int, default=20)
    args = p.parse_args()
    counts: Counter[str] = Counter()
    with open(args.eve, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                ev = json.loads(line)
            except json.JSONDecodeError:
                continue
            if ev.get("event_type") != "alert":
                continue
            sig = ev.get("alert", {}).get("signature", "unknown")
            counts[sig] += 1
    for sig, n in counts.most_common(args.n):
        print(f"{n:5d}  {sig}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())