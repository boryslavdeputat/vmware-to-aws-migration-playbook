#!/usr/bin/env python3
"""Illustrative monthly cost sketch - NOT a quote. Replace with official calculators."""
from __future__ import annotations
import argparse, csv, math

# rough USD list-ish monthly for planning conversations
AWS_EC2 = {"small": 70, "medium": 140, "large": 280, "xlarge": 560}
AZURE_VM = {"small": 65, "medium": 130, "large": 260, "xlarge": 520}
DISK_GB = 0.08  # gp3-ish / premium mix average placeholder

def size_bucket(vcpu, ram_gb):
    if ram_gb >= 64 or vcpu >= 16: return "xlarge"
    if ram_gb >= 32 or vcpu >= 8: return "large"
    if ram_gb >= 16 or vcpu >= 4: return "medium"
    return "small"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inventory", required=True)
    ap.add_argument("--cloud", choices=["aws", "azure"], required=True)
    args = ap.parse_args()
    table = AWS_EC2 if args.cloud == "aws" else AZURE_VM
    rows = list(csv.DictReader(open(args.inventory, newline="", encoding="utf-8")))
    total = 0.0
    print(f"cloud={args.cloud} (illustrative only)")
    for r in rows:
        vcpu = float(r.get("ProcessorCount") or 2)
        ram = float(r.get("MemoryStartupMB") or 4096) / 1024.0
        # crude disk parse
        disk = 100.0
        for part in (r.get("Disks") or "").split(";"):
            for b in part.split("|"):
                if b.lower().endswith("gb"):
                    try: disk += float(b[:-2])
                    except ValueError: pass
        b = size_bucket(vcpu, ram)
        cost = table[b] + disk * DISK_GB
        total += cost
        print(f"{r.get('Name','?'):20} bucket={b:7} ~${cost:.0f}/mo")
    print(f"TOTAL_SKETCH_USD_PER_MONTH={total:.0f}")
    print("Add network, support, dual-run, backup, observability. Use official calculators.")

if __name__ == "__main__":
    main()
