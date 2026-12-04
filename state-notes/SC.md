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
