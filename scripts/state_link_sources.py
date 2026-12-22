#!/usr/bin/env python3
"""Collect each state's audit links from two outside lists, and show which ones the audit-results
site doesn't use yet (not watched, not cited in a state note, the calendar, the contest list or
the evidence sources).

Written 2026-12-22, after Nebraska turned out to be missing from the site (see
scripts/coverage_gaps.py). Neal pointed to two lists that link each state's audit laws, rules and
reports:

- Wikipedia's "Table of U.S. audit rules" (section of https://en.wikipedia.org/wiki/Election_audit),
  read through the MediaWiki API: every URL in a state's row (laws, rules, reports, citations).
- VoteWell.net's "Election Audits" list of reports on past audits, a public Google Doc
  (https://docs.google.com/document/d/1so60R0ML3qdfJvX0JwQo72MOxNXa8rs6oQ8QlHIdYkY/), read
  through its HTML export: the links in each paragraph that starts with a state's name.

Links into this site itself (nealmcb.github.io/audit-results) are skipped. A link counts as used if
its address, without scheme, "www." or a trailing slash, appears anywhere in the site's sources.

Usage:
  state_link_sources.py                 # unused links, every state
  state_link_sources.py NE CO           # only these states
  state_link_sources.py --all           # every link, used or not
  state_link_sources.py --tsv FILE      # also write state, source, used, url
"""
import argparse
import html
import json
import pathlib
import re
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = {"User-Agent": "audit-results-coverage-check/1.0 (https://nealmcb.github.io/audit-results/)"}
WP_API = ("https://en.wikipedia.org/w/api.php?action=parse&page=Election_audit&prop=wikitext"
          "&format=json&section=")
VW_DOC = "https://docs.google.com/document/d/1so60R0ML3qdfJvX0JwQo72MOxNXa8rs6oQ8QlHIdYkY/export?format=html"

STATES = {
    "Alabama": "AL", "Alaska": "AK", "Arizona": "AZ", "Arkansas": "AR", "California": "CA",
    "Colorado": "CO", "Connecticut": "CT", "Delaware": "DE", "District of Columbia": "DC",
    "Florida": "FL", "Georgia": "GA", "Hawaii": "HI", "Idaho": "ID", "Illinois": "IL", "Indiana": "IN",
    "Iowa": "IA", "Kansas": "KS", "Kentucky": "KY", "Louisiana": "LA", "Maine": "ME", "Maryland": "MD",
    "Massachusetts": "MA", "Michigan": "MI", "Minnesota": "MN", "Mississippi": "MS", "Missouri": "MO",
    "Montana": "MT", "Nebraska": "NE", "Nevada": "NV", "New Hampshire": "NH", "New Jersey": "NJ",
    "New Mexico": "NM", "New York": "NY", "North Carolina": "NC", "North Dakota": "ND", "Ohio": "OH",
    "Oklahoma": "OK", "Oregon": "OR", "Pennsylvania": "PA", "Rhode Island": "RI",
    "South Carolina": "SC", "South Dakota": "SD", "Tennessee": "TN", "Texas": "TX", "Utah": "UT",
    "Vermont": "VT", "Virginia": "VA", "Washington": "WA", "West Virginia": "WV", "Wisconsin": "WI",
    "Wyoming": "WY",
}
URL_RE = re.compile(r"https?://[^\s|\]}<>\"']+")


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def state_code(text):
    """The code of the state whose name starts text (longest name first: 'West Virginia')."""
    t = text.strip().lower()
    for name in sorted(STATES, key=len, reverse=True):
        if t.startswith(name.lower()):
            return STATES[name]
    return None


def wikipedia_links():
    """{state: [urls]} from the rows of Wikipedia's Table of U.S. audit rules."""
    secs = json.loads(get("https://en.wikipedia.org/w/api.php?action=parse&page=Election_audit"
                          "&prop=sections&format=json"))["parse"]["sections"]
    idx = next(s["index"] for s in secs if s["line"].startswith("Table of U.S. audit rules"))
    wt = json.loads(get(WP_API + idx))["parse"]["wikitext"]["*"]
    out = {}
    for row in wt.split("\n|-")[1:]:
        m = re.search(r'scope\s*=\s*"row"\s*\|\s*\[*([A-Za-z .]+?)(?:\]\]|\||\n|<)', row)
        st = m and state_code(m.group(1))
        if st:
            out.setdefault(st, []).extend(u.rstrip(".,)") for u in URL_RE.findall(row))
    return out


def unwrap(href):
    """Google Docs wraps outside links as https://www.google.com/url?q=TARGET&..."""
    p = urllib.parse.urlparse(href)
    if p.netloc.endswith("google.com") and p.path == "/url":
        return urllib.parse.parse_qs(p.query).get("q", [href])[0]
    return href


def votewell_links():
    """{state: [urls]} from VoteWell's doc: links in paragraphs that start with a state's name.
    A paragraph that doesn't start with a state's name continues the previous state's entry
    (e.g. the 2026 and 2024 lines under a state)."""
    doc = get(VW_DOC)
    out, cur = {}, None
    for para in re.findall(r"<(?:p|li)\b[^>]*>(.*?)</(?:p|li)>", doc, re.S):
        text = html.unescape(re.sub(r"<[^>]+>", "", para)).strip()
        if not text:
            continue
        st = state_code(text)
        if st:
            cur = st
        elif text.startswith(("Please tell", "Current, sortable", "Other")):
            cur = None
        if cur:
            for href in re.findall(r'href="([^"]+)"', para):
                out.setdefault(cur, []).append(unwrap(html.unescape(href)))
    return out


def norm(u):
    u = re.sub(r"^https?://(www\.)?", "", u.strip()).rstrip("/")
    return urllib.parse.unquote(u).lower()


def site_text():
    parts = [(ROOT / f).read_text(errors="replace") for f in
             ("watchlist.json", "calendar-source.md", "evidence/SOURCES.md",
              "data/audited-contests-manual.csv")]
    parts += [p.read_text(errors="replace") for p in (ROOT / "state-notes").glob("*.md")]
    return urllib.parse.unquote("\n".join(parts)).lower().replace("://www.", "://")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], add_help=False)
    ap.add_argument("-h", "-?", "--help", action="help")
    ap.add_argument("states", nargs="*", help="state codes (default: all)")
    ap.add_argument("--all", action="store_true", help="list used links too")
    ap.add_argument("--tsv", type=pathlib.Path, help="write state, source, used, url")
    a = ap.parse_args()
    site = site_text()
    sources = {"wikipedia": wikipedia_links(), "votewell": votewell_links()}
    rows = []
    for src, d in sources.items():
        for st, urls in d.items():
            for u in dict.fromkeys(urls):
                if "nealmcb.github.io/audit-results" in u or "wikipedia.org" in u:
                    continue
                rows.append((st, src, norm(u) in site, u))
    if a.tsv:
        a.tsv.write_text("state\tsource\tused\turl\n" +
                         "".join(f"{s}\t{src}\t{'yes' if used else 'no'}\t{u}\n" for s, src, used, u in sorted(rows)))
    want = {s.upper() for s in a.states}
    for st in sorted({r[0] for r in rows}):
        if want and st not in want:
            continue
        mine = [r for r in rows if r[0] == st and (a.all or not r[2])]
        if not mine:
            continue
        used = sum(1 for r in rows if r[0] == st and r[2])
        total = sum(1 for r in rows if r[0] == st)
        print(f"== {st}: {used} of {total} links used")
        for _, src, u_used, u in sorted(mine, key=lambda r: (r[1], r[3])):
            print(f"   {'used ' if u_used else 'NEW  '} {src:9} {u}")


if __name__ == "__main__":
    main()
