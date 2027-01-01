---
layout: default
title: Georgia
---


# Georgia

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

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

## 2026 audit dates

### Main audit period (Nov 10–24)

- **Thu Nov 12**: SOS RLA kickoff and public dice roll, 10 am ET (15:00 UTC), South Steps of the State Capitol, Atlanta; open to the public and the media. · _official ([@GaSecofState on X, Nov 12](https://x.com/GaSecofState/status/2120922270394982432), posting the manifest and batch-total hashes); time and place from [92.1 WLHR, Nov 12](https://921wlhr.com/secretary-of-state-kicks-off-risk-limiting-audit-with-dice-roll-today/); Richmond County elections staff told its board on Nov 6 that "the dice roll to select batches will take place Thursday, Nov. 12 at 10 a.m.", as summarized by [Citizen Portal](https://citizenportal.ai/articles/11902431/georgia/richmond-county/augusta-city/richmond-county-sets-risk-limiting-audit-dice-roll-nov-12-audits-start-nov-1) (an AI summary of the meeting video, at 36:57)_. First statewide RLA under SB 3EX, with 20 contests: governor, lieutenant governor, attorney general, secretary of state, U.S. Senate, all 14 congressional seats, and one more state office chosen at random ("They'll be drawing that out of the hat," Raffensperger told [WSB-TV, Oct 22](https://www.wsbtv.com/news/local/georgias-secretary-state-touts-vote-audits-ahead-midterms-we-audit-fool-out-it/UCIRZFQHSFGKXBJ3UJS3H5QAHI/)); how and when that draw is made is not announced. @GaSecofState posted SHA-256 hashes of the ballot manifests (d731216443e415c9…) and the machine-counted batch totals (419a77b32fd393e9…) at 16:50:48 and 16:51:24 UTC ([thread](https://x.com/GaSecofState/status/2120922270394982432)), about 1 hour 50 minutes after the roll began; in 2025 and May 2026 they came 8–54 min after it. The files themselves are to be published when the audit completes. The batch retrieval list (601 batches in 159 counties, prepared by VotingWorks; PDF created 12:28 pm ET) shows the office drawn at random was the Commissioner of Agriculture. The seed, 49999639609719737918, appears in the Arlo audit report posted when the audit completed
- **Thu Nov 12**: Gwinnett County RLA and ballot image audit start, 12:00 pm ET (17:00 UTC), 455 Grayson Hwy, Lawrenceville; deadline Wed Nov 18, 5 pm ET (22:00 UTC). · _official ([Gwinnett notice](https://www.gwinnettcounty.com/documents/d/gwinnett-county/notice-november-3-general-special-election-risk-limiting-ballot-image-audit?download=true))_. A noon county start supports a state kickoff that morning. Gwinnett's deadline is a day later than Fulton's
- **Thu Nov 12**: Clayton County RLA starts, 12:00 pm ET (17:00 UTC), South Clayton Recreation Center, 1837 McDonough Rd, Hampton; continues day to day, open to the public. · _official ([Clayton notice](https://www.claytoncountyga.gov/news/risk-limiting-audit-november-3-2026-general-election/))_. The county's event listing says Nov 11; its notice says Nov 12. Its site blocks scripts, so a browser save is wanted
- **Thu Nov 12**: Forsyth County RLA starts, 1:00 pm ET (18:00 UTC), 1201 Sawnee Dr, Cumming; deadline Wed Nov 18, 5 pm ET (22:00 UTC); open to the public. · _official ([Forsyth notice](https://forsythco.b-cdn.net/app/uploads/2026/11/Public-Notice-of-RLA-11-03-26-General-General-Election-Special-Elections-UA-1.pdf))_. Results posted Nov 17: Nov 12–13, 10 state-selected batches, 2,606 ballots (one batch of 1,124 for U.S. House District 7, nine of 1,482 for U.S. Senate), plus a provisional batch of 39 the county board added; the hand counts equal the machine totals in every batch, and the audit board tally sheets are posted ([results notice](https://forsythco.b-cdn.net/app/uploads/2026/11/Public-Notice-of-Audit-Results-11-17-2026-with-links-UA-rev.pdf), [batch totals](https://www.forsythco.com/app/uploads/2026/11/11-13-2026-RLA-Totals-of-11-03-26-General-Election-and-Special-Elections.pdf), [tally sheets](https://www.forsythco.com/app/uploads/2026/11/11-03-26-RLA.-SOS-selected-Batches-Tally-Sheets.pdf))
- **Fri Nov 13**: County hand counts begin (Fulton: 10 am ET (15:00 UTC), Union City); deadline Tue Nov 17, 5 pm. ET (22:00 UTC) Cobb audits on Nov 13, 16 and 17, and also runs an "Enhanced Audit" that reviews ballot images with independent software. · _official (Fulton, Crawford; [Cobb](https://www.cobbcounty.gov/news/cobb-county-certifies-results-november-3-general-electionspecial-election))_. Fulton's notice says "Thursday, November 13"; Nov 13 is a Friday; Cobb finished Nov 17: 21 state-selected batches (11 advance voting, 9 Election Day, 1 absentee) covering nine contests, 145,244 ballots hand counted by 23 two-person teams, and 339,277 ballot images reviewed; both audits met the state's standard ([Cobb release, Nov 17](https://www.cobbcounty.gov/news/cobb-county-post-election-audits-verify-november-3-election-results))
- **Thu Nov 19**: RLAs complete for 20 contests (6 statewide and all 14 congressional districts) at a 5% risk limit: 600 batches, 1,050,204 ballots, 1,539,171 vote opportunities, 99.98% of which matched the reported results; all 20 outcomes confirmed. The published manifests and machine batch totals match, byte for byte, the SHA-256 hashes posted on X on Nov 12. · _official ([SOS release, Nov 19](https://sos.ga.gov/news/historic-number-risk-limiting-audits-confirm-election-outcomes); [VotingWorks report](https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/ea7101ba-52d1-b834-4800-0b0495bf1b58/Georgia_2026_General_Election_Risk_Limiting_Audit_Report_Final_.pdf), [audit report CSV](https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/f7685d46-d1c8-34d5-8634-37f995c928e7/audit_report_November_3_2026_General_Election_2026_11_18T1817Z.csv), [manifests](https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/fe635f5f-3b6b-fa80-6795-9869d33efe71/November_3_2026_General_Election_2026_11_18T1811Z_manifests.zip), [batch totals](https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/8415f0e9-6171-f87c-c421-755d58d36b10/November_3_2026_General_Election_2026_11_18T1812Z_candidate_totals.zip))_. Copies of all of these are in the site's evidence folder. Crawford County's notice of Nov 19 also reported the completion
- **Thu Dec 3**: Secretary of State releases Enhanced Voting's ballot image audit of every contest: 4,218,142 ballot images from all 159 counties re-tabulated (printed text on ballot-marking-device ballots read by OCR, marks on hand-marked ballots sensed) and compared with the cast vote records and results; all 1,155 outcomes confirmed; 204 ballots with discrepancies, none changing an outcome. · _official ([release](https://sos.ga.gov/news/raffensperger-releases-additional-statewide-audit-confirming-every-election-outcome); [report and data](https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/164eb63a-47d2-9936-7555-75975ab46ae6/Fw__Image_Audit_Report.zip); copies in the evidence folder)_. Includes 112 hand-marked ballots with marks the original count missed and 21 duplicate scans still in the counts; the report notes that an image audit relies on county-supplied data and doesn't replace checking the paper ballots
- **Fri Nov 13**: Richmond County (Augusta) RLA starts, 9:00 am ET (14:00 UTC), Board of Elections Warehouse, 2029 Lumpkin Rd; observers allowed but may not view ballots. · _official ([Augusta, Nov 5](https://www.augustaga.gov/m/newsflash/Home/Detail/4291))_.

### Full calendar, Nov 10 – Jan 2027

- **Nov 12**: SOS RLA kickoff and dice roll, 10 am ET (15:00 UTC), South Steps of the State Capitol. · _official_. <https://x.com/GaSecofState/status/2120922270394982432>
- **Nov 13**: County hand counts begin; deadline Nov 17, 5 pm ET (22:00 UTC). · _official_. <https://www.fultoncountyga.gov/-/media/November-3-Election-notices/Notice-of-Risk-Limiting-Audit--1132026.pdf>
- **Nov 17**: County audit deadline, 5 pm ET (22:00 UTC). · _official (Fulton)_. <https://www.fultoncountyga.gov/-/media/November-3-Election-notices/Notice-of-Risk-Limiting-Audit--1132026.pdf>

_Not yet confirmed by an official source:_

- about Nov 20: State certification. · _unverified_. —

## Watched pages

- <https://sos.ga.gov/page/elections-audit-information> (RLA artifacts, hashes; kickoff expected Nov 12; [turns away automatic capture](../access.md); 2 saved copies)
- <https://sos.ga.gov/news> (RLA kickoff media advisory and results release; [turns away automatic capture](../access.md); 2 saved copies)
- <https://www.fultoncountyga.gov/-/media/November-3-Election-notices/Notice-of-Risk-Limiting-Audit--1132026.pdf> (county count Nov 13-17; fetched regularly; 1 saved copy)
- <https://www.crawfordcountyga.org/notice-risk-limiting-audit-4/> (county count Nov 13; fetched regularly; 9 saved copies)
- <https://www.gwinnettcounty.com/documents/d/gwinnett-county/notice-november-3-general-special-election-risk-limiting-ballot-image-audit?download=true> (county RLA notice: starts Nov 12, 12 pm; fetched regularly; 1 saved copy)
- <https://forsythco.b-cdn.net/app/uploads/2026/11/Public-Notice-of-RLA-11-03-26-General-General-Election-Special-Elections-UA-1.pdf> (county RLA notice: starts Nov 12, 1 pm; fetched regularly; 1 saved copy)
- <https://www.forsythco.com/government/departments/voter-registrations-elections/current-upcoming-elections/> (RLA results to be posted here; fetched regularly; 8 saved copies)
- <https://www.augustaga.gov/m/newsflash/Home/Detail/4291> (county RLA notice: starts Nov 13, 9 am; fetched regularly; 14 saved copies)
- <https://www.cobbcounty.gov/news/cobb-county-certifies-results-november-3-general-electionspecial-election> (audits Nov 13, 16, 17; enhanced ballot-image audit; fetched regularly; 1 saved copy)
- <https://www.claytoncountyga.gov/news/risk-limiting-audit-november-3-2026-general-election/> (county RLA notice: starts Nov 12, 12 pm; [turns away automatic capture](../access.md); 0 saved copies)
- <https://forsythco.b-cdn.net/app/uploads/2026/11/Public-Notice-of-Audit-Results-11-17-2026-with-links-UA-rev.pdf> (RLA results notice, posted Nov 17; fetched regularly; 1 saved copy)
- <https://www.forsythco.com/app/uploads/2026/11/11-13-2026-RLA-Totals-of-11-03-26-General-Election-and-Special-Elections.pdf> (breakdown of RLA hand-count results; fetched regularly; 1 saved copy)
- <https://www.forsythco.com/app/uploads/2026/11/11-03-26-RLA.-SOS-selected-Batches-Tally-Sheets.pdf> (audit board tally sheets, SOS-selected batches; fetched regularly; 1 saved copy)
- <https://www.forsythco.com/app/uploads/2026/11/11-03-26-RLA-BRE-selected-Batch-Tally-Sheet-1.pdf> (audit board tally sheet, batch chosen by the county board; fetched regularly; 1 saved copy)
- <https://www.cobbcounty.gov/news/cobb-county-post-election-audits-verify-november-3-election-results> (Cobb County release: RLA and ballot image audit results; fetched regularly; 1 saved copy)
- <https://www.crawfordcountyga.org/notice-risk-limiting-audit-results/> (Crawford County notice: RLAs complete Nov 19; fetched regularly; 6 saved copies)
- <https://sos.ga.gov/news/historic-number-risk-limiting-audits-confirm-election-outcomes> (SOS release: RLAs confirm outcomes; [turns away automatic capture](../access.md); 0 saved copies)
- <https://sos.ga.gov/page/ballot-image-audit> (Georgia's ballot image audit page (refuses scripts); [turns away automatic capture](../access.md); 0 saved copies)

## In the news

Articles and posts from the site's [news log](../news.md), newest first. They are leads, not evidence: the dates above rest on official sources where we have them.

- 2026-12-23 · Atlanta Journal-Constitution: [Georgia should move to hand-marked paper ballots, report says](https://www.ajc.com/politics/2026/12/georgia-should-move-to-hand-marked-paper-ballots-report-says/)
- 2026-12-10 · Georgia Secretary of State: [University of Georgia Poll Finds Smooth Voting Experience for 99% of Georgians; Voters ...](https://sos.ga.gov/news/university-georgia-poll-finds-smooth-voting-experience-99-georgians-voters-praise-election)
- 2026-12-05 · Metro Atlanta CEO: [Raffensperger Releases Additional Statewide Audit Confirming Every Election Outcome](https://metroatlantaceo.com/news/2026/12/raffensperger-releases-additional-statewide-audit-confirming-every-election-outcome/)
- 2026-12-05 · WRDW: [State audit confirms results from Georgia general election - WRDW](https://www.wrdw.com/2026/12/04/state-audit-confirms-results-georgia-general-election/)
- 2026-12-04 · Georgia Secretary of State: [Raffensperger Releases Additional Statewide Audit Confirming Every Election Outcome](https://sos.ga.gov/news/raffensperger-releases-additional-statewide-audit-confirming-every-election-outcome)
- 2026-12-04 · WJCL: [Statewide audit results: Georgia's Secretary of State says election officials held up their end - WJCL](https://www.wjcl.com/article/georgia-election-audit-results-raffensperger/74602934)
- 2026-12-04 · WNEG: [Raffensperger releases Additional Statewide Audit confirming Every Election Outcome](https://wnegradio.com/raffensperger-releases-additional-statewide-audit-confirming-every-election-outcome/)
- 2026-11-30 · WNEG: [Historic Number of Risk-Limiting Audits Confirm Election Outcomes - WNEG](https://wnegradio.com/historic-number-of-risk-limiting-audits-confirm-election-outcomes/)
- 2026-11-30 · American Greatness: [The Case for Full Forensic Audits of the 2026 Midterms › American Greatness](https://amgreatness.com/2026/11/30/the-case-for-full-forensic-audits-of-the-2026-midterms/)
- 2026-11-21 · Georgia Secretary of State: [Historic Number of Risk-Limiting Audits Confirm Election Outcomes \| Georgia Secretary of State](https://sos.ga.gov/news/historic-number-risk-limiting-audits-confirm-election-outcomes)
- 2026-11-21 · Atlanta News First: [Record audits confirm Georgia midterm election results, officials say - Atlanta News First](https://www.atlantanewsfirst.com/2026/11/19/record-audits-confirm-georgia-midterm-election-results-officials-say/)
- 2026-11-21 · James Magazine: [Georgia completes election audits \| James Magazine Online](https://jamesmagazinega.com/2026/11/20/georgia-completes-election-audits/)
- 2026-11-18 · Cobb County Government: [Cobb County Post-Election Audits Verify November 3 Election Results](https://www.cobbcounty.gov/news/cobb-county-post-election-audits-verify-november-3-election-results)
- 2026-11-14 · YouTube: [Secretary of State's Office to perform 20 risk audits following election -](https://www.youtube.com/watch?v=3Xre_qB3wwo)
- 2026-11-14 · audits - YouTube: [Georgia election 2026: Secretary of State's Office runs record number of](https://www.youtube.com/watch?v=hvvA42n25TE)
- 2026-11-14 · audits - WSB-TV: [Georgia election 2026: Secretary of State's Office runs record number of](https://www.wsbtv.com/news/local/georgia-election-2026-secretary-states-office-runs-record-number-audits/CKIDV7DOEFEOXFLHFCZJKUJZ5U/)
- 2026-11-14 · Atlanta News First: [Georgia election officials to audit midterm results - Atlanta News First](https://www.cbs46.com/2026/11/12/georgia-election-officials-audit-midterm-results/)
- 2026-11-12 · 92.1 WLHR: [Secretary of State Kicks Off Risk-Limiting Audit With Dice Roll Today](https://921wlhr.com/secretary-of-state-kicks-off-risk-limiting-audit-with-dice-roll-today/)
- 2026-11-12 · Atlanta News First (via WCTV): [Georgia election officials to audit midterm results](https://www.wctv.tv/2026/11/12/georgia-election-officials-audit-midterm-results/)
- 2026-11-12 · @GaSecofState on X: [Georgia Secretary of State posts hashes of ballot manifests and machine-counted batch totals](https://x.com/GaSecofState/status/2120922270394982432)
- 2026-11-11 · Election: [Cobb County Certifies Results of November 3 General Election/Special](https://www.cobbcounty.gov/news/cobb-county-certifies-results-november-3-general-electionspecial-election)
- 2026-11-11 · Gwinnett County Board of Voter Registrations and Elections: [Notice of Risk Limiting and Ballot Image Audit, November 3, 2026 General Election & Special Election](https://www.gwinnettcounty.com/documents/d/gwinnett-county/notice-november-3-general-special-election-risk-limiting-ballot-image-audit?download=true)
- 2026-11-10 · WSB-TV: [Georgia's secretary of state touts vote audits ahead of midterms: 'We audit the fool out of it'](https://www.wsbtv.com/news/local/georgias-secretary-state-touts-vote-audits-ahead-midterms-we-audit-fool-out-it/UCIRZFQHSFGKXBJ3UJS3H5QAHI/)
- 2026-11-07 · Cobb County Government: [Unofficial vs. Official Election Results \| Cobb County Georgia](https://www.cobbcounty.gov/news/unofficial-vs-official-election-results)
- 2026-11-07 · 92.1 WLHR: [Franklin Board of Elections to Certify Elections Today](https://921wlhr.com/franklin-board-of-elections-to-certify-elections-today/)
- 2026-11-07 · Democracy Docket: [Georgia election chief probes 'unacceptable' tabulation delay that could flip key state House race](https://www.democracydocket.com/news-alerts/georgia-election-chief-probes-unacceptable-tabulation-delay-that-could-flip-key-state-house-race/)
- 2026-11-06 · Citizen Portal (AI summary of a Richmond County Board of Elections meeting): [Richmond County sets risk-limiting audit: dice roll Nov. 12, audits start Nov. 13](https://citizenportal.ai/articles/11902431/georgia/richmond-county/augusta-city/richmond-county-sets-risk-limiting-audit-dice-roll-nov-12-audits-start-nov-1)
- 2026-11-05 · WSB Radio: [Georgia breaks midterm voter turnout record with more than 4 million ballots cast](https://www.wsbradio.com/news/local/georgia-breaks-midterm-voter-turnout-record-with-more-than-4-million-ballots-cast/CWXO7AY5X5BLNGOL3JJQ4GZNEU/)
- 2026-11-05 · Yahoo: [Secretary of State Brad Raffensperger discusses what happens after Election Day](https://www.yahoo.com/news/videos/secretary-state-brad-raffensperger-discusses-065915572.html)
- 2026-10-26 · Georgia Secretary of State: [Anthropic AI Agent Accessed Publicly Available Information, Georgia Elections Remain Secure](https://sos.ga.gov/news/anthropic-ai-agent-accessed-publicly-available-information-georgia-elections-remain-secure)

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/GA.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/GA.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/GA.md)), the hand-written note this page is built from
- Official documents: [`evidence/GA/`](https://github.com/nealmcb/audit-results/tree/main/evidence/GA/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/GA)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Captures of https://sos.ga.gov/page/elections-audit-information: [`captures/ga-sos-audit-information/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-sos-audit-information/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-sos-audit-information)), dated copies, one per change
- Captures of https://sos.ga.gov/news: [`captures/ga-sos-news/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-sos-news/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-sos-news)), dated copies, one per change
- Captures of https://www.fultoncountyga.gov/-/media/November-3-Election-notices/Notice-of-Risk-Limiting-Audit--1132026.pdf: [`captures/ga-fulton-rla-notice/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-fulton-rla-notice/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-fulton-rla-notice)), dated copies, one per change
- Captures of https://www.crawfordcountyga.org/notice-risk-limiting-audit-4/: [`captures/ga-crawford-rla-notice/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-crawford-rla-notice/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-crawford-rla-notice)), dated copies, one per change
- Captures of https://www.gwinnettcounty.com/documents/d/gwinnett-county/notice-november-3-general-special-election-risk-limiting-ballot-image-audit?download=true: [`captures/ga-gwinnett-rla-notice/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-gwinnett-rla-notice/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-gwinnett-rla-notice)), dated copies, one per change
- Captures of https://forsythco.b-cdn.net/app/uploads/2026/11/Public-Notice-of-RLA-11-03-26-General-General-Election-Special-Elections-UA-1.pdf: [`captures/ga-forsyth-rla-notice/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-forsyth-rla-notice/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-forsyth-rla-notice)), dated copies, one per change
- Captures of https://www.forsythco.com/government/departments/voter-registrations-elections/current-upcoming-elections/: [`captures/ga-forsyth-elections/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-forsyth-elections/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-forsyth-elections)), dated copies, one per change
- Captures of https://www.augustaga.gov/m/newsflash/Home/Detail/4291: [`captures/ga-richmond-rla-notice/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-richmond-rla-notice/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-richmond-rla-notice)), dated copies, one per change
- Captures of https://www.cobbcounty.gov/news/cobb-county-certifies-results-november-3-general-electionspecial-election: [`captures/ga-cobb-certification-release/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-cobb-certification-release/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-cobb-certification-release)), dated copies, one per change
- Captures of https://forsythco.b-cdn.net/app/uploads/2026/11/Public-Notice-of-Audit-Results-11-17-2026-with-links-UA-rev.pdf: [`captures/ga-forsyth-rla-results-notice/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-forsyth-rla-results-notice/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-forsyth-rla-results-notice)), dated copies, one per change
- Captures of https://www.forsythco.com/app/uploads/2026/11/11-13-2026-RLA-Totals-of-11-03-26-General-Election-and-Special-Elections.pdf: [`captures/ga-forsyth-rla-totals/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-forsyth-rla-totals/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-forsyth-rla-totals)), dated copies, one per change
- Captures of https://www.forsythco.com/app/uploads/2026/11/11-03-26-RLA.-SOS-selected-Batches-Tally-Sheets.pdf: [`captures/ga-forsyth-rla-tally-sos/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-forsyth-rla-tally-sos/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-forsyth-rla-tally-sos)), dated copies, one per change
- Captures of https://www.forsythco.com/app/uploads/2026/11/11-03-26-RLA-BRE-selected-Batch-Tally-Sheet-1.pdf: [`captures/ga-forsyth-rla-tally-bre/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-forsyth-rla-tally-bre/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-forsyth-rla-tally-bre)), dated copies, one per change
- Captures of https://www.cobbcounty.gov/news/cobb-county-post-election-audits-verify-november-3-election-results: [`captures/ga-cobb-rla-results/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-cobb-rla-results/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-cobb-rla-results)), dated copies, one per change
- Captures of https://www.crawfordcountyga.org/notice-risk-limiting-audit-results/: [`captures/ga-crawford-rla-results/`](https://github.com/nealmcb/audit-results/tree/main/captures/ga-crawford-rla-results/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ga-crawford-rla-results)), dated copies, one per change
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

