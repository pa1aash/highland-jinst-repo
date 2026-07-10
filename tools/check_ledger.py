#!/usr/bin/env python3
"""check_ledger.py -- CI gate for the claims ledger (work order 6.4).

Validates paper/claims_ledger.csv:
  * schema: exactly the 8 required columns, non-empty claim_id / statement / tier;
  * tier vocabulary in {ANCHORED, PREDICTED, QUALITATIVE};
  * every evidence_path token resolves to a file that exists;
  * claim_id uniqueness.
Exits non-zero on any violation (so it can gate `make` / pre-submission).

--scan-tex additionally lists numeric tokens found in paper/sections/*.tex that are
NOT present verbatim in any ledger statement -- an audit aid for "no orphan numbers"
(advisory; matured to a hard gate in Phase 5 once the prose is final).

Usage: python tools/check_ledger.py [--scan-tex]
"""
from __future__ import annotations
import argparse, csv, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "paper", "claims_ledger.csv")
COLS = ["claim_id", "manuscript_location", "statement", "tier", "evidence_path",
        "figure_or_table", "uncertainty", "last_verified_commit"]
TIERS = {"ANCHORED", "PREDICTED", "QUALITATIVE"}


def check() -> list[str]:
    errs: list[str] = []
    if not os.path.exists(LEDGER):
        return [f"ledger not found: {LEDGER}"]
    with open(LEDGER) as f:
        rows = list(csv.DictReader(f))
        if rows and list(rows[0].keys()) != COLS:
            errs.append(f"header mismatch: {list(rows[0].keys())} != {COLS}")
    seen = set()
    for i, r in enumerate(rows, 2):
        cid = (r.get("claim_id") or "").strip()
        if not cid:
            errs.append(f"row {i}: empty claim_id")
        elif cid in seen:
            errs.append(f"row {i}: duplicate claim_id {cid}")
        seen.add(cid)
        if not (r.get("statement") or "").strip():
            errs.append(f"row {i} ({cid}): empty statement")
        if (r.get("tier") or "").strip() not in TIERS:
            errs.append(f"row {i} ({cid}): bad tier {r.get('tier')!r} (need {TIERS})")
        for tok in (r.get("evidence_path") or "").split(";"):
            tok = tok.strip()
            if not tok:
                continue
            # allow globs (e.g. data/runs/*.meta.json) and figure/section anchors
            if any(ch in tok for ch in "*?[") :
                if not glob.glob(os.path.join(ROOT, tok)):
                    errs.append(f"row {i} ({cid}): evidence glob matches nothing: {tok}")
            elif not os.path.exists(os.path.join(ROOT, tok)):
                errs.append(f"row {i} ({cid}): evidence path missing: {tok}")
    return errs


def scan_tex() -> None:
    with open(LEDGER) as f:
        ledger_text = " ".join(r["statement"] for r in csv.DictReader(f))
    num = re.compile(r"(?<![\\A-Za-z])-?\d+\.?\d*")
    for tex in sorted(glob.glob(os.path.join(ROOT, "paper", "sections", "*.tex"))):
        hits = set()
        for ln in open(tex):
            ln = re.sub(r"%.*$", "", ln)                 # strip comments
            for m in num.findall(ln):
                if len(m.lstrip("-").replace(".", "")) >= 2 and m not in ledger_text:
                    hits.add(m)
        if hits:
            print(f"[scan] {os.path.relpath(tex, ROOT)}: numbers not in ledger: "
                  f"{sorted(hits)[:20]}{' ...' if len(hits) > 20 else ''}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scan-tex", action="store_true")
    a = ap.parse_args()
    errs = check()
    for e in errs:
        print("LEDGER FAIL:", e, file=sys.stderr)
    if a.scan_tex:
        scan_tex()
    if errs:
        print(f"\n{len(errs)} ledger error(s).", file=sys.stderr)
        return 1
    print("ledger OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
