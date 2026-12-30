Georgia's risk-limiting audit of the November 3, 2026 general election covers 20 contests, which
the office says makes Georgia the first state to do more than two: governor, lieutenant governor,
attorney general, secretary of state, U.S. Senate, all 14 congressional seats, and one more state
office drawn at random. The
Secretary of State rolled the dice for the seed in public, at 10 am ET on November 12 on the south
steps of the State Capitol, and counties began their hand counts that afternoon and the next day.
The office also retallies the scanned images of every ballot, and its reconciliation of check-ins
against ballots counted caught 388 uncounted ballots in Seminole County, enough to change a State
House race.

The "first state" claim does not hold, though. Colorado has run statewide risk-limiting audits of
many contests for years. In the 2020 general election, for example, its audits targeted 60 real
contests at a 3% risk limit: 3 statewide (Presidential Electors, U.S. Senator and Proposition 114)
and 57 chosen county by county, such as county commissioners, ballot measures and State House and
Senate districts, each wholly within its county. Colorado reported the risk limit achieved for
every one. Its statewide audits since then have each targeted dozens of contests, and it checks
hundreds more opportunistically on the same ballots.

Colorado's own list for 2020 shows 66 targeted contests, because it also counts six counties' own
portions of statewide contests, each audited in that county alone, such as "Teller - Amendment 77
(CONSTITUTIONAL)". That is not an audit of the contest, so the count above leaves those out.
(Source: the Colorado Secretary of State's Audit Center
[`contest.csv` for round 3](https://github.com/nealmcb/auditcenter/blob/main/2020/general/round_3/contest.csv),
mirrored: the rows whose `audit_reason` is `state_wide_contest` or `county_wide_contest`, less the
county-only portions.)

## Hashes of the audit's inputs

At 16:50–16:51 UTC on November 12 the Secretary of State
[posted on X](https://x.com/GaSecofState/status/2120922270394982432) SHA-256 hashes of the ballot
manifests and of the machine-counted batch totals:

- ballot manifests: `d731216443e415c931882d07b051b8c927fbe650a93a0efa28a93d428160010e`
- machine-counted batch totals: `419a77b32fd393e951847b589969b7de3d8de0bfe40858830624fc18ced92211`

The office promised to publish the files themselves when the audit completed, and it did: with its
[November 19 release](https://sos.ga.gov/news/historic-number-risk-limiting-audits-confirm-election-outcomes)
it posted the ballot manifests and machine batch totals as zip files, and both match these hashes
byte for byte, so anyone can now check the hand counts against totals fixed before the hand counts. That
is a commitment few states make, and Georgia kept it. (The posting times come from the posts'
status IDs; the thread, the files and their hashes are in `evidence/GA/`.)

## Results

The audit is complete. Per the release and
[VotingWorks' report](https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/ea7101ba-52d1-b834-4800-0b0495bf1b58/Georgia_2026_General_Election_Risk_Limiting_Audit_Report_Final_.pdf),
all 20 contests met the 5% risk limit and the reported outcomes were confirmed: 600 batches,
1,050,204 ballots and 1,539,171 vote opportunities, 99.98% of which matched the reported results.
The seed, rolled with 20 ten-sided dice on November 12, was 49999639609719737918, and Arlo's full
audit report lists every sampled batch with its reported and audited counts.

## The ballot image audit

On December 3 the Secretary of State released a second, separate audit: Enhanced Voting's
re-tabulation of the ballot images of every contest ([release](https://sos.ga.gov/news/raffensperger-releases-additional-statewide-audit-confirming-every-election-outcome);
[report and data](https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/164eb63a-47d2-9936-7555-75975ab46ae6/Fw__Image_Audit_Report.zip), copies in this
site's [evidence folder](https://github.com/nealmcb/audit-results/tree/main/evidence/GA)). For the
4,218,142 ballot images from all 159 counties, its software read the printed text on the
ballot-marking-device summary ballots (the text voters can check, not the QR code the scanners
count) and sensed the marks on hand-marked ballots, then compared each ballot with its cast vote
record and each batch with the reported results. It confirmed all 1,155 outcomes. What it found:

| Finding | Ballots |
|---|---|
| Hand-marked ballots with clear marks the original count missed (Xs, checks, circled words) | 112 |
| Hand-marked ballots with ambiguous marks, read differently | 38 |
| Adjudication errors (16 hand-marked, 1 summary ballot) | 17 |
| Summary ballots where a listed candidate was typed in as a write-in, adjudicated differently | 13 |
| Hand-marked absentee ballots with misaligned ovals | 3 |
| Duplicate scans still in the counts (Cobb 14, Fulton 3, Paulding 3, Sumter 1) | 21 |
| **Ballots with discrepancies** | **204** |
| Summary ballots too faint, or printed incompletely, to read | 4 |

Douglas County found and removed 20 more duplicate scans before its final upload. The highest
discrepancy rate in any federal or state contest was 0.020% of its ballots, and 187 of the 273
federal and state contests had none.

An image audit checks every contest, which a sampled hand count can't. As the report itself says,
it checks the images and records the counties supply, not the paper: current systems can't prove
those files are complete and unaltered, so audits that go back to the paper ballots, like the
RLAs above, are still what makes the result software-independent. The two together cover more
than either alone. Ballot accounting that ties each batch's sheet count to the paper would also
catch duplicate scans like these before certification.

## Two adjustments that would make it stronger

**Post the hashes before the dice are rolled.** These came about 1 hour 50 minutes after the roll
began, when the seed, and so which batches would be checked, was already known. (In November 2025
and May 2026 they came 8 to 54 minutes after the roll.) A hash reveals nothing about the numbers,
so there is no cost to posting it earlier. Posted before the roll, it shows that the manifests and
totals could not have been adjusted once the sample was known. Posted after, it cannot show that,
and the gap invites the very doubts it is meant to dispel.

**Count blind, instead of keeping the totals secret.** The office held back the files themselves so
as not to give the hand counters a "number to hit". A better answer to that concern is to have two
teams count each batch, or each half of a split batch, publicly and independently, with no target
number. Then the machine totals could be published before the audit too, and everyone could follow
along as the counts come in.

The batch retrieval list, prepared by VotingWorks, sends 601 batches in all 159 counties to be hand
counted, and shows that the office drawn at random was the Commissioner of Agriculture. A copy is
in `evidence/GA/`.

## Proposed standards for Georgia's next voting system

A joint committee of legislators and appointees, created by Senate Bill 3EX in 2026, published its
[recommendations](https://github.com/nealmcb/audit-results/blob/main/evidence/GA/ga-joint-election-equipment-committee-report-2026-12.pdf)
in December for a new statewide voting system in time for 2028. Several of them would strengthen
audits:

- **Hand-marked paper ballots by default**, with an accessible ballot-marking device by voter choice,
  and an official count taken from the marks or text voters can read. Voters would be asked to review
  their selections on paper before casting.
- **Evidence in the counties' hands:** ballot manifests, batch totals, adjudication histories, and
  documented exports of cast vote records and ballot images.
- **Checks against the paper:** bidders would have to demonstrate a hand recount and the independent
  verification of a reported contest from the paper.
- **Finding an individual ballot:** each system's method of locating one for a comparison audit would
  be described and scored, one of the most useful ideas in the report. Comparing single ballots needs
  far smaller samples than the whole batches Georgia counts now.
- **Ballot anonymity:** files for public release would be tested for ways to link a ballot to a voter
  through order, timestamps or small groups.
- **Reconciliation at the close of polls** of check-ins, ballots issued and replaced, and ballots
  accepted.

Some points to work out as this moves toward legislation and procurement:

- **Commit to the data before the draw.** The report doesn't say that all the data being audited, such
  as ballot manifests, batch totals and cast vote records, or at least their hashes, should be public
  before the random seed is drawn.
- **Define "authorized audit access".** The report uses the phrase without saying who would be
  authorized or what they alone could see. That could be a problem if it limits what the public can
  check.
- **Guard against ballot printing errors and attacks.** Ballots would be printed on demand, so a
  faulty or compromised printer could change a contest or shift the marking targets. The report calls
  for checks of ballot content and print alignment during voting; comparing samples with
  independently approved ballot proofs would make those checks stronger.
- **Weigh central scanning.** The report has voters feed ballots into precinct scanners. Collecting
  them in ballot boxes and scanning them centrally, as Colorado does, means fewer machines to buy,
  secure and maintain, and makes it easier to find individual ballots for an audit.
- **Plan for changes to the election definition.** If ballot styles are revised during early voting,
  the system should keep the earlier styles, each uniquely identified, rather than overwrite them, so
  that every ballot can still be matched to the style it was printed from.

These are recommendations; any new system still has to be funded and procured.

Wanted: how the Commissioner of Agriculture was drawn as the randomly chosen contest.
