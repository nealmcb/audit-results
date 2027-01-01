#!/usr/bin/env python3
"""Build the audit-results GitHub Pages site from its sources.

Purpose (2026-11-10): the site tracks post-election audits of the November 3, 2026 US general
election. Three pages are generated so they never drift from their data:

- calendar.md, from calendar-source.md (the hand-maintained master calendar), with front matter
- states/<XX>.md, one page per state: any hand-written notes from state-notes/<XX>.md, its
  calendar rows, and its watched pages and their captures
- news.md, from news/news.jsonl (see scripts/news.py)
- contests.md and data/audited-contests.csv, every audited contest with its margin and sample
  size, from the states' audit reports and data/audited-contests-manual.csv (see
  scripts/audited_contests.py)
- captures.md, from watchlist.json and captures/log.jsonl: for every watched page, the first and
  latest fetch, each change with its UTC time and sha256, and whether it is blocked to scripts

Run from the repo root after editing calendar-source.md or after a capture round:
    python3 -I scripts/build_site.py
"""
import collections
import csv
import datetime
import html
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eventtime import add_utc  # noqa: E402

ROOT = pathlib.Path(".")
STATES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California",
    "CO": "Colorado", "CT": "Connecticut", "DE": "Delaware", "DC": "District of Columbia",
    "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho", "IL": "Illinois",
    "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
    "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York",
    "NC": "North Carolina", "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon",
    "PA": "Pennsylvania", "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota",
    "TN": "Tennessee", "TX": "Texas", "UT": "Utah", "VT": "Vermont", "VA": "Virginia",
    "WA": "Washington", "WV": "West Virginia", "WI": "Wisconsin", "WY": "Wyoming",
}


def front(title):
    if ": " in title:   # YAML needs quotes around a value that contains a colon
        title = f'"{title}"'
    return f"---\nlayout: default\ntitle: {title}\n---\n\n"


def calendar_rows(text):
    """Yield (section, cells) for every table row whose State cell names known states."""
    section = ""
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        if not line.startswith("|") or set(line) <= set("|- "):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and any(code in STATES for code in re.split(r"[ ,]+", cells[1])):
            yield section, cells


def with_utc(cells):
    """The row's event text with UTC times added (see eventtime.py)."""
    return add_utc(cells[2], cells[0], cells[1]) if len(cells) > 2 else ""


def calendar_md(src):
    """Render calendar-source.md for the site, readable on phones.

    The "Main audit period" table becomes a list grouped by date (what a phone visitor most needs); the
    other, longer tables stay tables, wrapped in a box that scrolls sideways on narrow screens
    instead of squeezing every column (see .table-scroll in _includes/header.html).
    """
    out, block, section = [], [], ""

    def flush():
        if not block:
            return
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in block]
        body = [r for r in rows[2:]]
        if section.startswith(("Watch now", "Main audit period")):
            last = None
            for c in body:
                if c[0] != last:
                    out.append(f"\n### {c[0]}\n" if last is not None else f"### {c[0]}\n")
                    last = c[0]
                ev = linkify(with_utc(c)).rstrip()
                ev += "" if ev.endswith((".", "?", "!")) else "."
                basis = f" · _{c[3]}_." if len(c) > 3 and c[3] else ""
                more = f" {linkify(c[4])}" if len(c) > 4 and c[4] else ""
                out.append(f"- **{c[1]}**: {ev}{basis}{more}")
            out.append("")
        else:
            out.append('<div class="table-scroll" markdown="1">\n')
            out.extend(block[:2])
            # bare URLs (the Source column) become short links named for their site, so a long
            # URL doesn't force the table wider than the page
            out.extend(re.sub(r"(?<![(<])\bhttps?://([^/\s|]+)[^\s|]*",
                              lambda m: f"[{m.group(1).removeprefix('www.')}]({m.group(0)})", utc_line(l))
                       for l in block[2:])
            out.append("\n</div>\n")
        block.clear()

    for line in src.splitlines():
        if line.startswith("|"):
            block.append(line)
            continue
        flush()
        if line.startswith("## "):
            section = line[3:].strip()
        out.append(line)
    flush()
    return "\n".join(out) + "\n"


def load_log():
    log = ROOT / "captures" / "log.jsonl"
    rows = [json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
    by = collections.defaultdict(list)
    for r in rows:
        by[r["slug"]].append(r)
    return by


def fetch_status(rs):
    """One stable line about a page's fetches: it changes only when the page starts or stops
    refusing us, not on every round (the full history is in captures/log.jsonl).

    A fetch counts as refused if it was blocked, or if it returned the same text as a saved copy
    that was later deleted as a bot-challenge page (older log entries recorded those as HTTP 200)."""
    # older entries have only the raw sha256, newer ones also the text hash: match on either
    challenge = {h for r in rs if r.get("file") and not (ROOT / r["file"]).exists()
                 for h in (r.get("text_sha256"), r.get("sha256")) if h}
    refused = lambda r: r.get("text_sha256") in challenge or r.get("sha256") in challenge
    # 304 Not Modified answers our conditional request: a successful fetch of an unchanged page
    ok = [r for r in rs if r.get("status") and (200 <= r["status"] < 300 or r["status"] == 304)
          and not r.get("blocked") and not refused(r)]
    if not ok:
        codes = sorted({str(r.get("status") or r.get("error") or "no response") for r in rs
                        if not refused(r)})
        how = f"HTTP {', '.join(codes)}" if codes else "a bot-challenge page"
        if codes and any(refused(r) for r in rs):
            how += " or a bot-challenge page"
        return (f"Watched since {rs[0]['time']}. The site has turned away every automatic fetch "
                f"({plain_refusal(how)}), so copies have to be saved by a person in a web browser; "
                "see [Pages that turn away automatic capture](access.md).")
    last = rs[-1]
    if last is not ok[-1]:
        return (f"Watched since {rs[0]['time']}; fetched successfully until {ok[-1]['time']}, "
                f"turned away since ({plain_refusal('HTTP ' + str(last.get('status') or last.get('error')))}); "
                "see [Pages that turn away automatic capture](access.md).")
    return f"Watched since {rs[0]['time']}."


def plain_refusal(how):
    """'HTTP 403' -> 'HTTP 403, "Forbidden"', so the code means something to non-technical readers."""
    return (how.replace("HTTP 403", 'HTTP 403, "Forbidden"')
               .replace("a bot-challenge page", 'a "verify you are human" page instead of the content'))


def access_rows(watch, by):
    """One row per watched page that has turned away our capture program at least once."""
    svc = json.loads((ROOT / "data" / "blocked-services.json").read_text())
    rows = []
    for w in watch:
        rs = by.get(w["slug"], [])
        auto = [r for r in rs if not r.get("via")]
        # turned away: blocked or refused (403, 429); or, for a page that never once answered
        # usably, redirects that never end (Sucuri's 307s). Network errors and 404s don't count.
        good = lambda r: r.get("status") and (200 <= r["status"] < 300 or r["status"] == 304)
        never_ok = not any(good(r) for r in auto)
        turned = [r for r in auto if r.get("blocked") or r.get("status") in (403, 429)
                  or (never_ok and r.get("status") == 307)]
        if not turned:
            continue
        codes = sorted({str(r.get("status")) for r in turned})
        what = ('"verify you are human" page' if codes == ["200"]
                else ", ".join('403 "Forbidden"' if c == "403" else "endless redirects (HTTP 307)"
                               if c == "307" else f"HTTP {c}" for c in codes))
        hand = sum(1 for r in rs if r.get("via"))
        rows.append({"state": w["state"], "url": w["url"], "why": w["why"], "slug": w["slug"],
                     "service": svc["services"].get(w["slug"], "not identified"), "what": what,
                     "turned": len(turned), "auto": len(auto), "hand": hand,
                     "first": datetime.date.fromisoformat(turned[0]["time"][:10]).strftime("%b %-d"), "last_ok": next((r["time"][:10] for r in reversed(auto)
                                                                       if not r.get("blocked") and r.get("status")), "")})
    return rows, sorted(svc.get("other_pages", []), key=lambda o: (o["state"], o["url"]))


# Dated findings for the Access page (checked 2026-12-31); sources are linked in the text.
ACCESS_CASE = """## What it costs: one example from Texas

Texas counties must hand count a sample of ballots after the election and post the results. By December
31 we had found sixteen counties' reports for November 3 (see [Texas](states/TX.md)). We tested the
sixteen links that day with a simple script:

- **Twelve counties sent the file**: Bexar, Concho, Dallas, Denton, El Paso, Harris, Kendall, Lubbock,
  Montgomery, Tarrant, Travis and Walker. Harris and Travis use Cloudflare, so a site can have that
  protection and still serve its audit reports to everyone.
- **Four refused it**: Brazos, Hays, Johnson and Williamson. Their web sites refused it on other
  pages we tried too, so a script could not even find out that a report had been posted.

For those four, an AI assistant working in a real browser found the pages and saved three files, and
then its downloads stopped working. A volunteer had to fetch the rest by hand.

How a report is posted matters too. Tarrant County's is a single 495 MB PDF. Its first 25 pages are the
certification, in searchable text; the other 918 are scanned images with no text. Posting the
certification as its own small file, next to the scans, would help anyone on a phone or a slow connection,
and searchable text helps people who use screen readers.

## Post it once, and nobody has to ask

Running an audit is careful work, and the people who do it deserve credit for it. They get less than they
should when the results are hard to find. Every extra step means fewer people see the work, and
people who came to check, and perhaps to say thank you, leave frustrated instead. That does nothing for
confidence, trust or appreciation, on either side.

When election offices describe what makes this hard, they often point to outsiders: AI, bots, or people
who send request after request for records. Those burdens are real, but putting the records on the web is often part of
the cure.

### Records requests

Election offices have been flooded with public records requests since 2020, some of them copied from a
template and some apparently meant to disrupt. Others come from people who simply could not find a
record online. The U.S. Election Assistance Commission suggests an online "Public Records Reading Room" for
documents people often ask for, and says that by anticipating what the public needs, "election officials
can save valuable time for themselves and their constituents"
([EAC best practices](https://www.eac.gov/sites/default/files/electionofficials/Public_Records_Requests_Best_Practices_508.pdf)).
New Jersey's 2024 law calls for records to be posted on a public web site where feasible, and lets
officials direct requesters there
([CEIR](https://electioninnovation.org/wp-content/uploads/CEIR_Public-Records-Requests-Brief_June-2024.pdf)).

There is room to grow. In a 2024 national survey of local election officials, 83% favored charging extra
fees for unduly burdensome requests, while 48% favored posting commonly requested records online and 39%
were neutral
([Elections & Voting Information Center](https://www.pdx.edu/evic/blog/unduly-burdensome-public-records-requests-and-their-effects-local-election-officials)).
Posting won't stop every request, but an audit report on an open page is one that nobody needs to ask
for, and a link answers the next ten people who do.

### Artificial intelligence

Concern about artificial intelligence is now part of how election offices talk about their web sites. In
October 2026, Georgia's Secretary of State looked into an AI agent run by Anthropic and found that it had
reached only information that was already public. He also said of AI, "that is one of the things that
keeps us up at night"
([Georgia Public Broadcasting](https://www.gpb.org/news/2026/10/27/ai-company-anthropic-only-accessed-free-public-election-info-says-georgia-secretary)).
(This site is built with Claude, which Anthropic makes.)

Protecting voter registration systems and lookup tools from abuse is necessary, and attacks are real: on
Election Day an election office reported a failed attempt to break in to its online services
([Nextgov/FCW](https://www.nextgov.com/cybersecurity/2026/11/election-office-reports-failed-attempts-hack-its-online-services/417021/)).
Audit notices and results are different. They are published so that people will read, copy and check
them, and it does no harm if a program reads them too.

Refusing programs also turns away more than AI: archives, news alerts, researchers, and simple scripts
like ours, which uses no AI to fetch pages. And it can send voters who ask an AI assistant about an
election to older or less reliable sources.

Often nobody at the office chose this. None of the refusals we have seen gives AI as the reason, and
other surveys point to default settings:

- A check of 51 state and DC election sites on November 13, 2026 found that 16 turned away a simple AI
  agent, while only two states' published rules for robots blocked AI assistants in general. The authors
  note that AI services on a security company's approved list may still get through
  ([X1Y1](https://dev.to/x1y1co/can-an-ai-assistant-read-your-election-office-we-checked-all-50-states-dc-and-35-countries-4aa6)).
- A study of state and local .gov sites in October 2026 found 20 election offices whose rules shut out
  ChatGPT's search while letting Google in. Across all the governments it found doing this, about half
  had the identical file, apparently a web platform's default
  ([Josh Blackburn](https://joshblackburn.co/studies/ai-crawler-access/)).

## What election offices can do

- **Ask your web vendor** whether audit, results and public notice pages are behind a bot check, and have
  those pages exempted. Keep the protection on forms, logins and lookup tools.
- **Post audit notices, reports and worksheets as soon as they are final**, without waiting for a request,
  and when a request does bring out a record others may want, post that too.
- **If traffic is the worry, limit the rate** instead of refusing every program, or post the files where
  copying is welcome, such as a public file repository.
- **Post the summary as its own small, searchable file**, with the scans and any spreadsheet alongside.
- **Keep the address of each report stable**, and list all audit reports on one page.
- **Test it**: ask someone outside the office to download the report with a simple script.
"""


def access_md(watch, by):
    """The site-wide page on pages that turn away our automatic capture program."""
    rows, other = access_rows(watch, by)
    always = [r for r in rows if r["turned"] == r["auto"]]
    states = sorted({r["state"] for r in rows} | {o["state"] for o in other})
    services = collections.Counter(r["service"] for r in rows)
    out = [front("Pages that turn away automatic capture") + """<style>
  .wrapper { max-width: min(96vw, 1500px); }
  .access table { width: auto; font-size: 0.9em; }
  .access td, .access th { white-space: nowrap; padding: 3px 8px; }
  .access td:nth-child(2) { white-space: normal; min-width: 22em; }
</style>
""",
           "# Pages that turn away automatic capture\n",
           "This site keeps timestamped copies of the official pages where states and counties post "
           "their audit plans, data and results (see [Captures](captures.md)). A small program, our "
           "*capture script*, visits each watched page every 30 minutes, the way a web browser "
           "would but without a person at the keyboard, and saves a copy whenever the page changes. "
           "Copies made before an audit's random draw matter most: they show what the data being "
           "audited looked like before anyone knew which ballots would be checked.\n",
           "## What we have found\n",
           f"Of the {len(watch)} pages we watch, **{len(rows)} have turned the capture script away** at "
           f"least once, and **{len(always)} turn it away every time**. Counting pages we tried during "
           f"searches, sites in {len(states)} states have done so: {', '.join(states)}. "
           + "Of the watched pages, " + ", ".join(f"{k} answers for {n}" for k, n in services.most_common()
                                                  if k != "not identified")
           + (f", and for {services['not identified']} we could not tell which service" if services["not identified"] else "")
           + ".\n",
           "Instead of the page, the site sends one of two things:\n",
           '- **"403 Forbidden"**: a short refusal. (403 is the web\'s standard code for "you may not '
           'see this".)',
           '- **A "verify you are human" page**: a check that a person in a browser passes '
           "automatically or with a click, but a program can't. The site reports success "
           "(HTTP 200), so these have to be recognized by their content.\n",
           "## Why it happens\n",
           "These sites put a security service such as Cloudflare, Imperva or Sucuri in front of their "
           "pages, to fend off floods of automated traffic, scrapers and attacks. The service guesses "
           "whether each visitor is a person, from signals like whether the visitor runs the page's "
           "scripts, how its software identifies itself and how often it returns. A program that "
           "fetches a page on a schedule fails those tests by design, however politely it behaves. "
           "As far as we can tell the blocking is a general setting for the whole site, not aimed at "
           "this project or at audit pages, and none of these pages needs a login. Our script fetches "
           "each page at most every 30 minutes, asks only whether it has changed, and never tries to "
           "get around a check.\n",
           "## What we do instead\n",
           "- **A person saves the page from an ordinary browser.** We have done this by hand and with "
           "Claude Cowork, an AI assistant that operates a real browser; such copies are marked "
           "\"saved by hand\" below and on [Captures](captures.md). They are only as frequent as "
           "someone's attention, so changes between visits can be missed.",
           "- **Other copies of the same content**: email bulletins (Colorado and Texas send their "
           "releases through GovDelivery), news reprints, official social media posts, and the "
           "Internet Archive's [Wayback Machine](https://web.archive.org/).",
           "- **Asking the office**: for the file itself, for a plain feed of updates, or for audit "
           "pages to be left open to archiving; and, where needed, a public records request.\n",
           ACCESS_CASE,
           "## Help wanted\n",
           "Most useful: people who can save a page from their own browser when it changes, such "
           "as the day results are expected to be posted, and send us the file. See "
           "[Help wanted](help-wanted.md).\n",
           "## Watched pages that have turned the script away\n"]
    lines = ["| State | Page | What the site sent | Service | Turned away | First turned away | Saved by hand |",
             "|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["state"], r["slug"])):
        host = re.sub(r"^https?://(www\.)?", "", r["url"]).split("/")[0]
        turned = "every fetch" if r["turned"] == r["auto"] else f"{r['turned']} of {r['auto']} fetches"
        lines.append(f"| [{r['state']}](states/{r['state']}.md) | [{host}]({r['url']}): {r['why']} | "
                     f"{r['what']} | {r['service']} | {turned} | {r['first']} | "
                     f"{r['hand'] or ''} |".replace("\n", " "))
    out += ['<div class="table-scroll access" markdown="1">', "", *lines, "", "</div>", ""]
    if other:
        out += ["## Other pages that turned us away\n",
                "Found during searches; not watched on a schedule.\n",
                '<div class="table-scroll access" markdown="1">', "",
                "| State | Page | What the site sent | Service |", "|---|---|---|---|"]
        for o in other:
            host = re.sub(r"^https?://(www\.)?", "", o["url"]).split("/")[0]
            sent = '403 "Forbidden"' if o["result"].startswith("403") else o["result"]
            out.append(f"| [{o['state']}](states/{o['state']}.md) | [{host}]({o['url']}): {o['what']} | {sent} | {o['service']} |")
        out += ["", "</div>", ""]
    return "\n".join(out) + "\n"


def large_copies():
    """sha256 -> URL of an identical public copy, for captures kept out of git (data/large-copies.json)."""
    f = ROOT / "data" / "large-copies.json"
    return json.loads(f.read_text()) if f.exists() else {}


def captures_md(watch, by):
    out = [front("Captures"), "# Captures of state audit pages\n",
           "Each watched page is fetched every 30 minutes until it goes quiet, then less often (at least "
           "every 12 hours; pages that refuse automated fetches, once a day). Requests are conditional, "
           "so an unchanged page may answer HTTP 304. A copy is kept whenever its content changes; "
           "the time is when we fetched it (UTC), and the sha256 identifies the exact bytes. "
           "Some sites turn away automatic fetches; their pages have to be saved by a person in a "
           "web browser (see [Pages that turn away automatic capture](access.md)).\n"]
    for w in sorted(watch, key=lambda w: (w["state"], w["slug"])):
        rs = by.get(w["slug"], [])
        out.append(f"## {w['state']}: {w['slug']}\n\n{w['url']}\n\n{w['why']}\n")
        if not rs:
            out.append("Not fetched yet.\n")
            continue
        out.append(fetch_status(rs) + "\n")
        # copies later found to be bot-challenge pages are deleted; skip their log entries
        changes = [r for r in rs if r.get("file") and (ROOT / r["file"]).exists()]
        if changes:
            out.append("| Changed at (UTC) | sha256 | Copy |\n|---|---|---|")
            for r in changes:
                name = pathlib.Path(r["file"]).name
                if r["file"].startswith("captures-large/"):
                    # kept out of git (scripts/capture.py LARGE_BYTES); link an identical public copy
                    # listed in data/large-copies.json, and give the full hash so it can be checked
                    url = large_copies().get(r["sha256"])
                    copy = f"[{name}]({url}) (identical copy elsewhere)" if url else f"{name} (kept offline)"
                    full = "<wbr>".join(r["sha256"][i:i + 16] for i in range(0, 64, 16))  # wraps on phones
                    out.append(f"| {r['time']} | <small>{full}</small> | {copy} |")
                else:
                    out.append(f"| {r['time']} | `{r['sha256'][:16]}…` | [{name}]({r['file']}) |")
            out.append("")
    return "\n".join(out) + "\n"


def linkify(text):
    """Turn bare URLs into kramdown autolinks, leaving markdown links and existing <...> alone."""
    return re.sub(r"(?<![(<])\bhttps?://[^\s)|>]+[^\s)|>.,;:]", lambda m: f"<{m.group(0)}>", text)


def utc_line(line):
    """A raw table row with UTC times added to its Event cell (the third)."""
    cells = line.strip().strip("|").split("|")
    if len(cells) < 3:
        return line
    cells[2] = " " + add_utc(cells[2].strip(), cells[0], cells[1]) + " "
    return "|" + "|".join(cells) + "|"


GH = "https://github.com/nealmcb/audit-results"


def data_section(items):
    """A closing "Data and sources" section: (label, repo path, what it is) for each item, linked
    to GitHub (folders as trees, files as blobs, each with its history)."""
    out = ["## Data and sources\n",
           "The data and documents behind this page, in the site's public repository:\n"]
    for label, path, what in items:
        kind = "tree" if path.endswith("/") else "blob"
        hist = f" ([history]({GH}/commits/main/{path.rstrip('/')}))"
        out.append(f"- {label}: [`{path}`]({GH}/{kind}/main/{path}){hist}" + (f", {what}" if what else ""))
    return "\n".join(out) + "\n"


def state_data(code, watch):
    """Data and sources for a state page: the note it is built from, the evidence folder, the
    captures of its watched pages, and the shared tables its rows come from."""
    items = []
    if (ROOT / "state-notes" / f"{code}.md").exists():
        items.append(("The text above", f"state-notes/{code}.md", "the hand-written note this page is built from"))
    if (ROOT / "evidence" / code).is_dir():
        items.append(("Official documents", f"evidence/{code}/",
                      "copies of the state's and counties' audit documents, with their sources and SHA-256 "
                      "hashes in [`evidence/SOURCES.md`](" + GH + "/blob/main/evidence/SOURCES.md)"))
    for w in watch:
        if w["state"] == code and (ROOT / "captures" / w["slug"]).is_dir():
            items.append((f"Captures of {w['url']}", f"captures/{w['slug']}/", "dated copies, one per change"))
    items += [("Dates", "calendar-source.md", "the calendar's master table (this state's rows)"),
              ("Audited contests", "data/audited-contests.csv", "every audited contest (this state's rows)"),
              ("News", "news/news.jsonl", "the news log (items tagged with this state)")]
    return data_section(items)


def state_md(code, rows, watch, by):
    name = STATES[code]
    out = [front(name), f"# {name}\n", "[← All states](index.md) · [Calendar](../calendar.md) · "
           "[Captures](../captures.md)\n"]
    note = ROOT / "state-notes" / f"{code}.md"
    if note.exists():
        out.append(note.read_text().strip() + "\n")
    out.append("## 2026 audit dates\n")
    mine = [(s, c) for s, c in rows if code in re.split(r"[ ,]+", c[1])]
    if mine:
        # A list, not a table: a 4-column table is unreadable on a phone. In each section, dates with
        # an official or computed basis come first, in bold; dates known only from news reports,
        # precedent or unverified sources follow, set back under their own label.
        for sec in dict.fromkeys(s for s, _ in mine):
            out.append(f"### {sec}\n")
            cs = [c for s, c in mine if s == sec]
            firm = [c for c in cs if is_confirmed(c)]
            soft = [c for c in cs if not is_confirmed(c)]
            out += [date_item(c, bold=True) for c in firm]
            if soft:
                out.append(("\n" if firm else "") + "_Not yet confirmed by an official source:_\n")
                out += [date_item(c, bold=False) for c in soft]
            out.append("")
    else:
        out.append("No 2026 dates found yet.\n")
    ws = [w for w in watch if w["state"] == code]
    out.append("## Watched pages\n")
    if ws:
        for w in ws:
            rs = by.get(w["slug"], [])
            last = rs[-1] if rs else None
            fetched = last and last.get("status") and (200 <= last["status"] < 300 or last["status"] == 304)
            note = ("[turns away automatic capture](../access.md)" if last and (last.get("blocked") or not fetched)
                    else "fetched regularly" if last else "not fetched yet")
            n = sum(1 for r in rs if r.get("file") and (ROOT / r["file"]).exists())
            out.append(f"- <{w['url']}> ({w['why']}; {note}; {n} saved {'copy' if n == 1 else 'copies'})")
        out.append("")
    else:
        out.append("None yet. Suggestions welcome.\n")
    news = [r for r in load_news() if code in r["states"]]
    if news:
        out.append("## In the news\n")
        out.append("Articles and posts from the site's [news log](../news.md), newest first. They are "
                   "leads, not evidence: the dates above rest on official sources where we have them.\n")
        for r in sorted(news, key=lambda r: r["date"], reverse=True):
            out.append(f"- {r['date']} · {r['source']}: [{r['title']}]({r['url']})".replace("|", "\\|"))
        out.append("")
    out.append(state_data(code, watch))
    return "\n".join(out) + "\n"


def is_confirmed(c):
    """True if a calendar row's basis cites an official source or a date computed from statute."""
    basis = c[3].lower() if len(c) > 3 else ""
    return "official" in basis or "computed" in basis


def date_item(c, bold):
    basis = f" · _{c[3]}_." if len(c) > 3 and c[3] else ""
    more = f" {linkify(c[4])}" if len(c) > 4 and c[4] else ""
    ev = linkify(with_utc(c)).rstrip()
    ev += "" if ev.endswith((".", "?", "!")) else "."
    return f"- {f'**{c[0]}**' if bold else c[0]}: {ev}{basis}{more}"


def load_news():
    log = ROOT / "news" / "news.jsonl"
    return [json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []


def utc_minute(t):
    """An article's own timestamp as YYYY-MM-DD HH:MM UTC, or the date alone if it has no time."""
    try:
        d = datetime.datetime.fromisoformat(t.replace("Z", "+00:00"))
    except ValueError:
        return t[:10]
    if d.tzinfo is None:
        return d.strftime("%Y-%m-%d %H:%M") + (" (no time zone)" if len(t) > 10 else "")
    return d.astimezone(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def news_times(r):
    """The article's own published time and our fetch time, from `news.py times`. A private copy of
    what we fetched is kept, not republished; its SHA-256 is in the news log."""
    c = r.get("copy") or {}
    if "sha256" not in c:
        return ""
    pub = f"Published {utc_minute(c['published'])}; " if c.get("published") else ""
    return f" _{pub}copy kept {utc_minute(c['fetched'])}._"


def news_md():
    rows = load_news()
    out = [front("News"), "# News about the 2026 audits\n",
           "Articles and official posts about post-election audits of the November 3, 2026 general "
           "election, newest first, from Google Alerts and our own searches. State tags link to the "
           "state pages.\n"]
    for date in sorted({r["date"] for r in rows}, reverse=True):
        out.append(f"## {date}\n")
        for r in [r for r in rows if r["date"] == date]:
            tags = " ".join(f"[{c}](states/{c}.md)" for c in r["states"])
            snip = f" {r['snippet']}" if r.get("snippet") else ""
            line = f"- **[{r['title']}]({r['url']})**, {r['source']}.{snip}{news_times(r)} {tags}".rstrip()
            out.append(line.replace("|", "\\|"))  # a bare | makes kramdown read the line as a table
        out.append("")
    return "\n".join(out) + "\n"


def git(*args):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def site_version(by=None):
    """FEATURE.N. FEATURE is _config.yml's "version", set by hand when a feature changes. N counts
    commits since then: those from the commit that set FEATURE through HEAD, plus 1 for the commit
    about to be made (build_site runs just before committing), so each pushed update bumps N and a
    new FEATURE restarts it at 1. Written to _data/version.yml for the footer."""
    feature = re.search(r'^version:\s*"?([^"\n]+)"?', (ROOT / "_config.yml").read_text(), re.M).group(1).strip()
    committed = re.search(r'^version:\s*"?([^"\n]+)"?', git("show", "HEAD:_config.yml"), re.M)
    if not committed or committed.group(1).strip() != feature:
        n = 1  # the commit about to be made sets this feature number
    else:
        start = git("log", "-1", "--format=%H", "-S", f'version: "{feature}"', "--", "_config.yml")
        n = int(git("rev-list", "--count", f"{start}^..HEAD") or 0) + 1 if start else 1
    version = f"{feature}.{n}"
    d = ROOT / "_data"
    d.mkdir(exist_ok=True)
    (d / "version.yml").write_text(f'version: "{version}"\nfeature: "{feature}"\n')
    return version


def num(v):
    try:
        return f"{int(v):,}"
    except (TypeError, ValueError):
        return v or ""


def risk_pct(value):
    """A measured risk as a percentage: 0.0048 -> "0.48%", 0.000003 -> "<0.01%"."""
    if not value:
        return ""
    x = float(value)
    return "<0.01%" if x < 0.0001 else f"{x:.2%}" if x < 0.01 else f"{x:.1%}"


# Display forms for the contests tables (the CSV keeps the full wording). A shortened cell gets
# a numbered note, listed under its table, that gives the full text.
SHORT_METHOD = {"risk-limiting audit": "RLA", "voting equipment audit": "equipment audit"}
SHORT_UNITS = {"vote centers and early-ballot batches": "sites",
               "polling places and early-ballot batches": "sites",
               "precincts and early-voting centers": "sites",
               "early-voting centers": "EV centers"}
SHORT_OUTCOME = {"100% accuracy (no differences)": "no differences",
                 "zero discrepancies": "no discrepancies"}


class Notes:
    """Numbered notes for one table: the same full text always gets the same number."""

    def __init__(self, prefix):
        self.prefix, self.texts = prefix, {}

    def mark(self, short, full):
        if not full or short == full:
            return short
        n = self.texts.setdefault(full, len(self.texts) + 1)
        return f'{short}<sup><a href="#{self.prefix}-{n}">{n}</a></sup>'

    def markdown(self):
        return [f'<p id="{self.prefix}-{n}"><sup>{n}</sup> {html.escape(t, quote=False)}</p>'
                for t, n in self.texts.items()]


def strip_paren(t):
    """'random draw (by lot, Nov 6)' -> 'random draw'."""
    return re.sub(r"\s*\(.*\)$", "", t).strip() or t


def short_method(t):
    return SHORT_METHOD.get(t, strip_paren(t))


def short_units(t):
    return SHORT_UNITS.get(t, t)


def short_outcome(t):
    t2 = re.sub(r" \(p = [^)]*\)", "", t)
    if t2 in SHORT_OUTCOME:
        return SHORT_OUTCOME[t2]
    if len(t2) <= 28:
        return t2
    for head in ("risk limit met", "within expected margins", "pending", "small differences, explained",
                 "matched"):
        if t2.startswith(head):
            return head
    if t2.startswith("hand tallies posted"):
        return "tallies posted"
    if "matched" in t2.split(";")[0]:
        return "matched"
    if re.search(r"within|under the", t2):
        return "within margin"
    m = re.match(r"(\d+-vote difference)", t2)
    return m.group(1) if m else re.split(r"[;(:]", t2)[0].strip()


def short_contest(contest, where):
    """Drop a county prefix that repeats the Where column; 'United States' -> 'U.S.'."""
    if where and contest.startswith(where + " - "):
        contest = contest[len(where) + 3:]
    return contest.replace("United States", "U.S.")


def table_block(lines, notes=None, cls="contests"):
    """A table in a horizontally scrolling wrapper, with its notes below it."""
    out = [f'<div class="table-scroll {cls}" markdown="1">', "", *lines, "", "</div>"]
    if notes and notes.texts:
        out += ["", '<div class="table-notes">', *notes.markdown(), "</div>"]
    return out


CONTESTS_STYLE = """<style>
  .wrapper { max-width: min(96vw, 1700px); }
  .contests table { width: auto; font-size: 0.9em; }
  .contests td, .contests th { white-space: nowrap; padding: 3px 8px; }
  .summary table { width: auto; font-size: 0.9em; }
  .summary td, .summary th { padding: 3px 8px; }
  .summary td:first-child { white-space: nowrap; }
  .contests sup { font-size: 0.7em; }
  .table-notes { font-size: 0.85em; }
  .callout { border-left: 6px solid #0072B2; background: #eef5fb; padding: 0.6em 1em; margin: 0.8em 0 1.2em;
             font-size: 1.1em; }
  .callout p { margin: 0.3em 0; }
  .table-notes p { margin: 0.1em 0; }
</style>
"""


def contests_md(rows):
    """The audited-contests page: a summary by state, then each state's contests."""
    out = [front("Audited contests") + CONTESTS_STYLE, "# Audited contests\n",
           "Every contest we know was audited after the November 3, 2026 general election, with its "
           "reported margin and the size of the audit's sample, from the states' own audit reports. "
           "The **diluted margin** is the margin divided by the ballots in the audit's universe; the "
           "smaller it is, the larger the sample a risk-limiting audit (RLA) needs. Contests and states "
           "are added as their reports appear. The data are in "
           "[audited-contests.csv](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv), "
           "built by `scripts/audited_contests.py`. One sampled ballot or batch often counts toward "
           "several contests, so a state's per-contest samples don't add up to the number of "
           "ballots or batches it drew. For an RLA, the **measured risk** is an "
           "upper bound on the chance that the audit would have confirmed the reported outcome if it "
           "were wrong, as of the audit's end; the audit stops once it is at or below the risk limit. It comes from Arlo's "
           "reports, and for Colorado is computed from ColoradoRLA's sample and discrepancy counts "
           "with the same Kaplan-Markov formula ColoradoRLA uses. In the state tables, short entries "
           "carry a numbered note, under the table, with the full wording; \"EV\" is early voting. "
           "An outcome of \"not found\" means we haven't found the audit's results published.\n",
           "**What these tables don't show.** A confirmed outcome here means the audit's own check "
           "passed; it is not yet a public demonstration that the outcome is right. In particular:\n",
           "- **The data audited, fixed before the draw.** Except where a state's page says otherwise, "
           "we did not find the data being audited (ballot manifests, batch tallies "
           "or cast vote records) published, or committed to with hashes, before the random draw. "
           "(Georgia posted hashes of its manifests and batch totals about 1 hour 50 minutes after its "
           "dice roll began: before the hand counts, but after the seed was known.) "
           "Without that, the public can't confirm that the sample was checked against the results "
           "as they stood before anyone knew which ballots would be drawn.",
           "- **Voter-verified paper.** An audit can only confirm what the paper records. In Georgia "
           "nearly all voters use ballot-marking devices, whose printed summaries many voters don't "
           "check, so a hand count of them confirms the count of what was printed, not that the "
           "printouts match what voters chose. The same holds wherever ballot-marking devices are used "
           "for all voters, as in some counties of other states here.",
           "- **The rest of the evidence.** We haven't checked whether each audit followed the other "
           "principles and practices it depends on: ballot accounting and reconciliation, chain of "
           "custody of the paper, a public and verifiable random seed, correct sampling and risk "
           "calculations, independent and public observation, and full publication of the results. "
           "Hand counts of a fixed percentage, rather than risk-limiting audits, also give no "
           "measure of how strongly they support the outcome.",
           "",
           "These are the elements of "
           "[evidence-based elections](https://www.stat.berkeley.edu/~stark/Preprints/evidenceVote12.pdf); "
           "the state pages note what we have found for each.\n"]
    # A county-only target for part of a multi-county contest doesn't audit that contest, so those
    # rows are kept out of the counts and tables and listed separately (see county_portions_md).
    portions = [r for r in rows if r["selection"].startswith("county portion")]
    rows = [r for r in rows if not r["selection"].startswith("county portion")]
    by = collections.OrderedDict()
    for r in sorted(rows, key=lambda r: (STATES.get(r["state"], r["state"]), r["jurisdiction"] != "statewide")):
        by.setdefault(r["state"], []).append(r)
    lines = ["| State | Contests | Method | Risk limit | Highest measured risk | Sample per contest |",
             "|---|---|---|---|---|---|"]
    for st, rr in by.items():
        methods = "; ".join(sorted({r["method"] for r in rr if r["method"]}))
        limits = "; ".join(sorted({r["risk_limit"] for r in rr if r["risk_limit"]}))
        unit_set = sorted({r["sample_units"] for r in rr if r["sample_units"]})
        sizes = [int(r["sample_size"]) for r in rr if str(r["sample_size"]).isdigit()]
        span = (f"{min(sizes):,}" if min(sizes) == max(sizes) else f"{min(sizes):,}–{max(sizes):,}") if sizes else ""
        units = "; ".join(unit_set)
        if span == "1" and len(unit_set) == 1 and units.endswith("s") and " and " not in units:
            units = units[:-1]
        name = STATES.get(st, st)
        link = f'<a href="#{name.lower().replace(" ", "-")}">{name}</a>'
        risks = [float(r["measured_risk"]) for r in rr if r.get("measured_risk")]
        top = risk_pct(max(risks)) if risks else ""
        count = str(len(rr))
        if any(r["contest"].lower().startswith("every contest") for r in rr):
            count = "every contest"  # e.g. California's 1% manual tally covers each contest somewhere
        if st == "CO":  # every contest on the sampled cards is compared, not just the targets
            opp = ROOT / "data" / "co-2026-opportunistic-contests.csv"
            if opp.exists():
                n = sum(1 for r in csv.DictReader(open(opp)) if r.get("coverage") == "compared")
                count += (f" targeted, plus [{n:,} compared](../colorado-opportunistic/) on the same "
                          f"ballot cards")
        lines.append(f"| {link} | {count} | {methods} | {limits} | {top} | {span} {units} |")
    out += table_block(lines, cls="summary")
    for st, rr in by.items():
        risky = any(r.get("measured_risk") for r in rr)
        notes = Notes(st.lower())
        lines = ["| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample |"
                 + (" Risk limit | Measured risk |" if risky else "") + " Outcome |",
                 "|---|---|---|---|---|---|" + ("---|---|" if risky else "") + "---|"]
        for r in rr:
            contest = short_contest(r["contest"], r["jurisdiction"])
            if len(contest) > 55:  # keep short qualifiers like "(Districts 6 and 7)" in the cell
                contest = notes.mark(strip_paren(contest), contest)
            where = r["jurisdiction"]
            unit = short_units(r["sample_units"])
            if str(r["sample_size"]) == "1" and unit.endswith("s") and " and " not in r["sample_units"]:
                unit = unit[:-1]
            sample = f"{num(r['sample_size'])} {notes.mark(unit, r['sample_units'])}".strip()
            if r.get("ballots_sampled"):
                sample += f" ({num(r['ballots_sampled'])} ballots)"
            dm = f"{float(r['diluted_margin']):.1%}" if r.get("diluted_margin") else ""
            chosen = notes.mark(strip_paren(r["selection"]), r["selection"])
            cells = [contest, where, chosen, num(r["margin_votes"]), dm, sample]
            if risky:
                cells += [r.get("risk_limit", ""), risk_pct(r.get("measured_risk"))]
            full = re.sub(r" \(p = [^)]*\)", "", r["outcome"]) if risky else r["outcome"]
            short = short_outcome(r["outcome"])
            cells.append(short if SHORT_OUTCOME.get(full) == short else notes.mark(short, full))
            lines.append("| " + " | ".join(str(c).replace("|", "/") for c in cells) + " |")
        intro = ROOT / "state-notes" / f"{st}-contests-intro.md"  # optional note above the table
        out += ["", f"## {STATES.get(st, st)}", ""]
        if intro.exists():
            out += ['<div class="callout" markdown="1">', "", intro.read_text().strip().format(**intro_counts()),
                    "", "</div>", ""]
        out += table_block(lines, notes)
        srcs = sorted({r["source"] for r in rr if r["source"]})
        if srcs:
            out += ["", "Sources: " + ", ".join(f"<{u}>" for u in srcs)]
        out += county_portions_md([r for r in portions if r["state"] == st])
    return "\n".join(out) + "\n"


def intro_counts():
    """Figures quoted in state-notes/*-contests-intro.md, as {name} fields."""
    counts = {}
    opp = ROOT / "data" / "co-2026-opportunistic-contests.csv"
    if opp.exists():
        risks = [float(r["opportunistic_risk"]) for r in csv.DictReader(open(opp, newline="", encoding="utf-8"))
                 if r.get("opportunistic_risk")]
        counts.update(opp_with_risk=len(risks), opp_at_limit=sum(x <= 0.03 for x in risks))
    return counts


def county_portions_md(rows):
    """A state's county-only targets within multi-county contests: not audits of those contests.
    Shown only with the explanatory text in state-notes/<ST>-county-portions.md."""
    if not rows:
        return []
    text = ROOT / "state-notes" / f"{rows[0]['state']}-county-portions.md"
    if not text.exists():
        return []
    leaders = {}
    lf = ROOT / "data" / f"{rows[0]['state'].lower()}-2026-county-portions.csv"
    if lf.exists():
        leaders = {r["county"]: r for r in csv.DictReader(open(lf, newline="", encoding="utf-8"))}
    lines = ["| County | Part of contest | County's sample | County's leader | Contest winner | Outcome |",
             "|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: r["jurisdiction"]):
        lead = leaders.get(r["jurisdiction"], {})
        lines.append(f"| {r['jurisdiction']} | {short_contest(r['contest'], r['jurisdiction'])} | "
                     f"{num(r['sample_size'])} {r['sample_units']} | {lead.get('county_leader', '')} | "
                     f"{lead.get('contest_winner', '')} | {r['outcome']} |")
    return ["", text.read_text().strip(), ""] + table_block(lines)


def colorado_opportunistic_md(path):
    """Every Colorado contest not targeted as a whole, with what the drawn cards showed of it."""
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8")))
    cov = collections.Counter(r["coverage"] for r in rows)
    out = [front("Colorado: opportunistic contests"), CONTESTS_STYLE,
           "# Colorado: opportunistic contests, 2026 general\n",
           "Colorado's risk-limiting audit of the November 3, 2026 general election targeted 71 "
           "contests or county portions of contests (see [Audited contests](../contests/#colorado)). "
           "Its audit boards compared every contest on each card drawn, so many other contests were "
           "**audited opportunistically: on cards drawn for other contests; no sample was sized for "
           "them, so no risk limit applies**. This page lists all "
           f"{len(rows)} contests ColoradoRLA did not target as wholes: {cov['compared']} with at least "
           "one examined card, "
           f"{cov['county portions targeted']} whose county portions were targeted (their counts cover "
           "every examined card carrying the contest, in every county), and "
           f"{cov['no card examined']} that no drawn card carried.\n",
           "Winners, margins, ballot cards and the diluted margin (the margin over the ballot cards "
           "in the counties where the contest appears) are summed from ColoradoRLA's county "
           "tabulations. Discrepancies are counted per card and contest from ColoradoRLA's round-2 "
           "comparison export, typed as ColoradoRLA types them (o2/o1: two- and one-vote "
           "overstatements, u1/u2: understatements; a \"no consensus\" entry counts as an "
           "overstatement); a card drawn twice counts once. The City of Boulder mayoral contest is "
           "ranked-choice; its margin is the smallest assertion margin.\n",
           "**Opportunistic risk (not a risk limit)**: how strongly the cards drawn for other "
           "contests support this contest's reported winner, measured the way ColoradoRLA measures "
           "its targets (Kaplan-Markov, γ = 1.03905, capped at 100%). No sample was sized for these "
           "contests, so the audit made no promise about them: a low figure is real evidence, and a "
           "high one means the evidence is thin, not that the outcome is wrong. Counties were "
           "sampled at very different rates, so each county's cards are cut back to the lowest "
           "county rate among the contest's counties (\"cards used\"), and a drawn card that "
           "doesn't carry the contest counts as showing no misstatement of it, as in ColoradoRLA's "
           "own method. Where the order of the draws couldn't be rebuilt, the cards kept are the "
           "first in file order. For a contest no drawn card carried, the figure comes from the "
           "cards drawn in its counties. Uncontested contests have none.\n",
           "**San Juan County** is not part of Colorado's risk-limiting audit, so \"statewide\" "
           "here means the other 63 counties. San Juan counts its ballots by hand and does not use a "
           "vote tabulation system, so it has no cast vote records for an audit to check. The "
           "Secretary of State's [risk-limit notice for the 2026 general election]"
           "(https://www.coloradosos.gov/pubs/elections/RLA/2026/general/riskLimit.html) says: "
           "\"The following county will not conduct a post-election audit because they hand count "
           "ballots and do not use a vote tabulation system: San Juan.\" Election Rule 21.1.3 lets "
           "counties exempted by law tabulate by hand "
           "([8 CCR 1505-1](https://www.coloradosos.gov/pubs/rule_making/CurrentRules/8CCR1505-1/ElectionRules.pdf)). "
           "A full hand count is itself a check of every ballot, but no one compares it with a "
           "second, independent count unless there is a recount.\n",
           "The data are in "
           "[co-2026-opportunistic-contests.csv](https://github.com/nealmcb/audit-results/blob/main/data/co-2026-opportunistic-contests.csv), "
           "from ColoradoRLA's round-2 exports (captured Nov 18), including the inputs to each "
           "risk figure.\n"]
    order = {"statewide": 0, "multi-county": 1, "single county": 2}
    rows.sort(key=lambda r: (order.get(r["contest_scope"], 3), r["contest"]))
    lines = ["| Contest | Scope | Counties | Winner(s) | Margin (votes) | Diluted margin | "
             "Cards examined | o2 | o1 | u1 | u2 | Coverage | Cards used | Opportunistic risk (not a risk limit) |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    notes = Notes("opp")
    for r in rows:
        counties = r["counties"] if int(r["county_count"] or 0) <= 4 else f"{r['county_count']} counties"
        if r["contest_scope"] == "statewide":
            counties = ""
        cov_cell = notes.mark("portions targeted", "county portions targeted: " + r["county_portions_targeted"]) \
            if r["coverage"] == "county portions targeted" else r["coverage"]
        dm = f"{float(r['diluted_margin']):.1%}" if r["diluted_margin"] else ""
        winners = r["winners"] if len(r["winners"]) <= 40 else notes.mark(r["winners"][:37] + "…", r["winners"])
        contest = r["contest"] if len(r["contest"]) <= 60 else notes.mark(r["contest"][:57].rstrip() + "…", r["contest"])
        risk = risk_pct(r["opportunistic_risk"]) if r["opportunistic_risk"] else ""
        if r["opportunistic_risk"] and float(r["opportunistic_risk"]) >= 1:
            risk = "100%"
        margin = num(r["margin_votes"])
        if r.get("risk_note") and r["opportunistic_risk"]:
            risk = notes.mark(risk, r["risk_note"])
        lines.append("| " + " | ".join(str(c).replace("|", "/") for c in [
            contest, r["contest_scope"], counties, winners, margin, dm,
            num(r["cards_examined"]), r["o2"], r["o1"], r["u1"], r["u2"], cov_cell,
            num(r["risk_cards_used"]), risk]) + " |")
    return "\n".join(out + table_block(lines, notes)) + "\n"


def main():
    import audited_contests
    contests = audited_contests.collect()
    audited_contests.write(contests)
    (ROOT / "contests.md").write_text(contests_md(contests) + "\n" + data_section([
        ("The table", "data/audited-contests.csv", "built by `scripts/audited_contests.py` from the states' audit reports"),
        ("Transcribed", "data/audited-contests-manual.csv", "contests read from reports and news that aren't machine-readable, transcribed with AI assistance (by reading the documents, sometimes their page images) and checked against them where noted"),
        ("Official documents", "evidence/", "the audit reports themselves, by state")]))
    opp = ROOT / "data" / "co-2026-opportunistic-contests.csv"
    if opp.exists():
        (ROOT / "colorado-opportunistic.md").write_text(colorado_opportunistic_md(opp) + "\n" + data_section([
            ("The table", "data/co-2026-opportunistic-contests.csv", "from ColoradoRLA's round-2 exports")]))
    src = (ROOT / "calendar-source.md").read_text()
    (ROOT / "calendar.md").write_text(front("Calendar") + calendar_md(src) + "\n" + data_section([
        ("The calendar", "calendar-source.md", "the master table this page is built from")]))
    rows = list(calendar_rows(src))
    watch = json.loads((ROOT / "watchlist.json").read_text())
    by = load_log()
    (ROOT / "captures.md").write_text(captures_md(watch, by) + "\n" + data_section([
        ("Captures", "captures/", "every saved copy, by page"),
        ("Fetch log", "captures/log.jsonl", "every fetch, with its time, status and hashes"),
        ("Watched pages", "watchlist.json", "")]))
    (ROOT / "access.md").write_text(access_md(watch, by))
    version = site_version(by)
    (ROOT / "news.md").write_text(news_md() + "\n" + data_section([
        ("The news log", "news/news.jsonl", "")]))
    sd = ROOT / "states"
    sd.mkdir(exist_ok=True)
    idx = [front("States"), "# States\n", "| State | 2026 dates listed | Watched pages |", "|---|---|---|"]
    for code, name in sorted(STATES.items(), key=lambda kv: kv[1]):
        # calendar rows link "states/XX.md" from the site root; a state page is already in states/
        (sd / f"{code}.md").write_text(state_md(code, rows, watch, by).replace("](states/", "]("))
        n = sum(1 for s, c in rows if code in re.split(r"[ ,]+", c[1]))
        nw = sum(1 for w in watch if w["state"] == code)
        idx.append(f"| [{name}]({code}.md) | {n} | {nw} |")
    (sd / "index.md").write_text("\n".join(idx) + "\n")
    print(f"built calendar.md, captures.md, states/ ({len(STATES)} pages) from {len(rows)} calendar rows; site version {version}")


if __name__ == "__main__":
    main()
