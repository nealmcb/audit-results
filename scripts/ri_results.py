#!/usr/bin/env python3
"""Rhode Island official election results, and contest margins, from the Board of Elections' results
site (electionresults.ri.gov, run by Enhanced Voting).

Written 2026-12-19 to give the margins of the contests Rhode Island audited after the November 3, 2026
general election (State Question 1 and the Westerly Town Council), as percent and vote count. The
site is a JavaScript app; its public JSON API is at
https://electionresults.ri.gov/results/public/api/elections/<locality>/<election>/ballot-items
where locality is "RhodeIsland" for statewide contests or a town slug such as "westerly-ri".

Margin, for a contest electing N: the votes of the Nth-place option minus those of the (N+1)th
(for a question, Approve minus Reject), as a count and as a percent of all votes in the contest.

Usage:
  ri_results.py PATTERN [--locality RhodeIsland] [--election 2026StatewideGeneralElection]
  ri_results.py "Question 1"
  ri_results.py "Town Council" --locality westerly-ri
"""
import argparse
import json
import re
import urllib.request

API = "https://electionresults.ri.gov/results/public/api/elections"


def en(x):
    """The English text of a name list from the API."""
    if isinstance(x, list):
        return " ".join(n["text"] for n in x if n.get("languageId") == "en")
    return x or ""


def ballot_items(locality, election):
    """All ballot items (contests and questions) for a locality's election, with official status."""
    req = urllib.request.Request(f"{API}/{locality}/{election}/ballot-items",
                                 headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def margin(item):
    """(seats, ranked [(name, votes)], total votes, margin votes, margin percent of total)."""
    m = re.search(r"\d+", en(item.get("voteFor")) or "1")
    seats = int(m.group()) if m else 1
    opts = sorted(((en(o["name"]), o["voteCount"]) for o in item["summaryResults"]["ballotOptions"]),
                  key=lambda t: -t[1])
    total = sum(v for _, v in opts)
    gap = opts[seats - 1][1] - opts[seats][1] if len(opts) > seats else None
    return seats, opts, total, gap, (100 * gap / total if gap is not None and total else None)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], add_help=False)
    ap.add_argument("-h", "-?", "--help", action="help")
    ap.add_argument("pattern", help="case-insensitive regular expression matched against contest names")
    ap.add_argument("--locality", default="RhodeIsland")
    ap.add_argument("--election", default="2026StatewideGeneralElection")
    a = ap.parse_args()
    d = ballot_items(a.locality, a.election)
    items = d["data"] if isinstance(d, dict) else d
    for it in items:
        name = en(it["name"])
        if not re.search(a.pattern, name, re.I):
            continue
        seats, opts, total, gap, pct = margin(it)
        rs = it.get("reportingStatus") or {}
        print(f"{name} ({en(it.get('voteFor'))}; {rs.get('reportingUnits')}/{rs.get('totalUnits')} units"
              f" reporting, as of {rs.get('asOf')})")
        for i, (n, v) in enumerate(opts, 1):
            print(f"  {i:2}. {n}: {v:,}")
        if gap is not None:
            print(f"  margin: {gap:,} votes, {pct:.2f}% of {total:,} votes in the contest")


if __name__ == "__main__":
    main()
