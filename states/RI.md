---
layout: default
title: Rhode Island
---


# Rhode Island

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## The RLA tally sheets (our transcription, unreviewed)

Rhode Island audited two contests of the November 3, 2026 general election: State Question 1, by
hand-counting 14 randomly selected batches, and the Westerly Town Council, by examining
individually drawn ballots. By December 4 the Board of Elections had posted the audit teams'
handwritten tally sheets as scans on its
[Risk-Limiting Audit Center](https://elections.ri.gov/elections/risk-limiting-audit-center), but
no audit report. We transcribed the sheets so they can be checked against the ballot manifests.

**This is our own transcription and it has not yet been reviewed.** The figures below are for
checking, not findings: each difference may come from our reading of the handwriting, from how
the sheets were filled in, or from how the audit was organized, and Rhode Island's report may
explain it. The transcriptions, with every crossed-out value, unclear digit and margin note, are
in [ri-2026-sq1-tally-sheets.csv](https://github.com/nealmcb/audit-results/blob/main/data/ri-2026-sq1-tally-sheets.csv)
(one row per sheet),
[ri-2026-westerly-tally-sheets.csv](https://github.com/nealmcb/audit-results/blob/main/data/ri-2026-westerly-tally-sheets.csv)
and
[ri-2026-westerly-tally-sheets-ballots.csv](https://github.com/nealmcb/audit-results/blob/main/data/ri-2026-westerly-tally-sheets-ballots.csv)
(one row per drawn ballot); the comparison is made by `scripts/ri_tally.py`. Corrections are
welcome.

### State Question 1: hand counts by batch

The [State Question 1 sheets](https://elections.ri.gov/sites/g/files/xkgbur756/files/2026-12/Tally%20Sheets%20-%20State%20Question%20%231%20-RLA-%20General%202026.pdf)
(152 scanned pages) each tally one pile of about 100 ballot cards: Approve, Reject, no valid vote
and the total. Sheets marked VOID are left out; where a pile has more than one sheet, the one
marked "Recalculation" or "second review" counts. Totals are compared with the
[statewide ballot manifest](https://elections.ri.gov/sites/g/files/xkgbur756/files/2026-11/RI%202026%20General%20Election%20ballot%20manifest%20final.csv).

<div class="table-scroll" markdown="1">

| Batch | Piles | Approve | Reject | No valid vote | Cards tallied | Manifest | Difference |
|---|---|---|---|---|---|---|---|
| Bristol 0208-1 | 6 | 315 | 246 | 16 | 577 | 577 | 0 |
| Cranston 0724-1 | 9 | 526 | 315 | 37 | 878 | 878 | 0 |
| Cranston EV 0700-1 | 26 | 1,560 | 1,004 | 108 | 2,672 | 2,673 | −1 |
| East Providence 1008-1 | 7 | 343 | 267 | 35 | 645 | 645 | 0 |
| MB East Providence 1 | 8 | 515 | 227 | 66 | 808 | 800 | +8 |
| MB Providence 2 | 10 | 710 | 191 | 59 | 960 | 961 | −1 |
| Newport 2108-1 | 7 | 361 | 239 | 32 | 631 | 631 | 0 |
| North Smithfield 2502-2 | 4 | 173 | 188 | 382 | 743 | 377 | see below |
| Providence 2822-1 | 6 | 464 | 94 | 41 | 599 | 599 | 0 |
| Providence EV 2800-3 | 29 | 2,306 | 442 | 154 | 2,902 | 2,902 | 0 |
| Smithfield 3105-1 | 4 | 184 | 189 | 382 | 755 | 388 | see below |
| Smithfield 3106-1 | 7 | 329 | 328 | 695 | 1,352 | 384 | see below |
| Warren 3404-1 | 7 | 360 | 272 | 17 | 649 | 649 | 0 |
| Warwick 3521-1 | 10 | 542 | 463 | 21 | 1,026 | 1,026 | 0 |

</div>

Eight batches match the manifest exactly, and two differ by one card. Questions the report may
answer:

- **MB East Providence 1**: all eight piles are recorded as 101 cards, eight more than the
  manifest's 800.
- **The Smithfield and North Smithfield batches** seem to count ballot *cards* where each ballot
  had two: one sheet's margin reads "Pg#2 114" and "127 + 114 = 241", and the large no-valid-vote
  counts would be the cards without the question. Their totals are close to twice the manifest's
  ballots (776 and 754).
- **Smithfield 3106-1** records 657 Approve and Reject votes, more than the 384 ballots in that
  batch. Its container also holds batch 3106-2; together they have 679 ballots, or 1,358 cards,
  close to the 1,352 tallied, so the sheets may cover the whole container.
- **Cranston 0724-1**: piles 2 and 6 have identical tallies (61, 35, 3; total 99).

Pages we read with less certainty (page numbers within the PDF): 037, 050, 061, 062 and 132
(overwritten digits), 016 (struck through but not marked VOID, so not counted), and 078 (its
tallies add to 33, its total says 32).

### Westerly Town Council: ballot-level draws

The [Westerly sheets](https://elections.ri.gov/sites/g/files/xkgbur756/files/2026-12/Tally%20Sheets%20-%20Westerly%20Town%20Council%20-%20RLA-%20General%202026.pdf)
(45 pages) list 900 drawn ballots by ballot ID, 20 to a sheet, with a mark under each candidate
the ballot voted for in this vote-for-three contest. 39 lines repeat a ballot already drawn, so
the draw was with replacement. Every sheet's written totals match its marks.

<div class="table-scroll" markdown="1">

| | Healy | Pearce | Ober | Cooke | Gagnier | Van Dover | Non-votes | Vote positions |
|---|---|---|---|---|---|---|---|---|
| All 900 draws | 469 | 450 | 439 | 347 | 335 | 328 | 332 | 2,700 |

</div>

We haven't yet compared these with the reported results or computed a risk. Because each line
names its ballot, the sample could also be checked against cast vote records if they are
published.

## 2026 audit dates

### Main audit period (Nov 10–24)

- **by Fri Nov 13**: Target contests selected (at least one statewide), and published on the Audit Center. · _computed (410-RICR-20-00-28 § 28.2(F): no later than 10 days after Election Day)_. RLA Center (Nov 10): risk limit 9%; contests and audit date "to be determined". The rule requires the full ballot manifest at least two business days before the public seed ceremony and the batch tallies before it, and the ceremony announced on the Secretary of State's Open Meetings Portal. In 2024 the audit ran Nov 19–20. The Audit Center refuses scripts

### Full calendar, Nov 10 – Jan 2027

- **Nov 13**: Target contests published (deadline). · _computed_. <https://rules.sos.ri.gov/Regulations/part/410-20-00-28>
- **by Nov 20**: Ballot manifests posted: the statewide manifest (730 batches) and Westerly's. · _official (copies in the site's evidence folder; posting time unknown)_. <https://elections.ri.gov/elections/risk-limiting-audit-center>
- **Nov 20**: Batches selected for the RLA of State Question 1: 14 batches in Bristol, Cranston, East Providence, Newport, North Smithfield, Providence, Smithfield, Warren and Warwick (including two mail-ballot batches). · _official (PDF created 9:15 am MT Nov 20; copy in the site's evidence folder)_. <https://elections.ri.gov/sites/g/files/xkgbur756/files/2026-11/ballots%20needed%20as%20pdf.pdf>
- **Nov 30–Dec 1**: Hand-count tally sheets posted for the RLAs of State Question 1 (152 scanned pages; scan dated Dec 1) and the Westerly Town Council (45 pages; Nov 30): each pile of up to 100 ballots tallied Approve, Reject and no valid vote, signed by its audit team. No audit report or outcome posted yet. · _official (scans kept in the site's gitignored large-file folder, hashes in the capture log)_. <https://elections.ri.gov/elections/risk-limiting-audit-center>

## Watched pages

- <https://elections.ri.gov/elections/risk-limiting-audit-center> (targets by Nov 13; seed ceremony; [turns away automatic capture](../access.md); 1 saved copy)

