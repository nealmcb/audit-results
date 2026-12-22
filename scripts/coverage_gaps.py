#!/usr/bin/env python3
"""List states that run a post-election audit (by law or practice) but have little or nothing on
the audit-results site: no state note, no 2026 calendar rows, no watched pages, no audited-contest
rows.

Written 2026-12-22 after Nebraska turned out to be missing: its audit is discretionary (no
statute), so no deadline could be computed for the calendar, no page was watched, and its news
("Mandatory Manual Audit") didn't match the "risk-limiting audits" news alert. The list of states
with audits comes from Tom Ryan's auditanation.org data, summarized in
/srv/s/electionaudits/auditanation/races_checked_by_state.md (one "- **XX** (State): program"
line per program). Run it during update sweeps to catch the next Nebraska.

Usage: coverage_gaps.py [--programs PATH]
"""
import argparse
import csv
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROGRAMS = pathlib.Path("/srv/s/electionaudits/auditanation/races_checked_by_state.md")


def audit_states(path):
    """{state code: [program names]} from the auditanation summary (codes like AZ1 -> AZ)."""
    out = {}
    for line in path.read_text().splitlines():
        m = re.match(r"- \*\*([A-Z]{2})\d?\*\* \([^)]+\): (.+?)(?: — |$)", line)
        if m:
            out.setdefault(m.group(1), [])
            if m.group(2) not in out[m.group(1)]:
                out[m.group(1)].append(m.group(2))
    return out


def site_coverage():
    """Per state: calendar rows, watched pages, contest rows, and whether a state note exists."""
    cov = {}

    def bump(st, k):
        cov.setdefault(st, {"calendar": 0, "watched": 0, "contests": 0, "note": False})[k] += 1

    for line in (ROOT / "calendar-source.md").read_text().splitlines():
        m = re.match(r"\|[^|]*\| ([A-Z, ]+) \|", line)
        if m:
            for st in re.findall(r"[A-Z]{2}", m.group(1)):
                bump(st, "calendar")
    for w in json.loads((ROOT / "watchlist.json").read_text()):
        bump(w["state"], "watched")
    for r in csv.DictReader(open(ROOT / "data" / "audited-contests.csv")):
        bump(r["state"], "contests")
    for p in (ROOT / "state-notes").glob("*.md"):
        cov.setdefault(p.stem, {"calendar": 0, "watched": 0, "contests": 0, "note": False})["note"] = True
    return cov


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], add_help=False)
    ap.add_argument("-h", "-?", "--help", action="help")
    ap.add_argument("--programs", type=pathlib.Path, default=PROGRAMS)
    a = ap.parse_args()
    states = audit_states(a.programs)
    cov = site_coverage()
    empty = {"calendar": 0, "watched": 0, "contests": 0, "note": False}
    rows = []
    for st in sorted(states):
        c = cov.get(st, empty)
        score = (c["calendar"] > 0) + (c["watched"] > 0) + (c["contests"] > 0) + c["note"]
        rows.append((score, st, c, states[st]))
    print("score = how many of: calendar rows, watched pages, contest rows, state note")
    for score, st, c, progs in sorted(rows):
        if score >= 3:
            continue
        print(f"{score}  {st}  calendar {c['calendar']:2}  watched {c['watched']}  contests {c['contests']:3}"
              f"  note {'yes' if c['note'] else 'no '}  | {'; '.join(progs)[:90]}")


if __name__ == "__main__":
    main()
