---
layout: default
title: Florida
---


# Florida

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## The 2026 post-election audits

Each Florida county audits its election
([Fla. Stat. § 101.591](http://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&URL=0100-0199/0101/Sections/0101.591.html))
either manually, hand-counting one randomly chosen contest in 1% to 2% of precincts, or with an
automated independent audit that re-tabulates ballot images (often all of them) on a separate
system. Audits had to finish by November 23, 2026, counties' reports were due to the state by
December 15, and the Department of State's statewide report is due by February 15, 2027
([2026 calendar](https://files.floridados.gov/media/711204/2026-calendar-20260713.pdf)).

Results we have found for 2026:

- **Jefferson**: automated audit of 100% of ballots in all 16 precincts and all contests, completed
  November 17; 3 vote differences in 299,580 ovals
  ([report](https://jefferson-soe.s3.amazonaws.com/uploads/2026/11/18085453/Post-Election-Automated-Audit-2026-General-Election.pdf),
  [announcement](https://jeffersonvotesfl.gov/announcements/2026-general-election-voting-system-audit-results/)).
- **Seminole**: automated audit November 13 of 196,907 ballots in 82 precincts and 36 contests,
  99.9984% agreement
  ([Sanford Herald](https://www.mysanfordherald.com/article/3757,seminole-county-canvassing-board-certifies-official-results-of-2026-general-election)).
- **Palm Beach**: 100% of precincts and ballots, "no discrepancies affecting the certified results"
  ([Boca Raton Tribune](https://www.bocaratontribune.com/bocaratonnews/2026/11/palm-beach-county-completes-post-election-audit-for-the-2026-general-election/)).
- **Lee**: automated audit of 100% of ballots; **Collier**: manual audit November 20 of the
  Tourist Development Tax contest in Precinct 350, drawn November 13
  ([WGCU](https://www.wgcu.org/elections/2026-11-17/supervisor-of-elections-in-southwest-florida-counties-certify-general-election-results-and-complete-post-election-audits)).

Wanted: the other counties' audit reports, which went to the Department of State by December 15.
Several county election sites (Lee, Collier, Marion, Lake) turn away automated fetches.

## 2026 audit dates

### Main audit period (Nov 10–24)

- **Mon Nov 16**: Marion County audit, 1:30 pm ET (18:30 UTC); county returns due noon. · _official (search snippet); computed_. Florida's audits run after county certification
- **Fri Nov 20**: Collier County manual audit, 9:00 am ET (14:00 UTC), 3750 Enterprise Ave, Naples. · _official_. Precinct and race selected Fri Nov 13, 5:05 pm ET, at certification

### Full calendar, Nov 10 – Jan 2027

- **Nov 13**: Collier County certification and selection of the audit precinct and race, 5:05 pm ET (22:05 UTC). · _official_. <https://www.colliervotes.gov/DocumentCenter/View/1973/2026-General-Canvassing-Board-Calendar-PDF>
- **Nov 16**: County returns due, noon ET; Marion County audit, 1:30 pm ET (18:30 UTC). · _computed; official (snippet)_. <https://www.votemarion.gov/DocumentCenter/View/579/20261103-General-Election-Canvassing-Ad---Combined-PDF>
- **Nov 17**: Elections Canvassing Commission certifies, 8 am ET (13:00 UTC). · _computed_. <https://campaignlegal.org/sites/default/files/2026-10/2026%20Florida%20Certification%20Guide_Final.pdf>
- **Nov 20**: Collier County manual audit, 9:00 am ET (14:00 UTC). · _official_. <https://www.colliervotes.gov/DocumentCenter/View/1973/2026-General-Canvassing-Board-Calendar-PDF>

## Watched pages

None yet. Suggestions welcome.

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/FL.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/FL.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/FL.md)), the hand-written note this page is built from
- Official documents: [`evidence/FL/`](https://github.com/nealmcb/audit-results/tree/main/evidence/FL/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/FL)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

