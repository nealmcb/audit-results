---
layout: default
title: Wisconsin
---


# Wisconsin

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## The 2026 voting equipment audit

After each general election Wisconsin audits its voting equipment by hand-counting ballots in
randomly selected reporting units. On November 4 Elections Commission staff drew
[375 reporting units](https://elections.wi.gov/2026-audit), 10% of the state's, in all 72 counties.
Four contests are counted in each: Governor, Attorney General, State Senator (Sheriff where there
is no Senate race) and Representative to the Assembly. The Commission had not posted results as of
December 29, on its audit page or in its meeting records since the election.

| Contest | Winner | Margin |
|---|---|---|
| Governor | David Crowley | 213,191 votes (8.0%) |
| Attorney General | Josh Kaul | 246,914 votes (9.3%) |

The margins are computed from the Commission's
[ward-by-ward report](https://github.com/nealmcb/audit-results/blob/main/evidence/WI/wi-2026-general-ward-by-ward-report.xlsx)
of the [results certified November 30](https://elections.wi.gov/election-result/november-3-2026-general-election-results).

## Washington County's full hand count

Washington County went well beyond the state's sample. On December 15–16 its clerk's office
hand-counted the Governor and Attorney General contests on all 71,166 ballots cast in the county's
20 municipalities. The county announced that the counts matched the machine results with "zero
variance"
([NewsBreak summary](https://www.newsbreak.com/news/5092613560115-washington-county-clerk-ashley-reichert-delivers-a-perfect-audit-71-166-ballots-hand-counted-zero-variance)
of [Wisconsin Right Now's story](https://www.wisconsinrightnow.com/ashley-reichert-hand-count-audit-zero-variance/)).
A full hand count checks the county's totals directly, with no sampling involved.

The county's machine count of those 71,166 ballots, from its
[election night report](https://github.com/nealmcb/audit-results/blob/main/evidence/WI/washington-county-2026-general-election-summary-report.pdf):

| Contest | Republican | Democrat | Margin in the county |
|---|---|---|---|
| Governor | Tom Tiffany 47,165 | David Crowley 23,559 | 23,606 votes (33.3%) |
| Attorney General | Eric Toney 46,562 | Josh Kaul 23,945 | 22,617 votes (32.1%) |

The state's certified totals for the county are four votes lower for Tiffany and for Toney, and the
same for Crowley and Kaul. Comparing the two reports ward by ward explains this. The county's
[report by ward](https://github.com/nealmcb/audit-results/blob/main/evidence/WI/washington-county-2026-general-statement-of-votes-cast.pdf)
includes six ballots from Hartford's Ward 11, which is in Dodge County, and the state lists those
votes under Dodge. The certified totals also have one more vote for each Republican in the Town of
Kewaskum and one more for each Democrat in the Town of Farmington.

Wanted: the county's news release and the hand and machine counts by reporting unit.

## 2026 audit dates

### Main audit period (Nov 10–24)

- **Fri Nov 20**: City of Madison post-election voting equipment audit, 8:30 am CT (14:30 UTC), Madison Municipal Building, Room 215, 215 Martin Luther King Jr Blvd; Wards 25, 98 and 101 (ES&S DS200), reporting units and contests drawn by the Wisconsin Elections Commission; open to the public; resumes Mon Nov 23 if needed. · _official ([Madison notice, posted Nov 16](https://www.cityofmadison.com/city-hall/committees/meeting-schedule/documents/agendas/Public%20Notice_1.pdf))_. The Commission's [audit page](https://elections.wi.gov/2026-audit) links the statewide selection list

### Full calendar, Nov 10 – Jan 2027

- **Wed Nov 4**: Elections Commission staff draw 375 reporting units in 72 counties (10% statewide) for the post-election voting equipment audit; contests: Governor and Lt. Governor, Attorney General, State Senator (Sheriff where there is no Senate race) and Representative to the Assembly. · _official (seen via a browser Dec 22)_. <https://elections.wi.gov/2026-audit>
- **Nov 17**: County canvass deadline. · _computed_. <https://docs.legis.wisconsin.gov/statutes/statutes/7/60>
- **Dec 1**: WEC state certification (audit due before it in 2024). · _computed_. <https://docs.legis.wisconsin.gov/statutes/statutes/7/70>

_Not yet confirmed by an official source:_

- Dec 15–16: Washington County hand-counted Governor and Attorney General on all 71,166 ballots, a voluntary audit; the county announced no differences from the machine counts. · _news ([details](WI.md))_. <https://www.wisconsinrightnow.com/ashley-reichert-hand-count-audit-zero-variance/>

## Watched pages

- <https://elections.wi.gov/2026-audit> (WEC 2026 post-election voting equipment audit: selection list, then results (node/11791 was the 2024 notice); [turns away automatic capture](../access.md); 2 saved copies)
- <https://www.cityofmadison.com/city-hall/committees/meeting-schedule/documents/agendas/Public%20Notice_1.pdf> (City of Madison voting equipment audit notice, Nov 20; fetched regularly; 1 saved copy)

## In the news

Articles and posts from the site's [news log](../news.md), newest first. They are leads, not evidence: the dates above rest on official sources where we have them.

- 2026-12-18 · Wisconsin Right Now: [Ashley Reichert Delivers a Perfect Hand-Count Audit](https://www.wisconsinrightnow.com/ashley-reichert-hand-count-audit-zero-variance/)

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/WI.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/WI.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/WI.md)), the hand-written note this page is built from
- Official documents: [`evidence/WI/`](https://github.com/nealmcb/audit-results/tree/main/evidence/WI/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/WI)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Captures of https://elections.wi.gov/2026-audit: [`captures/wi-audit-selection/`](https://github.com/nealmcb/audit-results/tree/main/captures/wi-audit-selection/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/wi-audit-selection)), dated copies, one per change
- Captures of https://www.cityofmadison.com/city-hall/committees/meeting-schedule/documents/agendas/Public%20Notice_1.pdf: [`captures/wi-madison-audit-notice/`](https://github.com/nealmcb/audit-results/tree/main/captures/wi-madison-audit-notice/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/wi-madison-audit-notice)), dated copies, one per change
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

