#!/usr/bin/env python3
"""Rhode Island RLA pile tally sheets: combine transcriptions, total them by batch, compare.

Written 2026-12-04 for the November 3, 2026 general election. Rhode Island posted its RLA hand
counts only as scanned, handwritten "Pile Reporting Tally Sheets" (one sheet per pile of about
100 ballot cards, signed by an audit team), with no audit report yet. The sheets were transcribed
by hand (one CSV row per scanned page) into data/ri-2026-*-tally-sheets.csv. This module:

- chooses one sheet per pile: VOID sheets are dropped (their note starts "VOID:"); where a pile
  still has several sheets, the one marked "Recalculation" or "second review" wins, else the
  later page;
- totals each batch's tallies, and compares its card count with the ballot manifest's count.

Usage:
  scripts/ri_tally.py combine OUT.csv IN1.csv [IN2.csv ...]   # concatenate page transcriptions
  scripts/ri_tally.py compare TALLIES.csv MANIFEST.csv [--markdown]

Library use: load_rows(), chosen_sheets(rows), batch_totals(rows), compare(rows, manifest).
"""
import csv
import re
import sys
from collections import defaultdict

REVIEW = re.compile(r"recalculation|second review", re.I)


def norm_batch(name):
    """'Warwick 3521-1' and the manifest's 'Warwick 3521 - 1' compare equal."""
    return re.sub(r"\s*-\s*", "-", name.strip()).lower()


def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def is_void(row):
    return row.get("note", "").lstrip().upper().startswith("VOID")


def chosen_sheets(rows):
    """One sheet per (batch, pile); returns (chosen, superseded) lists of rows."""
    piles = defaultdict(list)
    for r in rows:
        if r.get("batch_name") and not is_void(r):
            piles[(norm_batch(r["batch_name"]), r["pile"])].append(r)
    chosen, superseded = [], []
    for key, sheets in piles.items():
        sheets.sort(key=lambda r: (bool(REVIEW.search(r.get("note", ""))), r["page"]))
        chosen.append(sheets[-1])
        superseded.extend(sheets[:-1])
    return chosen, superseded


def tally_columns(rows):
    skip = {"page", "batch_name", "pile", "audit_team", "total", "crossed_out", "confidence",
            "note"}
    return [c for c in rows[0].keys() if c not in skip]


def batch_totals(rows):
    """{batch_key: {'name', 'piles', 'total', <tally columns>...}} over the chosen sheets."""
    chosen, _ = chosen_sheets(rows)
    cols = tally_columns(rows)
    out = {}
    for r in sorted(chosen, key=lambda r: r["page"]):
        k = norm_batch(r["batch_name"])
        b = out.setdefault(k, {"name": r["batch_name"], "piles": 0, "total": 0,
                               "low_confidence": 0, **{c: 0 for c in cols}})
        b["piles"] += 1
        b["total"] += int(r["total"] or 0)
        b["low_confidence"] += r.get("confidence", "").startswith("low")
        for c in cols:
            b[c] += int(r[c] or 0)
    return out


def compare(rows, manifest_path):
    manifest = {norm_batch(r["Batch Name"]): int(r["Number of Ballots"])
                for r in load_rows(manifest_path)}
    result = []
    for k, b in batch_totals(rows).items():
        m = manifest.get(k)
        result.append({**b, "manifest": m, "diff": None if m is None else b["total"] - m})
    return result


def main(argv):
    if len(argv) >= 3 and argv[0] == "combine":
        rows = [r for p in argv[2:] for r in load_rows(p)]
        rows.sort(key=lambda r: r["page"])
        with open(argv[1], "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
        print(f"{len(rows)} rows -> {argv[1]}")
    elif len(argv) >= 3 and argv[0] == "compare":
        rows = load_rows(argv[1])
        res = compare(rows, argv[2])
        cols = tally_columns(rows)
        head = ["Batch", "Piles", *cols, "Cards tallied", "Manifest", "Difference", "Low conf."]
        print("| " + " | ".join(head) + " |\n|" + "---|" * len(head))
        for b in res:
            print("| " + " | ".join(str(x) for x in [
                b["name"], b["piles"], *[b[c] for c in cols], b["total"], b["manifest"],
                b["diff"], b["low_confidence"]]) + " |")
        _, sup = chosen_sheets(rows)
        if sup:
            print("\nSuperseded sheets (not counted): pages "
                  + ", ".join(sorted(r["page"] for r in sup)))
    else:
        print(__doc__)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
