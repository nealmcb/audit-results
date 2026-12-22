---
layout: default
title: Nevada
---


# Nevada

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## Risk-limiting audits in Nevada

Nevada has required a risk-limiting audit after every election since 2024 (NRS 293.394, NAC 293.480
and 293.485): one state or federal contest chosen by the Secretary of State and one county contest
chosen by each county clerk. The Secretary of State posts a certificate of completion for each audit
on its [2026 election information page](https://www.nvsos.gov/elections/election-information/2026-election-information).
That site refuses automated fetches, so copies of the pages and certificates are in this site's
[evidence folder](https://github.com/nealmcb/audit-results/tree/main/evidence/NV).

Nevada's 2026 audits so far, from the certificates:

| Election | Contests | Method and risk limit | Seed | Counties; ballots audited | Result |
|---|---|---|---|---|---|
| [2026 Primary](../../evidence/NV/2026%20Primary%20RLA%20Certificate%20of%20Completion.pdf) (certified June 23) | Secretary of State (REP) statewide, and one contest in each participating county | Ballot comparison, 5% | 96563554651611938493 | 17; 109 | "no variations found during the audit" |
| [2026 Churchill Special](../../evidence/NV/2026%20Churchill%20Special%20RLA%20Certificate%20of%20Completion.pdf) (certified August 10) | City of Fallon, Ward 1 (NP) | Ballot comparison, 5% | 08886551305728034600 | 1; 6 | "no variations found during the audit" |

Both audits used Arlo by VotingWorks. The certificate for the November 3 general election is
expected after the county canvass on November 24.

These certificates give the seed and the number of ballots audited. Publishing the ballot
manifests and cast vote records (or their hashes) before each seed is drawn, and the list of ballots
sampled with their audited and reported votes afterwards, would let anyone reproduce the sample and
check the result (see
[Evidence-Based Elections](https://www.stat.berkeley.edu/~stark/Preprints/evidenceVote12.pdf)).

## 2026 audit dates

### Already happened (selections, seeds and draws)

- **by Mon Oct 19**: Target-contest notice to county clerks (contest not found). · _computed_.

### Full calendar, Nov 10 – Jan 2027

- **Nov 13**: County canvass deadline. · _computed_. <https://protectdemocracy.org/wp-content/uploads/2026/08/2026-Nevada-Certification-Guide_Final.pdf>
- **Nov 24**: State canvass. · _computed_. <https://protectdemocracy.org/wp-content/uploads/2026/08/2026-Nevada-Certification-Guide_Final.pdf>

## Watched pages

- <https://www.nvsos.gov/elections/election-information/2026-election-information> (2026 election information page, which links each election's RLA certificate (the old RLA page is gone); [turns away automatic capture](../access.md); 0 saved copies)

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/NV.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/NV.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/NV.md)), the hand-written note this page is built from
- Official documents: [`evidence/NV/`](https://github.com/nealmcb/audit-results/tree/main/evidence/NV/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/NV)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

