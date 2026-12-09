#!/usr/bin/env python3
"""Summarize Minnesota's post-election review results spreadsheet, by office.

Written 2026-12-09 for the November 3, 2026 general election. The Secretary of State posts
"2026-post-election-review-results.xlsx" on its post-election reviews page: one row per precinct,
office and candidate, with the original (machine) votes, hand-counted votes, unadjusted,
explained and adjusted differences, the explanation, and ACCEPTABLE/UNACCEPTABLE under Minn.
Stat. 206.89. This totals it per office: precincts reviewed, how many had any difference, the
largest adjusted difference, and how many were unacceptable.

Usage:
  scripts/mn_review.py RESULTS.xlsx [--precincts]   # --precincts also lists precincts with differences

Library use: load(path) -> rows (dicts); summarize(rows) -> {office: stats}.
"""
import sys
from collections import defaultdict

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from audited_contests import read_xlsx  # noqa: E402


def load(path):
    sheet = next(iter(read_xlsx(path).values()))
    i = next(k for k, r in enumerate(sheet) if r and r[0] == "Precinct")
    head = sheet[i]
    return [dict(zip(head, r)) for r in sheet[i + 1:] if r and r[0] and r[2]]


def _int(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return 0


def summarize(rows):
    """{office: {'precincts', 'with_difference', 'max_adjusted', 'max_unadjusted',
    'unacceptable', 'differing': [(county, precinct, unadjusted, adjusted, explanation)]}}"""
    per = {}
    for r in rows:  # one row per candidate; precinct totals repeat on each row
        per[(r["Office"], r["County"], r["Precinct"])] = r
    out = defaultdict(lambda: {"precincts": 0, "with_difference": 0, "max_adjusted": 0,
                               "max_unadjusted": 0, "unacceptable": 0, "differing": []})
    for (office, county, precinct), r in per.items():
        s = out[office]
        s["precincts"] += 1
        un, adj = _int(r["Total Unadjusted Difference"]), _int(r["Total Adjusted Difference"])
        if un or adj:
            s["with_difference"] += 1
            s["differing"].append((county, precinct, un, adj, r["Explanation"]))
        s["max_adjusted"] = max(s["max_adjusted"], abs(adj))
        s["max_unadjusted"] = max(s["max_unadjusted"], abs(un))
        s["unacceptable"] += str(r["Acceptable/Unacceptable"]).strip().upper() != "ACCEPTABLE"
    return dict(out)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    summary = summarize(load(argv[0]))
    print("| Office | Precincts | With any difference | Largest unadjusted | Largest adjusted | Unacceptable |")
    print("|---|---|---|---|---|---|")
    for office in sorted(summary):
        s = summary[office]
        print(f"| {office} | {s['precincts']} | {s['with_difference']} | {s['max_unadjusted']} | "
              f"{s['max_adjusted']} | {s['unacceptable']} |")
    if "--precincts" in argv:
        for office in sorted(summary):
            for d in sorted(summary[office]["differing"], key=lambda d: -abs(d[2])):
                print(office, "|", " | ".join(str(x) for x in d))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
