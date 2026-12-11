#!/usr/bin/env python3
"""Strict Default-FAIL Physical Evidence Verifier for AI Coding Agents."""
import json, os, sys

def verify(path="harness/feature_list.json", min_bytes=32):
    if not os.path.exists(path):
        print(f"ERROR: Missing {path}")
        sys.exit(1)
    data = json.load(open(path, "r", encoding="utf-8"))
    failed = []
    for f in data.get("features", []):
        ev = f.get("evidence_path")
        if not f.get("passed") or not ev or not os.path.exists(ev) or os.path.getsize(ev) < min_bytes:
            failed.append(f.get("id", "UNKNOWN"))
    if failed:
        print("BLOCKED — Unverified features:", ", ".join(failed))
        sys.exit(1)
    print(f"OK — All {len(data.get('features', []))} features verified with physical evidence.")

if __name__ == "__main__":
    verify(sys.argv[1] if len(sys.argv) > 1 else "harness/feature_list.json")
