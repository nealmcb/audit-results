---
layout: default
title: South Carolina
---


# South Carolina

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## The ballot image audit

Besides its hand-count audits of selected precincts and early-voting centers (see
[Audited contests](https://nealmcb.github.io/audit-results/contests/#south-carolina)), South
Carolina had Enhanced Voting re-tabulate the ballot images of every contest
([report and spreadsheets](https://scvotes.gov/elections-statistics/election-audits/), copies in
this site's [evidence folder](https://github.com/nealmcb/audit-results/tree/main/evidence/SC)).
For 2,051,812 ballot images from all 46 counties, its software read the printed text on the
ballot-marking-device summary ballots (nearly 98% of ballots) and sensed the marks on hand-marked
ballots, then compared each ballot with its cast vote record and each batch with the reported
results. It confirmed the outcomes of all 861 contests. What it found:

| Finding | Ballots |
|---|---|
| Voter intent and adjudication differences | 71 |
| Unmarked ovals recorded as votes (printing problems or folds; Beaufort 34, Spartanburg 6, and one fold) | 41 |
| Back pages from a different ballot style | 11 |
| Summary ballots printed "NO SELECTION" whose barcodes recorded votes | 4 |
| Ballot printed with a missing candidate | 1 |
| **Ballots with discrepancies** | **128** |
| Ballots not fully readable from their images (330 summary, 1 hand-marked) | 331 |
| Ballot images not submitted for the audit | 5 |

One Lancaster County absentee ballot was found among Sumter County's images and had been read
with Sumter's ballot layout. The audit ran during the counties' canvass, so ballots added later
in the canvass were not always in the data it received.

An image audit checks every contest, which a sampled hand count can't, but it checks the images
and records the counties supply, not the paper. Nearly all South Carolina voters use
ballot-marking devices, so it confirms that the printed text matches the count, not that the
printouts match what voters chose.

## 2026 audit dates

### Already happened (selections, seeds and draws)

- **Tue Nov 3**: Hand-count audit precincts, early-voting centers and contests posted. · _official_.

### Full calendar, Nov 10 – Jan 2027

- **by Mon Nov 30**: Ballot image audit report posted: Enhanced Voting re-tabulated 2,051,812 ballot images from all 46 counties (printed text on ballot-marking-device ballots read by OCR, marks on hand-marked ballots sensed) and confirmed all 861 outcomes; 128 ballots with discrepancies, 331 not fully readable, 5 images not submitted. The report says its county audits finished before state certification on Nov 9. · _official (report PDF dated Nov 25, spreadsheets Nov 30; first listed in our Nov 30 capture; copies in the evidence folder)_. <https://scvotes.gov/elections-statistics/election-audits/>

## Watched pages

- <https://scvotes.gov/hand-count-audit-for-the-2026-statewide-general-election/> (selected precincts and contests; fetched regularly; 4 saved copies)
- <https://scvotes.gov/elections-statistics/election-audits/> (ballot-image audit; fetched regularly; 90 saved copies)

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/SC.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/SC.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/SC.md)), the hand-written note this page is built from
- Official documents: [`evidence/SC/`](https://github.com/nealmcb/audit-results/tree/main/evidence/SC/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/SC)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Captures of https://scvotes.gov/hand-count-audit-for-the-2026-statewide-general-election/: [`captures/sc-hand-count-audit-2026/`](https://github.com/nealmcb/audit-results/tree/main/captures/sc-hand-count-audit-2026/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/sc-hand-count-audit-2026)), dated copies, one per change
- Captures of https://scvotes.gov/elections-statistics/election-audits/: [`captures/sc-election-audits/`](https://github.com/nealmcb/audit-results/tree/main/captures/sc-election-audits/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/sc-election-audits)), dated copies, one per change
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

