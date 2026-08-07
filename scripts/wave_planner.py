#!/usr/bin/env python3
"""Assign migration waves using heat score = criticality * complexity * risk."""
from __future__ import annotations
import argparse, csv
from pathlib import Path

def score(r):
    def i(k, d=3):
        try: return int(float(r.get(k) or d))
        except Exception: return d
    return i("Criticality") * i("Complexity") * i("Risk")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inventory", required=True)
    ap.add_argument("--wave-size", type=int, default=15)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    rows = list(csv.DictReader(open(args.inventory, newline="", encoding="utf-8")))
    for r in rows:
        r["HeatScore"] = score(r)
    fixed = [r for r in rows if (r.get("TargetWave") or "").strip()]
    auto = [r for r in rows if not (r.get("TargetWave") or "").strip()]
    auto.sort(key=lambda r: (r["HeatScore"], r.get("Name") or ""))
    wave, bucket = 1, 0
    for r in auto:
        if bucket >= args.wave_size:
            wave += 1; bucket = 0
        r["TargetWave"] = str(wave); bucket += 1
    out = fixed + auto
    out.sort(key=lambda r: (int(float(r.get("TargetWave") or 99)), -int(r.get("HeatScore") or 0)))
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader(); w.writerows(out)
    print(f"wrote {args.out} ({len(out)} rows)")

if __name__ == "__main__":
    main()
