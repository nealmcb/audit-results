#!/usr/bin/env python3
"""Collect every contest audited after the November 3, 2026 general election into one table.

Purpose (2026-12-03): Neal asked for "the contest names, margins and sample sizes of all the
audited contests you're tracking nationwide". States publish these in different forms: Arlo's
audit report CSV (Georgia, Pennsylvania, and other Arlo states once their reports appear),
ColoradoRLA's contest.csv and results report, and PDFs or web pages that have to be read and
transcribed (with AI assistance). This module parses the machine-readable ones and merges in the
transcribed rows from data/audited-contests-manual.csv, writing data/audited-contests.csv.

Fields (one row per audited contest, per state; see FIELDS):
- selection: how the contest came to be audited: "targeted" (chosen by the state or county),
  "random draw" (chosen at random, e.g. Georgia's extra statewide office or Maryland's contest),
  "statewide target", "county portion (not a contest audit)" (Colorado's county-only target for part
  of a multi-county contest, which does not audit the contest), or as published.
- margin_votes: last winner's votes minus the top loser's, from the reported totals.
- ballots_cast: the audit's universe (Arlo's "Total Ballots Cast"; ColoradoRLA's ballot cards in the
  counties auditing the contest). diluted_margin = margin_votes / ballots_cast.
- sample_size, sample_units: what was drawn (ballot cards, ballots, batches, precincts...);
  ballots_sampled gives ballots in sampled batches for batch audits.
- measured_risk: for risk-limiting audits, the risk the audit reached at its end (added 2026-12-04):
  the last round's p-value in an Arlo report, or for Colorado the Kaplan-Markov risk computed from
  ColoradoRLA's sample and discrepancy counts (rla_sample_size.kaplan_markov_risk). The audit
  stops once this is at or below the risk limit.

Library use:
    from audited_contests import from_arlo_report, from_corla, read_manual, FIELDS
Command line (writes data/audited-contests.csv and prints a summary by state):
    python3 -I scripts/audited_contests.py
"""
import csv
import io
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

from rla_sample_size import kaplan_markov_risk

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "audited-contests.csv"
MANUAL = ROOT / "data" / "audited-contests-manual.csv"

FIELDS = ["state", "jurisdiction", "contest", "selection", "method", "risk_limit", "winners",
          "margin_votes", "ballots_cast", "diluted_margin", "sample_size", "sample_units",
          "ballots_sampled", "rounds", "measured_risk", "outcome", "source", "notes"]

# Machine-readable sources on disk: (state, parser, path relative to ROOT, public URL).
ARLO_REPORTS = [
    ("GA", "evidence/GA/audit_report_November_3_2026_General_Election_2026_11_18T1817Z.csv",
     "https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/"),
    ("PA", "captures/pa-rla-2026-general-report/20261120T184723Z.csv",
     "https://www.pa.gov/content/dam/copapwp-pagov/en/vote/elections/risk-limiting-audit-reports/"
     "2026-general-election/audit-report-november-3-2026-general-election-2026-11-19t1653z.csv"),
    ("TX", "evidence/TX/audit-report-Texas-November-3-2026-General-Election-2026-11-20T1544Z.csv",
     "https://content.govdelivery.com/attachments/TXSOS/2026/11/20/file_atta"
     "chments/3866638/audit-report-Texas-November-3-2026-General-Election-2026-11-20T1544Z.xlsx"),
]
CO_CONTESTS_BY_COUNTY = "captures/co-rla-2026-general-contests-by-county/20261116T224729Z.csv"
CORLA = ("CO", "captures/co-rla-2026-general-round2-contest/20261118T224803Z.csv",
         "captures/co-rla-2026-general-round2-resultsreport/20261119T184745Z.xlsx",
         "https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round2/")


# ---------------------------------------------------------------- Arlo audit report CSV

def arlo_sections(path):
    """The report's '######## NAME ########' sections, each as a list of dict rows."""
    sections, name, header = {}, None, None
    for row in csv.reader(open(path, newline="", encoding="utf-8-sig")):
        row = [c for c in row]
        while row and row[-1] == "":
            row.pop()
        if row and row[0].startswith("########"):
            name, header = row[0].strip("# ").strip(), None
            sections[name] = []
        elif not row:
            continue
        elif header is None:
            header = row
        elif name:
            sections[name].append(dict(zip(header, row)))
    return sections


def parse_totals(text):
    """'A (Rep): 12; B (Dem): 34' -> [('A (Rep)', 12), ('B (Dem)', 34)]."""
    out = []
    for part in text.split("; "):
        if ": " in part:
            name, v = part.rsplit(": ", 1)
            out.append((name, int(v)))
    return out


def percent(value):
    """Arlo writes the risk limit as "10%"; a report resaved in Excel has 0.1 instead."""
    try:
        x = float(value)
    except ValueError:
        return value
    return f"{x:.0%}" if x < 1 else f"{x:g}%"


def margin(totals, winners):
    """Last winner's votes minus the top loser's (None if there is no loser)."""
    votes = sorted((v for _, v in totals), reverse=True)
    return votes[winners - 1] - votes[winners] if len(votes) > winners else None


def from_arlo_report(path, state, source):
    """One row per contest in an Arlo batch- or ballot-comparison audit report."""
    s = arlo_sections(path)
    settings = s.get("AUDIT SETTINGS", [{}])[0]
    method = {"BATCH_COMPARISON": "batch comparison", "BALLOT_COMPARISON": "ballot comparison",
              "BALLOT_POLLING": "ballot polling"}.get(settings.get("Audit Type"), settings.get("Audit Type", ""))
    units = "batches" if method == "batch comparison" else "ballots"
    rounds = {}
    for r in s.get("ROUNDS", []):
        rounds.setdefault(r["Contest Name"], []).append(r)
    contests = s.get("CONTESTS", [])
    biggest = max((int(c["Total Ballots Cast"]) for c in contests), default=0)
    rows = []
    for c in contests:
        name, winners = c["Contest Name"], int(c["Number of Winners"])
        totals = parse_totals(c["Vote Totals"])
        m, cast = margin(totals, winners), int(c["Total Ballots Cast"])
        rr = rounds.get(name, [])
        last = rr[-1] if rr else {}
        rows.append({
            "state": state, "jurisdiction": "statewide" if cast >= 0.9 * biggest else "district", "contest": name,
            "selection": "targeted" if c.get("Targeted?") == "Targeted" else c.get("Targeted?", "").lower(),
            "method": method, "risk_limit": percent(settings.get("Risk Limit", "")),
            "winners": "; ".join(n for n, _ in sorted(totals, key=lambda t: -t[1])[:winners]),
            "margin_votes": m, "ballots_cast": cast,
            "diluted_margin": f"{m / cast:.4f}" if m is not None and cast else "",
            "sample_size": sum(int(r["Batches Sampled"] or r["Sample Size"] or 0) for r in rr) if units == "batches"
            else sum(int(r["Sample Size"] or 0) for r in rr),
            "sample_units": units,
            "ballots_sampled": sum(int(r["Ballots Sampled"] or 0) for r in rr) if units == "batches" else "",
            "rounds": len(rr),
            "measured_risk": f"{float(last['P-Value']):.4f}" if last.get("P-Value") else "",
            "outcome": ("risk limit met" if last.get("Risk Limit Met?") == "Yes" else "in progress")
            + (f" (p = {float(last['P-Value']):.3f})" if last.get("P-Value") else "") if rr else "not audited",
            "source": source, "notes": "",
        })
    if "SAMPLED BALLOTS" in s and len(rows) == 1:
        missing = arlo_sampled_ballots(path)[0].get("NOT_FOUND", 0)
        if missing:
            rows[0]["outcome"] += (f"; {missing} sampled ballots not found"
                                   + (", counted for the loser" if method == "ballot polling" else ""))
    return rows


def arlo_sampled_ballots(path):
    """Tally the SAMPLED BALLOTS section of an Arlo ballot-polling or ballot-comparison report.

    Added 2026-12-04 to document Texas's sample: ballots not found, sheets without the contest,
    blanks and the audit boards' comments. Returns (counts, exceptions): counts maps each audit
    result (comment stripped) to its number of draws, a ballot drawn twice counting twice;
    exceptions lists every sampled ballot that wasn't audited or carries a comment, as
    (jurisdiction, batch, position, status, result, comment).
    """
    counts, exceptions = {}, []
    for r in arlo_sections(path).get("SAMPLED BALLOTS", []):
        result_key = next((k for k in r if k.startswith("Audit Result")), None)
        ticket_key = next((k for k in r if k.startswith("Ticket Numbers")), None)
        draws = r[ticket_key].count(",") + 1 if ticket_key and r[ticket_key] else 1
        result, _, comment = (r.get(result_key) or "").partition("; COMMENT: ")
        status = r.get("Audited?", "")
        key = result or status
        counts[key] = counts.get(key, 0) + draws
        if status != "AUDITED" or comment:
            exceptions.append((r.get("Jurisdiction Name", ""), r.get("Batch Name", ""),
                               r.get("Ballot Position", ""), status, result, comment))
    return counts, exceptions


# ---------------------------------------------------------------- minimal xlsx reader

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
      "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
      "rel": "http://schemas.openxmlformats.org/package/2006/relationships"}


def read_xlsx(path):
    """{sheet name: [row values]} using only the standard library (no openpyxl here)."""
    z = zipfile.ZipFile(path)
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", NS):
            shared.append("".join(t.text or "" for t in si.iter(f"{{{NS['m']}}}t")))
    rels = {r.get("Id"): r.get("Target") for r in
            ET.fromstring(z.read("xl/_rels/workbook.xml.rels")).findall("rel:Relationship", NS)}
    out = {}
    for sh in ET.fromstring(z.read("xl/workbook.xml")).find("m:sheets", NS):
        target = rels[sh.get(f"{{{NS['r']}}}id")].lstrip("/")
        target = target if target.startswith("xl/") else "xl/" + target
        rows = []
        for row in ET.fromstring(z.read(target)).iter(f"{{{NS['m']}}}row"):
            vals = []
            for c in row.findall("m:c", NS):
                v = c.find("m:v", NS)
                t = c.get("t")
                if t == "s" and v is not None:
                    vals.append(shared[int(v.text)])
                elif t == "inlineStr":
                    vals.append("".join(x.text or "" for x in c.iter(f"{{{NS['m']}}}t")))
                else:
                    vals.append(v.text if v is not None else "")
            rows.append(vals)
        out[sh.get("name")] = rows
    return out


# ---------------------------------------------------------------- ColoradoRLA

def corla_final_samples(results_xlsx):
    """{contest name: ballot cards audited} from a ColoradoRLA results report (one sheet per contest)."""
    book = read_xlsx(results_xlsx)
    names = {r[1]: r[0] for r in book.get("Contests to Sheets", [])[2:] if len(r) > 1}
    out = {}
    for sheet, rows in book.items():
        if sheet in names:
            data = [r for r in rows[2:] if len(r) > 1 and r[0] not in ("", "No Data", "End of worksheet")]
            out[names[sheet]] = len(data)
    return out


def corla_counties(contests_by_county_csv):
    """{contest name: [counties]} from ColoradoRLA's contests-by-county file."""
    out = {}
    for r in csv.DictReader(open(contests_by_county_csv, newline="", encoding="utf-8-sig")):
        out.setdefault(r["contest_name"], []).append(r["county_name"])
    return out


# A county's share of a multi-county contest, targeted as if it were a contest of its own. Its sample
# is sized on the county's margin alone, so it doesn't audit the contest (wording from the corla
# analysis, 2026-12-04).
PORTION = "county portion (not a contest audit)"
PORTION_OUTCOME = "county's cards compared; contest not risk-limited"


def from_corla(contest_csv, results_xlsx, state, source, contests_by_county_csv=None):
    """Targeted contests from ColoradoRLA's contest.csv, with final sample counts if available.

    A "county portion" is a county's own audit of its part of a contest that spans counties, named
    "<County> - <contest>" (e.g. "Baca - Colorado Supreme Court Justice - Hood"); it is not an
    audit of the whole contest.
    """
    finals = corla_final_samples(results_xlsx) if results_xlsx else {}
    counties = corla_counties(contests_by_county_csv) if contests_by_county_csv else {}
    county_names = {c for cs in counties.values() for c in cs}
    rows = []
    for r in csv.DictReader(open(contest_csv, newline="", encoding="utf-8-sig")):
        reason = r["audit_reason"]
        if reason not in ("state_wide_contest", "county_wide_contest"):
            continue
        name = r["contest_name"]
        prefix = name.split(" - ")[0]
        portion = reason == "county_wide_contest" and prefix in county_names
        cs = counties.get(name, [])
        if reason == "state_wide_contest":
            where = "statewide"
        elif portion:
            where = prefix
        else:
            where = "; ".join(cs) if cs else ""
        m, cast = int(r["min_margin"]), int(r["ballot_card_count"])
        n = finals.get(name, int(r["audited_sample_count"]))
        # Measured risk from the contest file's own counts; for a contest still in progress in that
        # snapshot, the final sample from the results report with the snapshot's discrepancies.
        c = {k: int(r[f"{k}_count"]) for k in ("one_vote_over", "two_vote_over", "one_vote_under", "two_vote_under")}
        n_risk = int(r["audited_sample_count"]) if r["random_audit_status"] == "risk_limit_achieved" else n
        risk = kaplan_markov_risk(m, cast, n_risk, c["one_vote_over"], c["two_vote_over"],
                                  c["one_vote_under"], c["two_vote_under"], float(r["gamma"]))
        status = r["random_audit_status"]
        if status != "risk_limit_achieved" and name in finals:
            status = "risk_limit_achieved in round 2"
        rows.append({
            "state": state, "jurisdiction": where, "contest": name,
            "selection": PORTION if portion else "statewide target" if reason == "state_wide_contest" else "targeted",
            "method": "ballot comparison", "risk_limit": f"{float(r['risk_limit']):.0%}",
            "winners": r["winners"].strip('"'), "margin_votes": m, "ballots_cast": cast,
            "diluted_margin": f"{m / cast:.4f}" if cast else "",
            "sample_size": n, "sample_units": "ballot cards", "ballots_sampled": "",
            "rounds": "", "measured_risk": "" if portion else f"{risk:.4f}",
            "outcome": PORTION_OUTCOME if portion else status.replace("risk_limit_achieved", "risk limit met").replace("_", " "),
            "source": source,
            "notes": f"county-portion risk {risk:.4f} (for the county's own leading choice, not the contest's outcome)" if portion else "",
        })
    return rows


# ---------------------------------------------------------------- hand-entered rows

def read_manual(path=MANUAL):
    """Rows typed in from PDFs and pages; each must name its source."""
    if not path.exists():
        return []
    return [r for r in csv.DictReader(open(path, newline="", encoding="utf-8")) if r.get("state")]


def collect():
    rows = []
    for state, rel, url in ARLO_REPORTS:
        rows += from_arlo_report(ROOT / rel, state, url)
    st, contest_csv, results, url = CORLA
    rows += from_corla(ROOT / contest_csv, ROOT / results, st, url, ROOT / CO_CONTESTS_BY_COUNTY)
    rows += read_manual()
    return rows


def write(rows, path=OUT):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def main():
    rows = collect()
    write(rows)
    by = {}
    for r in rows:
        by.setdefault(r["state"], []).append(r)
    for st, rr in sorted(by.items()):
        print(f"{st}: {len(rr)} contests")
    print(f"wrote {OUT.relative_to(ROOT)}: {len(rows)} rows")


if __name__ == "__main__":
    sys.exit(main())
