---
layout: default
title: Montana
---


# Montana

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## The 2026 post-election audit

Montana's audit ([MCA 13-17-501 to -509](https://archive.legmt.gov/bills/MCA/title_0130/chapter_0170/part_0050/sections_index.html))
hand-counts randomly selected contests in randomly selected precincts. The State Board of Canvassers
rolled dice for the selection on November 10, 2026, in the Supreme Court chambers
([release](https://sosmt.gov/secretary-christi-jacobsen-state-board-of-canvassers-selects-races-precincts-for-2026-general-election-post-election-audit/));
county canvasses were due by November 17 and the state canvass was November 30.

The [selection list](https://github.com/nealmcb/audit-results/blob/main/evidence/MT/2026-General-Post-Election-Audit-Selections.pdf)
gives the precincts and contests drawn for 53 of the 56 counties; it marks Big Horn, Gallatin and
Silver Bow "exempt", without giving the reason. For each county it lists the precincts to count
first and more to use if they are needed. The statewide contests are the same everywhere, and each
county also has legislative contests:

| Contest | Winner | Margin |
|---|---|---|
| U.S. Senator | Kurt Alme | 51,119 votes (10.4%) |
| U.S. Representative, District 1 | Sam Forstag | 10,278 votes (3.8%) |
| U.S. Representative, District 2 | Troy Downing | 56,993 votes (25.8%) |
| Supreme Court Justice #4 | Amy Eddy | 87,219 votes (18.8%) |
| Constitutional Initiative No. 133 | Yes | 145,377 votes (30.8%) |
| Initiative No. 194 | Yes | 145,770 votes (31.1%) |

The margins are computed from the state's [results site](https://electionresults.mt.gov), as updated
December 10, and are percentages of the votes shown for the contest.

Wanted: the audit's results. The Secretary of State's site turns away automated fetches, so a
browser capture is needed.

## 2026 audit dates

### Main audit period (Nov 10–24)

- **Nov 10–12**: State Board of Canvassers dice draw of races and precincts (7–9 days after the election). · _computed (MCA 13-17-505)_. SOS release: provisionals counted Mon Nov 9 pm, "before the post-election audit and canvassing procedures begin"; draw time and place not posted

### Full calendar, Nov 10 – Jan 2027

- **Nov 10**: State Board of Canvassers rolled dice for the audit's contests and precincts in 53 counties. · _official (release and list; [details](MT.md))_. <https://sosmt.gov/secretary-christi-jacobsen-state-board-of-canvassers-selects-races-precincts-for-2026-general-election-post-election-audit/>

_Not yet confirmed by an official source:_

- Nov 17: County canvass (hand counts done before it). · _unverified_. <https://sosmt.gov/docs/43/counting-canvass-recount-forms/58918/canvass-procedures>

## Watched pages

- <https://sosmt.gov/elections/> (State Board dice draw Nov 10-12; [turns away automatic capture](../access.md); 1 saved copy)

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/MT.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/MT.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/MT.md)), the hand-written note this page is built from
- Official documents: [`evidence/MT/`](https://github.com/nealmcb/audit-results/tree/main/evidence/MT/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/MT)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Captures of https://sosmt.gov/elections/: [`captures/mt-elections/`](https://github.com/nealmcb/audit-results/tree/main/captures/mt-elections/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/mt-elections)), dated copies, one per change
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

