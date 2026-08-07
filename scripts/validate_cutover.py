#!/usr/bin/env python3
"""Validate host:ports and optional HTTP after cutover."""
from __future__ import annotations
import argparse, json, socket, sys, urllib.request

def tcp(host, port, timeout=3.0):
    try:
        with socket.create_connection((host, int(port)), timeout=timeout):
            return True, "ok"
    except Exception as e:
        return False, str(e)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True)
    args = ap.parse_args()
    plan = json.load(open(args.plan))
    failed = 0
    for item in plan:
        name = item.get("name", item.get("host"))
        host = item["host"]
        for port in item.get("ports", []):
            ok, msg = tcp(host, port)
            print(("PASS" if ok else "FAIL"), name, f"tcp/{port}", msg)
            failed += 0 if ok else 1
        if item.get("http"):
            try:
                with urllib.request.urlopen(item["http"], timeout=5) as r:
                    print("PASS", name, "http", r.status)
            except Exception as e:
                print("FAIL", name, "http", e); failed += 1
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
