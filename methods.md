---
layout: default
title: Risk-limiting audit methods, 2026 general election
---

<style>
  .wrapper { max-width: min(96vw, 1500px); }
  table { font-size: 0.9em; }
</style>

# Risk-limiting audit methods, November 3, 2026 general election

Nine states ran or scheduled risk-limiting audits (RLAs) of this election. This page compares how
they did it: what was compared with what, the statistical test, the software, the risk limit and
the random seed, and what the public could see before the seed was drawn. Each contest's margin
(in votes, and as a share of ballots cast), sample and result are on the
[audited contests](contests.md) page, and each state's page has the details and sources.

## How each state audited

| State | Contests audited | Audit type | Statistical test | Software | Risk limit | Result |
|---|---|---|---|---|---|---|
| [CO](states/CO.md) | 71 targeted contests, statewide and county | Ballot comparison | Kaplan-Markov (γ = 1.03905) | ColoradoRLA | 3% | 52 met the limit, two of them in a second round; 19 county portions of multi-county contests were compared but not risk-limited |
| [GA](states/GA.md) | 20 contests, including governor, U.S. Senate and all 14 congressional districts | Batch comparison | MACRO, with card-style data | Arlo | 5% | All 20 met the limit |
| [MD](states/MD.md) | Comptroller | Batch comparison | MACRO | Arlo | 10% | Met in round 1 (p = 0.058) |
| [NV](states/NV.md) | Not found yet | Ballot comparison (in earlier 2026 audits) | | Arlo | 5% (in earlier 2026 audits) | Certificate not found yet |
| [PA](states/PA.md) | Governor | Batch comparison | MACRO | Arlo | 10% | Met in round 1 (p = 0.069) |
| [RI](states/RI.md) | State Question 1; Westerly Town Council | Batch comparison (SQ 1); ballot polling (Westerly) | Not published | Arlo | 9% | Met: 8.7% (SQ 1) and 0.4% (Westerly), per the Board of Elections |
| [TX](states/TX.md) | U.S. Senator | Ballot polling | BRAVO | Arlo | 10% | Met in round 1 (p = 0.005), from 1,200 ballots |
| [VA](states/VA.md) | U.S. House District 3 (five cities) | Batch comparison | Not published | Not stated | 10% | Not found yet |
| [WA](states/WA.md) | 6 contests: a Supreme Court seat statewide, Congressional District 1, and four county contests | Ballot comparison | SuperSimple (Arlo's ballot-comparison test) | Arlo | 5% | Not found yet |

## What was public before the seed

An audit is checkable by the public when the records it checks (the ballot manifests and the
reported results, batch by batch or ballot by ballot) are published, or at least committed to with
a cryptographic hash, before the random seed is drawn. Then no one can adjust them once they know
which ballots or batches will be examined. A comparison audit needs the reported results batch by
batch or ballot by ballot; a ballot-polling audit needs only the ballot manifest, since the contest
totals are already public in the official results. Publishing the seed as text, rather than only in
a video, lets anyone reproduce the sample.

| State | Seed drawn | Seed | Published before the seed | Where the seed can be found |
|---|---|---|---|---|
| [CO](states/CO.md) | Nov 16, public meeting, 10-sided dice | 38589646444703560910 | Every county's ballot manifest, and hashes committing to the counties' cast vote record files, on the Audit Center (captured 38 minutes before the meeting). The cast vote records themselves were public beforehand in two counties, and nearly in a third | Audit Center, as text |
| [GA](states/GA.md) | Nov 12, public dice roll | 49999639609719737918 | Nothing found. Hashes of the manifests and batch totals were posted on X about 1 hour 50 minutes after the roll; the files themselves when the audit completed | Arlo audit report, after the audit |
| [MD](states/MD.md) | Nov 23, livestreamed dice roll | 85125893834391917815 | Nothing found | Recording; Arlo audit report, after the audit |
| [NV](states/NV.md) | Not found yet | | | |
| [PA](states/PA.md) | Nov 13, livestreamed dice roll | 48828428706800623218 | Nothing found | Recording; the audit page, about one to two hours after the roll |
| [RI](states/RI.md) | Nov 20, dice rolled by staff and audience | 49836039684514936992 | Ballot manifests for both audits were posted by Nov 20; when, relative to the roll, we don't know. The state's rule requires them two business days before. For Westerly's ballot-polling audit the manifest is all that needed committing; for State Question 1's batch comparison, the batch tallies too, which we haven't found | Recording only. Each die was typed into Arlo on screen as it was rolled, so viewers could watch the seed being entered |
| [TX](states/TX.md) | Nov 18, livestreamed | 55781838668306731400 | Nothing found. As a ballot-polling audit, it needed only the ballot manifests committed beforehand | Recording and news release. The posted Arlo spreadsheet stores it as a number, rounded to 55781838668306702000, so it can't be used to reproduce the sample |
| [VA](states/VA.md) | Nov 16, State Board meeting, 10-sided die | 75028332100883798115 | Nothing found | State Board minutes (in the Dec 7 working papers) |
| [WA](states/WA.md) | Nov 6, livestreamed dice roll | 04912937865602606747 | Nothing: the seed was drawn while ballots were still being counted, before the manifests and cast vote records existed | Recording |

We haven't found any state that fully committed to the data to be audited before the
dice roll, but some counties did, and Colorado's commitments to every county's files show the
approach can work statewide. Rhode Island's dice roll shows another good
practice: each digit was typed into the audit software on screen, live, as it was rolled, and the
software then drew the sample in view. Elsewhere the same could be done at little
cost: posting a hash reveals nothing about the results, and posting the seed as text takes a line.
See Evidence-Based Elections (Stark and Wagner, 2012) on why an audit's evidence must let others
check it, not just observe it.

## The methods, briefly

- **Ballot comparison.** Individual ballot cards are drawn at random and each is compared with how
  the voting system recorded it (its cast vote record). This needs the fewest ballots, but requires
  that each ballot can be matched to its record. Colorado and Washington use it.
- **Batch comparison.** Whole batches (a precinct's ballots, or a scanner's) are drawn and
  hand-counted, and the counts are compared with the machine's totals for those batches. It needs
  more ballots than ballot comparison, but only batch-level results. Georgia, Maryland,
  Pennsylvania, Rhode Island and Virginia use it.
- **Ballot polling.** Ballots are drawn at random and their votes tallied, with no comparison to the
  machine's records; the sample has to show that the reported winner really got the most votes.
  Texas and Rhode Island's Westerly audit use it.

The statistical tests:

- **Kaplan-Markov and SuperSimple** are two names for the same family of ballot-comparison tests.
  SuperSimple (Stark, 2010) sets how discrepancies are measured and how big the first sample should
  be; the Kaplan-Markov formula then measures the risk from what the sample finds. ColoradoRLA and
  Arlo use the same inflation factor (γ = 1.03905).
- **MACRO** (maximum across-contest relative overstatement; Stark, 2009) applies the same idea to
  batches. Each batch's largest possible overstatement of the margin sets its chance of being drawn,
  and the hand counts give the measured risk. Arlo applies it to each contest separately. Its
  **card-style data** option also uses each batch's count of ballot cards carrying the contest, which
  narrows the bounds for contests not on every card, such as congressional districts that split a
  county, and so needs fewer batches. Georgia used it; Maryland and Pennsylvania used the default.
- **BRAVO** (Lindeman, Stark and Yates, 2012) is the standard ballot-polling test.

## Other post-election audits

Most states audit with fixed-percentage hand counts rather than RLAs: for example Arizona,
California, Minnesota, New Jersey, North Carolina, Ohio, Oregon and South Carolina. These check the
machines' accuracy in the precincts or batches chosen, but don't set the sample by the margin, so
they don't by themselves bound the chance that a wrong outcome is certified. See the
[audited contests](contests.md) page and each state's page.
