#!/usr/bin/env python3
"""Fetch and summarize Maryland's automated ballot-image tabulation audit (ClearAudit) threshold reports.

Written 2026-12-16 for the November 3, 2026 general election. Maryland's State Board contracts
Clear Ballot to re-tabulate every ballot image and compare its counts with the voting system's.
For each county the Board posts an "Audit Threshold Report" (Contest Vote Discrepancy Threshold
Report, write-ins eliminated) listing every contest with the sum of absolute vote differences, the
votes cast, and their ratio; 0.5% or more triggers further review. This downloads the Phase 2
(all ballots) report for all 24 jurisdictions into a folder and summarizes them.

Usage:
  scripts/md_clearaudit.py OUT_DIR [--phase Phase_2] [--election 2026g]

Library use: fetch(out_dir, phase, election) -> [paths]; parse(path) -> [row dicts];
summarize(rows) -> dict.
"""
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://elections.maryland.gov/voting_system/documents/GG26 Reports/{phase}/ATR without write-ins-{county}.pdf"
COUNTIES = ["md_01_allegany", "md_02_annearundel", "md_03_baltimorecity", "md_04_baltimore",
            "md_05_calvert", "md_06_caroline", "md_07_carroll", "md_08_cecil", "md_09_charles",
            "md_10_dorchester", "md_11_frederick", "md_12_garrett", "md_13_harford", "md_14_howard",
            "md_15_kent", "md_16_montgomery", "md_17_princegeorges", "md_18_queenannes",
            "md_19_stmarys", "md_20_somerset", "md_21_talbot", "md_22_washington", "md_23_wicomico",
            "md_24_worcester"]
ROW = re.compile(r"^\s*(\d+)\s+(.+?)\s{2,}([\d,]+)\s+([\d,]+)\s+([\d.]+)%\s*$")


def url(county, phase, election):
    return urllib.parse.quote(BASE.format(phase=phase, county=f"{county}_{election}"), safe=":/")


def fetch(out_dir, phase="Phase_2", election="2026g"):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    paths = []
    for c in COUNTIES:
        p = out / f"ATR-{phase}-{c}_{election}.pdf"
        req = urllib.request.Request(url(c, phase, election), headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        if not data.startswith(b"%PDF"):
            raise SystemExit(f"{c}: not a PDF")
        p.write_bytes(data)
        paths.append(p)
    return paths


def parse(path):
    text = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True,
                          text=True, check=True).stdout
    county = Path(path).stem.split("-", 2)[-1]
    rows = []
    for line in text.splitlines():
        m = ROW.match(line)
        if m:
            rows.append({"county": county, "contest": m.group(2).strip(),
                         "differences": int(m.group(3).replace(",", "")),
                         "votes": int(m.group(4).replace(",", "")),
                         "ratio_pct": float(m.group(5))})
    return rows


def summarize(rows):
    over = [r for r in rows if r["ratio_pct"] >= 0.5]
    top = sorted(rows, key=lambda r: -r["ratio_pct"])[:10]
    return {"counties": len({r["county"] for r in rows}), "contest_rows": len(rows),
            "distinct_contests": len({r["contest"] for r in rows}),
            "differences": sum(r["differences"] for r in rows),
            "votes": sum(r["votes"] for r in rows), "over_threshold": over, "top": top}


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    phase = argv[argv.index("--phase") + 1] if "--phase" in argv else "Phase_2"
    election = argv[argv.index("--election") + 1] if "--election" in argv else "2026g"
    paths = fetch(argv[0], phase, election)
    rows = [r for p in paths for r in parse(p)]
    s = summarize(rows)
    print(f"{s['counties']} counties, {s['contest_rows']} county-contest rows, "
          f"{s['distinct_contests']} distinct contest names")
    print(f"vote differences {s['differences']:,} in {s['votes']:,} votes "
          f"({100 * s['differences'] / s['votes']:.4f}%)")
    print(f"at or over the 0.5% review threshold: {len(s['over_threshold'])}")
    for r in s["over_threshold"]:
        print("  OVER", r)
    print("highest ratios:")
    for r in s["top"]:
        print(f"  {r['ratio_pct']:.3f}%  {r['differences']:>4} / {r['votes']:>8,}  {r['county']}  {r['contest']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
