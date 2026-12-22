#!/usr/bin/env python3
"""Fetch California's county 1% manual tally reports for an election from the Secretary of State,
with SHA-256 hashes, and summarize what each report's text says.

Written 2026-12-22 to add California to audit-results. Under Elections Code § 15360 every county
hand-tallies the ballots of 1% of its precincts (or 1% of precincts plus 1% of vote-by-mail
batches), chosen at random, plus one more precinct or batch for each contest not already covered,
so every contest on the ballot is hand-counted somewhere. Each county reports the results, any
discrepancies and how each was resolved; the Secretary of State links the reports from
https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally/<election>.

Usage:
  ca_manual_tally.py fetch OUT_DIR [--election 2026-november-general-election]
  ca_manual_tally.py summarize OUT_DIR      # pages, text layer, discrepancy sentences per county
  ca_manual_tally.py contests [--election 2026-general]
      # count the state and federal contests in the Secretary of State's Statement of Vote, and the
      # county pieces of them (each county's 1% tally covers its own part of every contest)
"""
import argparse
import hashlib
import html
import pathlib
import re
import subprocess
import urllib.request
import io
import xml.etree.ElementTree as ET
import zipfile

BASE = "https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally/"
UA = {"User-Agent": "Mozilla/5.0"}
COUNTIES = """Alameda Alpine Amador Butte Calaveras Colusa Contra_Costa Del_Norte El_Dorado Fresno Glenn
Humboldt Imperial Inyo Kern Kings Lake Lassen Los_Angeles Madera Marin Mariposa Mendocino Merced
Modoc Mono Monterey Napa Nevada Orange Placer Plumas Riverside Sacramento San_Benito San_Bernardino
San_Diego San_Francisco San_Joaquin San_Luis_Obispo San_Mateo Santa_Barbara Santa_Clara Santa_Cruz
Shasta Sierra Siskiyou Solano Sonoma Stanislaus Sutter Tehama Trinity Tulare Tuolumne Ventura Yolo
Yuba""".split()


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()


def report_links(election):
    """[(county, pdf url)] linked from the Secretary of State's page for the election."""
    page = get(BASE + election).decode("utf-8", "replace")
    out = []
    for href, text in re.findall(r'<a[^>]+href="([^"]+\.pdf)"[^>]*>(.*?)</a>', page, re.S):
        name = " ".join(html.unescape(re.sub(r"<[^>]+>", "", text)).replace("(PDF)", "").split())
        if "/manual-tally/" in href and name:
            out.append((name, href))
    return out


def fetch(out_dir, election):
    out_dir.mkdir(parents=True, exist_ok=True)
    links = report_links(election)
    sums = []
    for name, url in links:
        f = out_dir / url.rsplit("/", 1)[1]
        body = get(url)
        if not body.startswith(b"%PDF"):
            print(f"not a PDF, skipped: {url}")
            continue
        f.write_bytes(body)
        sums.append(f"{hashlib.sha256(body).hexdigest()}  {f.name}")
    (out_dir / "SHA256SUMS").write_text("\n".join(sums) + "\n")
    have = {n.replace(" ", "_") for n, _ in links}
    missing = [c.replace("_", " ") for c in COUNTIES if c not in have]
    print(f"{len(sums)} reports saved in {out_dir}; not posted: {', '.join(missing) or 'none'}")


def summarize(out_dir):
    for f in sorted(out_dir.glob("*.pdf")):
        info = subprocess.run(["pdfinfo", str(f)], capture_output=True, text=True).stdout
        pages = re.search(r"Pages:\s+(\d+)", info)
        text = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True,
                              text=True).stdout
        flat = " ".join(text.split())
        hits = re.findall(r"[^.]{0,120}\b(?:discrepanc\w*|variance\w*|difference\w*)\b[^.]{0,160}\.?",
                          flat, re.I)
        print(f"== {f.stem}: {pages.group(1) if pages else '?'} pages, "
              f"{len(flat.split())} words of text")
        for h in hits[:4]:
            print("   ", h.strip()[:300])


SOV = "https://elections.cdn.sos.ca.gov/statewide-elections/{election}/sov/{name}"
XNS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def xlsx_rows(data):
    """Rows of the first sheet of an .xlsx file, as lists of strings (standard library only)."""
    z = zipfile.ZipFile(io.BytesIO(data))
    shared = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(XNS + "si"):
            shared.append("".join(t.text or "" for t in si.iter(XNS + "t")))
    rows = []
    for r in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(XNS + "row"):
        vals = []
        for c in r.iter(XNS + "c"):
            v = c.find(XNS + "v")
            x = v.text if v is not None else ""
            vals.append(shared[int(x)] if c.get("t") == "s" and x else x)
        rows.append(vals)
    return rows


def sov_contests(election):
    """{contest name: set of counties} for the candidate contests and ballot measures in the
    Statement of Vote's CSV exports (state and federal contests only: local contests are reported
    by the counties)."""
    out = {}
    for name, col in (("csv-voter-nominated.xlsx", "Contest Name"),
                      ("csv-ballot-measures.xlsx", "Ballot Measure Name")):
        rows = xlsx_rows(get(SOV.format(election=election, name=name)))
        h = rows[0]
        ci, ki = h.index(col), h.index("County Name")
        for r in rows[1:]:
            if len(r) > max(ci, ki) and r[ci]:
                out.setdefault(r[ci], set()).add(r[ki])
    return out


def contests(election):
    c = sov_contests(election)
    kinds = {}
    for name in c:
        k = re.sub(r"\s*(District|Dist\.?)?\s*\d+$", "", name).strip()
        k = re.sub(r"^Proposition.*", "Proposition", k)
        kinds.setdefault(k, []).append(name)
    pieces = sum(len(v) for v in c.values())
    for k, v in sorted(kinds.items(), key=lambda kv: -len(kv[1])):
        print(f"{len(v):4}  {k}")
    print(f"{len(c):4}  state and federal contests in all; {pieces:,} county pieces of them")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], add_help=False)
    ap.add_argument("-h", "-?", "--help", action="help")
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fetch", add_help=False)
    f.add_argument("-h", "-?", "--help", action="help")
    f.add_argument("out_dir", type=pathlib.Path)
    f.add_argument("--election", default="2026-november-general-election")
    s = sub.add_parser("summarize", add_help=False)
    s.add_argument("-h", "-?", "--help", action="help")
    s.add_argument("out_dir", type=pathlib.Path)
    c = sub.add_parser("contests", add_help=False)
    c.add_argument("-h", "-?", "--help", action="help")
    c.add_argument("--election", default="2026-general")
    a = ap.parse_args()
    if a.cmd == "fetch":
        fetch(a.out_dir, a.election)
    elif a.cmd == "summarize":
        summarize(a.out_dir)
    else:
        contests(a.election)


if __name__ == "__main__":
    main()
