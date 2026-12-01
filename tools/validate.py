#!/usr/bin/env python3
"""Validate fixture records: schema shape + digest format."""
import json, re, sys, pathlib

PHASES = {"ingest","normalize","index","retrieve","rerank","evaluate","archive"}
DIGEST = re.compile(r"^[0-9a-f]{32,64}$")
START = re.compile(r"^[0-9]{4}-[0-9]{2}-[0-9]{2}$")

def check(rec):
    errs = []
    if not re.match(r"^rec-[0-9]{6}$", str(rec.get("record_id",""))): errs.append("record_id")
    if rec.get("phase") not in PHASES: errs.append("phase")
    if not isinstance(rec.get("value"), (int,float)): errs.append("value")
    if not isinstance(rec.get("sample_size"), int) or rec.get("sample_size",0) < 1: errs.append("sample_size")
    if not DIGEST.match(str(rec.get("digest",""))): errs.append("digest")
    w = rec.get("window") or {}
    if not START.match(str(w.get("start",""))): errs.append("window.start")
    if not isinstance(w.get("span_hours"), int): errs.append("window.span_hours")
    return errs

def main(root):
    bad = 0; n = 0
    for p in sorted(pathlib.Path(root).rglob("*.json")):
        n += 1
        try:
            rec = json.loads(p.read_text())
        except Exception as e:
            print(f"INVALID JSON {p}: {e}"); bad += 1; continue
        errs = check(rec)
        if errs:
            print(f"FAIL {p}: {errs}"); bad += 1
    print(f"checked {n} records, {bad} invalid")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "records"))
