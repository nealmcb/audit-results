---
layout: default
title: South Carolina
---


# South Carolina

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## The hand-count audit

On November 4, the day after the election, all 46 counties hand-counted one contest in each of
their randomly selected precincts and early-voting units. The State Election Commission posted the
[179 signed reports](https://scvotes.gov/wp-content/uploads/2026/11/All1.pdf) (a 180-page PDF of
scanned forms). The form calls for a blind count, finished before anyone looks at the machine's
results tape. In 175 reports the hand count matched the tape. The other four differ by one vote:

| County | Unit | Contest | Hand count | Tape | Explanation on the report |
|---|---|---|---|---|---|
| Lee | Early voting | Attorney General, Hricik | 297 | 298 | none given |
| Marion | Zion | Governor, Johnson | 89 | 90 | voters checked in and ballots scanned agree; "One ballot unaccounted for" |
| Union | Ward 4, Box 2 | Commissioner of Agriculture, Blanding | 46 | 47 | a jammed ballot was re-run and may have been counted twice |
| Union | Kelton | Governor, Wilson | 257 | 256 | the same, though a ballot counted twice would make the tape higher, not lower |

Those contests were not close statewide: Alan Wilson won Governor by 91,112 votes (4.4% of ballots),
David Stumbo won Attorney General by 94,783 (4.6%), and Cody Simpson won Commissioner of Agriculture
by 119,954 (5.8%), by the reported counts in the image audit's spreadsheet.

In each, the total ballots differ by one in the same direction. We read the reports with software
and checked the unclear ones by eye. [auditanation.org](https://auditanation.org/2026/), which led
us to this file, found the same four.

## The ballot image audit

Besides these hand counts of selected precincts and early-voting centers (see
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

- **Nov 4**: County hand-count audits: 179 precincts and early-voting units in all 46 counties, one contest each; 175 matched the results tape and 4 differed by one vote. · _official (signed reports; [details](SC.md))_. <https://scvotes.gov/wp-content/uploads/2026/11/All1.pdf>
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

