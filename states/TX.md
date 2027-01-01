---
layout: default
title: Texas
---


# Texas

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## Texas's first statewide risk-limiting audit: questions and answers

The November 3, 2026 general election is the first in which Texas runs a statewide risk-limiting
audit (RLA). A 2021 law, SB 598, required it for statewide contests in elections after August 31,
2026, and SB 827 of 2025 extended it to every county. These answers draw on the
Secretary of State's [November 16 release](https://www.sos.state.tx.us/about/newsreleases/2026/111626.shtml)
and the livestreamed seed meeting of November 18. Corrections are welcome.

### What is being audited?

The risk-limiting audit checks one contest: U.S. Senate. Separately, counties that count with
electronic equipment also do their usual post-election hand counts, which compare a sample of
hand-counted ballots with the machine totals for U.S. Senate, Chief Justice of the Supreme Court
and one local race each county chooses. Other contests on the ballot, such as Governor, are not
part of this year's risk-limiting audit.

### What does a risk-limiting audit check?

It checks that the reported winner of the audited contest is the one a full hand count of the paper
ballots would find. Randomly selected paper ballots are compared with the reported results, and the
audit keeps going until the evidence is strong enough, or until every ballot has been counted by
hand. A close contest needs more ballots than a wide one.

It does not check who was eligible to vote or the voter rolls. Those are covered by other checks,
including ballot accounting, which reconciles the ballots counted with the voters recorded as
voting.

### How were the ballots chosen?

On November 18 the Secretary of State rolled dice on a livestream to make a 20-digit random seed:
55781838668306731400. The audit software, Arlo, uses the seed to pick the ballots from each county's
ballot manifest, the list of how its paper ballots are stored. The same seed and the same manifests
always give the same selection, and a different seed gives a different one.

### Can anyone check the selection?

Yes, once the inputs are public. Arlo is open-source software from VotingWorks, a 501(c)(3)
nonprofit, and [its code](https://github.com/votingworks/arlo) is published, so anyone can see how it chooses ballots and measures risk. With the seed,
the ballot manifests and the list of ballots chosen, anyone can rerun the selection, or try another
seed and see that it picks different ballots.

### Can the public watch?

The seed meeting was livestreamed. The ballot retrieval and hand counts happen in the counties,
over the days after the seed; ask your county elections office whether and how you can observe.

### When are the results?

The audit finished on November 20. The Secretary of State's office emailed county election
officials that the 10% risk limit was met in the first round, with a measured risk under 1%, so no
second round was needed ([email](https://content.govdelivery.com/accounts/TXSOS/bulletins/4339384); [Arlo's audit
report](https://content.govdelivery.com/attachments/TXSOS/2026/11/20/file_attachments/3866638/audit-report-Texas-November-3-2026-General-Election-2026-11-20T1544Z.xlsx)). It was a ballot-polling audit of U.S.
Senator: 1,200 ballots were drawn from the manifests of all 254 counties and read by hand, giving
Paxton 494, Talarico 613 and Brown 20, with 7 ballots that couldn't be found counted for the loser,
as a risk-limiting audit should. Copies of the email and the report are in this site's
[evidence folder](https://github.com/nealmcb/audit-results/tree/main/evidence/TX).

The posted report is an Excel file that stores the random seed as a number, which rounds it to
55781838668306702000. The seed rolled on November 18 was 55781838668306731400. Publishing the seed
as text keeps every digit, so anyone can reproduce the sample.

#### What the 1,200 sampled ballot sheets showed

The manifests list ballot *sheets*, so some draws landed on a sheet of a multi-page ballot that
doesn't carry the Senate race. Per the report's sampled-ballot list:

| Result | Sheets |
|---|---|
| James Talarico | 613 |
| Ken Paxton | 494 |
| Ted Brown | 20 |
| Sheet without the U.S. Senate contest | 59 (Denton 30, Harris 13, Tarrant 11, Cameron 4, Comal 1) |
| Not found | 7 |
| Blank for U.S. Senate | 5 |
| Invalid write-in | 2 |

**The seven ballots not found** were counted as votes for the loser, as a risk-limiting audit
should, so a missing ballot can only make the audit harder to pass:

| County | Batch | Position in batch |
|---|---|---|
| Cameron | EV-Brownsville Public Library Box M2 31 | 959 |
| Cameron | EV-UTRGV Student Union Salon Jacaranda Box 2 | 318 |
| Harris | BBM Station 6 Tub 12 of 13 | 164 |
| Harris | BBM Station 8 Tub 3 of 14 | 1107 |
| Tarrant | SO-EV-City of Arlington South Service Center - (BTB0523) (Scan 2) | 2147 |
| Tarrant | same batch | 13724 |
| Tarrant | same batch | 13900 |

Three of the seven are in one Tarrant County batch. A ballot that can't be found where the
manifest says it is usually means the manifest's count or order doesn't match the container, so
each county's explanation of these would show whether its manifests need correcting before the
next audit.

**One ballot was replaced.** Dallas County's draw was ballot 141 in batch "V0083B-Ministerios
Charisma"; the audit board's comment reads "Per SOS ballot selection and location was changed.
Pulled ballot 408 in Location V0083A." (a Talarico vote). Publishing the reason for the change,
such as a manifest error found during retrieval, and how the replacement was chosen would let
observers confirm that the sample stayed random.

Tom Green County's board noted serial numbers for three ballots it audited (6378, 306 and 372).

### What did the counties' own hand counts find?

Separately from the risk-limiting audit, every county that counts ballots electronically hand-counts
all the ballots from a sample of early voting sites, election day sites and mail ballot precincts.
The Secretary of State picks the places and two of the contests, and the county picks a third
contested one. Each county must
[post the results on its own website](https://www.txaceo.org/new-blog/texas-county-election-officials-conduct-post-election-audits-to-verify-security-accuracy-of-2026-general-election).
We have found sixteen counties' certifications so far:

| County | Finished | Third contest | Ballots counted by hand | Differences |
|---|---|---|---|---|
| [Bexar](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/bexar-county-2026-general-hand-count-audit-certification-pages.pdf) | Dec 3 | Bexar Appraisal District Director, Place 1 | 26,435 from 3 early voting sites, 4 election day sites and 6 mail precincts | 16 lines (see below) |
| [Brazos](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/brazos-county-2026-general-hand-count-audit.pdf) | Nov 10 | Brazos County Commissioner, Precinct 4 | 28,613 from 3 early voting sites, 3 election day sites and 3 mail precincts | one ballot missing (see below) |
| [Concho](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/concho-county-2026-general-hand-count-audit.pdf) | Nov 16 | U.S. Representative, District 11 | 3 precincts, all methods of voting | one line (see below) |
| [Dallas](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/dallas-county-2026-general-hand-count-audit.pdf) | Dec 16 | Dallas County Judge | 24,102 from 3 early voting sites, 5 election day sites and 8 mail precincts | none |
| [Denton](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/denton-county-2026-general-hand-count-audit.pdf) | Dec 2 | Denton County Judge | 20,223 (places not listed) | none |
| [El Paso](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/el-paso-county-2026-general-hand-count-audit.pdf) | Nov 17 | El Paso County Judge | 17,826 from 3 early voting sites, 3 election day sites and 3 mail precincts | none |
| [Harris](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/harris-county-2026-general-hand-count-audit.pdf) | Nov 18 | Railroad Commissioner | 35,766 from 3 early voting sites, 7 election day sites and 13 mail precincts | none |
| [Hays](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/hays-county-2026-general-hand-count-audit.pdf) | Nov 10 | Hays County Criminal District Attorney | 29,286 from 3 early voting sites, 3 election day sites and 3 mail precincts | none |
| [Johnson](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/johnson-county-2026-general-hand-count-audit-certification-pages.pdf) | Dec 14 | Commissioner of Agriculture | 14,245 from 3 early voting sites, 3 election day sites and 3 mail precincts | 41 lines (see below) |
| [Kendall](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/kendall-county-2026-general-hand-count-audit.pdf) | Nov 10 | Kendall County Justice of the Peace, Precinct 1 | 20,760 from 1 early voting site, 3 election day sites and 3 mail precincts | none |
| [Lubbock](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/lubbock-county-2026-general-hand-count-audit.pdf) | Nov 18 | Lubbock Central Appraisal District Director, Place 1 | 7,778 from 3 early voting sites, 3 election day sites and 3 mail precincts | none |
| [Montgomery](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/montgomery-county-2026-general-hand-count-audit.pdf) | Dec 9 | Montgomery County Judge | 64,025 from 3 early voting sites, 3 election day sites and 3 mail precincts | none |
| [Tarrant](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/tarrant-county-2026-general-hand-count-audit-certification-pages.pdf) | Dec 2 | White Settlement City Council, Place 1 | 34,092 from 3 early voting sites, 3 election day sites and 6 mail precincts | none |
| [Travis](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/travis-county-2026-general-hand-count-audit.pdf) | Nov 20 | U.S. Representative, District 11 | 32,920 from 3 early voting sites, 3 election day sites and 3 mail precincts | none |
| [Walker](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/walker-county-2026-general-hand-count-audit.pdf) | Dec 4 | State Representative, District 12 | 17,502 from 1 early voting site, 3 election day sites and 3 mail precincts | none |
| [Williamson](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/williamson-county-2026-general-hand-count-audit.pdf) | Nov 13 | U.S. Representative, District 11 | 31,289 from 3 early voting sites, 3 election day sites and 3 mail precincts | 13 lines (see below) |

The ballot totals are our sums of the figures on each form, and are approximate for Bexar and Hays.
Twelve of the sixteen forms show exact matches or a single apparent typing error. The rest report
small differences:

- **Bexar:** the differences are all at two early voting sites. The largest for a candidate is 8
  votes (James Talarico, 8,859 by machine and 8,867 by hand at the Igo Branch Library), and the
  largest of all is 33 undervotes in the appraisal district contest there. The form gives no reason.
- **Brazos:** the hand count found one ballot fewer than the machine count at the Memorial Student
  Center, which the county reports as "Missing 1 ballot".
- **Concho:** the form gives Ken Paxton 44 machine-counted votes and 4 hand-counted votes on election
  day in precinct 407. Every other line matches, so the 4 looks like a 44 with a digit missing.
- **Johnson:** the largest difference is 9 votes (Maggie Ellis, 57 by machine and 66 by hand at the
  Rio Vista Civic Center). The county gives the reason as "Erroneously sorted, counted, or placed in
  another ballot can".
- **Williamson:** all but one of the differences are 1 or 2 votes. At one site the hand count gave
  James Talarico 2 more votes and found 2 fewer overvotes. The exception is the mail ballots of
  precinct 180, where the form gives Talarico 33 votes by machine and 23 by hand. The form gives no
  reasons.

Brazos and Johnson set a good example by publishing a reason next to each difference. Publishing what
was found when each one was looked into, such as where a missing ballot turned up, would make these
reports more useful still.

| Contest | Winner | Margin |
|---|---|---|
| U.S. Senator | James Talarico | 1,205,314 votes (11.2%) |
| Chief Justice, Supreme Court | Maggie Ellis | 483,164 votes (4.9%) |
| Dallas County Judge | Clay Jenkins | 309,165 votes (40.3%) |
| U.S. Representative, District 11 | August Pfluger | 44,315 votes (18.9%) |
| State Representative, District 12 | Trey Wharton | 29,469 votes (40.5%) |
| Bexar Appraisal District Director, Place 1 | Diana Arévalo | 106,414 votes (28.2%) |
| Brazos County Commissioner, Precinct 4 | Wanda J. Watson | 4,225 votes (31.6%) |
| Denton County Judge | Andy Eads | 5,647 votes (1.5%) |
| El Paso County Judge | Ricardo Samaniego | 80,673 votes (37.8%) |
| Railroad Commissioner | Jon Rosenthal | 683,530 votes (7.0%) |
| Hays County Criminal District Attorney | Alfonso Salazar | 29,109 votes (27.4%) |
| Commissioner of Agriculture | Clayton Tucker | 457,641 votes (4.7%) |
| Kendall County Justice of the Peace, Precinct 1 | Michele Van Stavern | 2,535 votes (44.8%) |
| Lubbock Central Appraisal District Director, Place 1 | Scott M. Dinger | 14,349 votes (19.2%) |
| Montgomery County Judge | Mark Keough | 78,539 votes (30.9%) |
| White Settlement City Council, Place 1 | results not found yet | |

The margin for U.S. Senator is from the risk-limiting audit report. The others are computed from
vote totals, some of them unofficial, in these sources: Wikipedia for
[Chief Justice](https://en.wikipedia.org/wiki/2026_Texas_Supreme_Court_election),
[Railroad Commissioner](https://en.wikipedia.org/wiki/2026_Texas_Railroad_Commissioner_election),
[Agriculture](https://en.wikipedia.org/wiki/2026_Texas_Commissioner_of_Agriculture_election),
[Congress](https://en.wikipedia.org/wiki/2026_United_States_House_of_Representatives_elections_in_Texas),
[State House](https://en.wikipedia.org/wiki/2026_Texas_House_of_Representatives_election) and
[Dallas County](https://en.wikipedia.org/wiki/2026_Dallas_County_elections); county results for
[Bexar](https://elections.bexar.gov/DocumentCenter/View/2168/November-3-2026-General-Election---Official-Results-PDF),
[Denton](https://results.enr.clarityelections.com/TX/Denton/127398/),
[El Paso](https://results.enr.clarityelections.com/TX/El_Paso/127348/),
[Kendall](https://results.enr.clarityelections.com/TX/Kendall/127404/),
[Lubbock](https://votelubbock.gov/wp-content/uploads/Cumulative-Results-11-10-2026-10-50-53-AM.pdf) and
[Montgomery](https://elections.mctx.org/results/2026_November_Cumulative_Report.pdf);
[WTAW](https://wtaw.com/latest-updates-2026-general-election-results/) for Brazos;
and [TXElectionResults](https://txelectionresults.com/2026-general-election/races/1285653) for Hays.

Wanted: the other counties' certifications, usually titled "Summary and Certification of
Post-Election Hand Count Audit Results" and posted with each county's election results.

### What would make the evidence even stronger?

A random sample is evidence about the records it was drawn from and compared with only if those
records were fixed before anyone knew which ballots would be picked. Once the seed is known, a
manifest or a batch total that can still change could be made to fit the sample. So the public
needs a way to confirm that the records were fixed first: publishing them, or their hashes,
before the seed is rolled. This is the idea behind
[Evidence-Based Elections](https://www.stat.berkeley.edu/~stark/Preprints/evidenceVote12.pdf)
(Stark and Wagner, 2012): an election should give convincing evidence that its outcome is right,
not ask to be trusted. Steps used in other states would let anyone confirm it independently:

- before the seed, publish each county's ballot manifest and the reported results the audit
  checks against, batch by batch or ballot by ballot (or at least their SHA-256 hashes), so it is
  clear the ballots were chosen from, and compared with, records fixed in advance;
- when the sample is drawn, publish the list of ballots or batches chosen in each county, so
  observers know what to watch for and anyone can reproduce the selection;
- with the report, publish each audited ballot's or batch's hand count, so anyone can compare it
  with the results published before the seed.

See [timestamping evidence](https://github.com/nealmcb/auditcenter/blob/main/observerfiles/evidence-timestamping.md)
for how observers can fix the evidence in time before an audit.

## 2026 audit dates

### Main audit period (Nov 10–24)

- **Wed Nov 18**: Secretary of State generates the RLA's random seed, livestreamed 2:30 pm CT (20:30 UTC) ([YouTube](https://www.youtube.com/live/aPkAeLzbxVg)); the contest audited is U.S. Senate. Seed: 55781838668306731400 (shown on the livestream as 55781 83866 83067 31400), 20 digits from dice rolls called out and repeated, rolled 20:33–20:37 UTC and read back at 20:38 UTC; the audit uses Arlo, and the Secretary of State's staff noted that anyone can run the same open-source software with the same seed to get the same selection ([livestream](https://www.youtube.com/live/aPkAeLzbxVg)). · _official ([SOS release, Nov 16](https://www.sos.state.tx.us/about/newsreleases/2026/111626.shtml))_. Texas's first statewide RLA. YouTube shows the start in each viewer's own time zone, e.g. 1:30 pm in Mountain time
- **Nov 19–20**: First statewide risk-limiting audit (SB 598 of 2021, as amended by SB 827 of 2025). · _official (SOS training deck)_. At the seed meeting the Secretary of State's office said counties do the audit over the next one to two days, pulling the selected ballots and reporting back, and that the results will be posted on the SOS website once reviewed
- **Fri Nov 20**: RLA of U.S. Senate completed: risk limit (10%) met in round 1, measured risk under 1% (p = 0.0048). A ballot-polling audit of 1,200 ballots drawn from all 254 counties: Paxton 494, Talarico 613, Brown 20, and 7 ballots not found, counted for the loser. · _official ([Secretary of State's email to county officials, Nov 20](https://content.govdelivery.com/accounts/TXSOS/bulletins/4339384), with [Arlo's audit report](https://content.govdelivery.com/attachments/TXSOS/2026/11/20/file_attachments/3866638/audit-report-Texas-November-3-2026-General-Election-2026-11-20T1544Z.xlsx); copies in the evidence folder)_. The report's "Total Ballots Cast", 10,722,383, is the number of ballot sheets in the manifests. In the posted spreadsheet the seed is stored as a number, which rounds it to 55781838668306702000; the seed rolled was 55781838668306731400

_Not yet confirmed by an official source:_

- Thu Nov 19: Cameron County reviews three races for the statewide audits, 9 am CT (15:00 UTC). · _news ([KRGV](https://www.krgv.com/news/cameron-county-elections-department-to-review-three-races-as-part-of-first-statewide-audit/))_.

### Full calendar, Nov 10 – Jan 2027

- **Nov 10**: Brazos County finished its hand count audit of U.S. Senator, Chief Justice and Brazos County Commissioner, Precinct 4; one ballot missing at one early voting site on about 28,600 ballots. · _official (county certification; [details](TX.md))_. <https://elections.brazoscountytx.gov/wp-content/uploads/2026/11/PEHCA-certification-Nov2026.pdf>
- **Nov 10**: Hays County finished its hand count audit of U.S. Senator, Chief Justice and Hays County Criminal District Attorney; no differences on about 29,300 ballots. · _official (county certification; [details](TX.md))_. <https://www.hayscountytx.gov/DocumentCenter/View/5652/PEHCA-Summary-and-Certification-20261103-General>
- **Nov 10**: Kendall County finished its hand count audit of U.S. Senator, Chief Justice and Kendall County Justice of the Peace, Precinct 1; no differences on about 20,800 ballots. · _official (county certification; [details](TX.md))_. <https://www.kendallcountytx.gov/DocumentCenter/View/4126>
- **Nov 13**: Williamson County finished its hand count audit of U.S. Senator, Chief Justice and U.S. Representative, District 11; small differences on 13 lines on about 31,300 ballots. · _official (county certification; [details](TX.md))_. <https://www.wilcotx.gov/DocumentCenter/View/23066/November-3-2026-PECHA-Summary-and-Certification-14-11f>
- **Nov 16**: Concho County finished its hand count audit of U.S. Senator, Chief Justice and U.S. Representative, District 11; all lines matched but one, apparently a typing error. · _official (county certification; [details](TX.md))_. <https://36-156-343districtcourts.org/upload/page/6111/2026/HANDCOUNT.pdf>
- **Nov 17**: El Paso County finished its hand count audit of U.S. Senator, Chief Justice and El Paso County Judge; no differences on about 17,800 ballots. · _official (county certification; [details](TX.md))_. <https://ep-county-elections-production.s3.amazonaws.com/documents/files/000/007/006/original/hand_count_cert_el_paso.pdf>
- **Nov 18**: RLA seed generated, 2:30 pm CT (20:30 UTC), livestreamed; U.S. Senate contest; seed 55781838668306731400. · _official_. <https://www.sos.state.tx.us/about/newsreleases/2026/111626.shtml>
- **Nov 18**: Harris County finished its hand count audit of U.S. Senator, Chief Justice and Railroad Commissioner; no differences on about 35,800 ballots. · _official (county certification; [details](TX.md))_. <https://www.harrisvotes.com/Portals/harrisvotes/Documents/Election-Reports/2026/Harris%20County%201126%20-%2014-11%20form%20-%20Summary%20and%20Results.pdf>
- **Nov 18**: Lubbock County finished its hand count audit of U.S. Senator, Chief Justice and Lubbock Central Appraisal District Director, Place 1; no differences on about 7,800 ballots. · _official (county certification; [details](TX.md))_. <https://votelubbock.gov/wp-content/uploads/Post-Election-Hand-Count-Audit-Certification-Lubbock-signed.pdf>
- **Nov 19–20**: First statewide risk-limiting audit (SB 598 of 2021, as amended by SB 827 of 2025). · _official_. <https://www.sos.texas.gov/elections/forms/seminar/2026/planning-risk-limiting-audits.pdf>
- **Nov 20**: Travis County finished its hand count audit of U.S. Senator, Chief Justice and U.S. Representative, District 11; no differences on 32,920 ballots. · _official (county certification; [details](TX.md))_. <https://votetravis.gov/wp-content/uploads/G26-Summary-Certification-of-PEHCA-Results.pdf>
- **Dec 2**: Denton County finished its hand count audit of U.S. Senator, Chief Justice and Denton County Judge; no differences on about 20,200 ballots. · _official (county certification; [details](TX.md))_. <https://assets01.aws.connect.clarityelections.com/Assets/Connect/RootPublish/denton-tx.connect.clarityelections.com/ElectionResults/2026/1126/November_3_2026__Summary_and_Certification_of_PEHCA_Results.pdf>
- **Dec 2**: Tarrant County finished its hand count audit of U.S. Senator, Chief Justice and White Settlement City Council, Place 1; no differences on about 34,100 ballots. · _official (county certification; [details](TX.md))_. <https://www.tarrantcountytx.gov/content/dam/main/elections/2026/1126/audit/SOS_PEHCA_Results.pdf>
- **Dec 3**: State canvass deadline; earliest hand count audit deadline. · _computed_. <https://capitol.texas.gov/tlodocs/89R/billtext/html/SB00827F.htm>
- **Dec 3**: Bexar County finished its hand count audit of U.S. Senator, Chief Justice and Bexar Appraisal District Director, Place 1; small differences on 16 lines on about 26,400 ballots. · _official (county certification; [details](TX.md))_. <https://elections.bexar.gov/DocumentCenter/View/2173/November-3-2026-Post-Election-Summary-and-Certification-Results-PDF>
- **Dec 4**: Walker County finished its hand count audit of U.S. Senator, Chief Justice and State Representative, District 12; no differences on 17,502 ballots. · _official (county certification; [details](TX.md))_. <https://www.co.walker.tx.us/egov/documents/1796658485_60435.pdf>
- **Dec 9**: Montgomery County finished its hand count audit of U.S. Senator, Chief Justice and Montgomery County Judge; no differences on about 64,000 ballots. · _official (county certification; [details](TX.md))_. <https://elections.mctx.org/results/2026_November_Post-Election_Hand_Count_Audit_Results.pdf>
- **Dec 14**: Johnson County finished its hand count audit of U.S. Senator, Chief Justice and Commissioner of Agriculture; small differences on 41 lines on about 14,200 ballots. · _official (county certification; [details](TX.md))_. <https://www.johnsoncountytx.org/home/showpublisheddocument/21850/639329239573000000>
- **Dec 16**: Dallas County finished its hand count audit of U.S. Senator, Chief Justice and County Judge; no differences on 24,102 ballots. · _official (county certification; [details](TX.md))_. <https://www.dallascountyvotes.org/wp-content/uploads/2026/12/Certification-of-Hand-Count-Dallas.pdf>

## Watched pages

- <https://www.sos.texas.gov/elections/forms/seminar/2026/planning-risk-limiting-audits.pdf> (first SB 827 RLA Nov 19-20; [turns away automatic capture](../access.md); 1 saved copy)
- <https://www.sos.texas.gov/elections/> (RLA seed event notice; fetched regularly; 1 saved copy)
- <https://www.sos.state.tx.us/about/newsreleases/2026/111626.shtml> (release: seed generated Nov 18, 2:30 pm CT; U.S. Senate; fetched regularly; 5 saved copies)
- <https://www.sos.state.tx.us/elections/fad/index.shtml> (SOS Audit Program page, where RLA results are expected; fetched regularly; 4 saved copies)

## In the news

Articles and posts from the site's [news log](../news.md), newest first. They are leads, not evidence: the dates above rest on official sources where we have them.

- 2026-12-11 · Newsweek: [Talarico and Hinojosa Midterm Margins: What Texas Audit, Final Count Reveal - Newsweek](https://www.newsweek.com/talarico-and-hinojosa-midterm-margins-what-texas-audit-final-count-reveal-12814008)
- 2026-11-30 · Texas Public Radio: [Democrats now hold slim majority on Texas State Board of Education after Audrey Young concedes](https://www.tpr.org/education/2026-11-23/democrats-now-hold-slim-majority-on-texas-state-board-of-education-after-audrey-young-concedes)
- 2026-11-30 · Texas Scorecard: [Texas' First 'Risk-Limiting Audit' Supports Talarico Win](https://texasscorecard.com/state/texas-first-risk-limiting-audit-supports-talarico-win/)
- 2026-11-22 · YouTube: [Cameron County Elections Department to review three races as part of first statewide audit](https://www.youtube.com/watch?v=7zGFkbmSd18)
- 2026-11-21 · Newsweek: [Texas Launches Audit of Senate Race Results after Democratic Sweep - Newsweek](https://www.newsweek.com/texas-launches-audit-of-senate-race-results-after-democratic-sweep-12744250)
- 2026-11-21 · KERA: [Texas Secretary of State launches first-of-its-kind audit of U.S. Senate election, newly required by state law](https://www.kera.org/2026/11/19/texas-secretary-of-state-launches-first-of-its-kind-audit-of-u-s-senate-election-newly-required-by-state-law/)
- 2026-11-21 · The Victoria Advocate: [Texas launches first statewide audit of election results \| The Victoria Advocate](https://victoriaadvocate.com/2026/11/19/texas-launches-first-statewide-audit-of-election-results/)
- 2026-11-21 · Yahoo: [Fact Check: Texas Election Audit Does NOT Just Look At Digital Images -- Secretary Of State Says](https://www.yahoo.com/news/articles/fact-check-texas-election-audit-054813345.html)
- 2026-11-21 · AlterNet: [Texas launches first-ever statewide Senate audit after GOP wipeout - Alternet.org](https://www.alternet.org/texas-senate-audit/)
- 2026-11-21 · Hoodline: [Texas Set to Hand-Count Ballots in Paxton-Talarico Race for First Statewide Audit](https://hoodline.com/2026/11/texas-set-to-hand-count-ballots-in-paxton-talarico-race-for-first-statewide-audit/)
- 2026-11-19 · Houston Public Media: [Texas Secretary of State launches first-of-its-kind audit of U.S. Senate election, newly ...](https://www.houstonpublicmedia.org/articles/news/politics/2026/11/18/567502/texas-secretary-of-state-launches-audit-of-u-s-senate-election/)
- 2026-11-19 · KRGV: [Cameron County Elections Department to review three races as part of first statewide audit](https://www.krgv.com/news/cameron-county-elections-department-to-review-three-races-as-part-of-first-statewide-audit/)
- 2026-11-19 · AOL.com: [Texas launches first statewide risk-limiting election audit - AOL](https://www.aol.com/articles/texas-launches-first-statewide-risk-202538000.html)
- 2026-11-19 · Colorado County Citizen: [Election Canvass - Colorado County Citizen](https://www.coloradocountycitizen.com/article/9337,election-canvass)
- 2026-11-18 · FOX 7 Austin: [Texas picks U.S. Senate race for first statewide ballot audit \| FOX 7 Austin](https://www.fox7austin.com/news/texas-picks-senate-race-first-statewide-ballot-audit)
- 2026-11-18 · Yahoo: [Paxton, Talarico race picked for audit as Texas adds scrutiny - Yahoo](https://www.yahoo.com/news/politics/articles/paxton-talarico-race-picked-audit-181206042.html)
- 2026-11-18 · Texas Border Business: [Texas Secretary of State Begins Mandated Election Audits Following Nov. 3 Vote](https://texasborderbusiness.com/texas-secretary-of-state-begins-mandated-election-audits-following-nov-3-vote/)
- 2026-11-18 · Crossroads Today: [Texas starts statewide election audits \| Local News \| crossroadstoday.com](https://www.crossroadstoday.com/news/local-news/texas-starts-statewide-election-audits/article_e30d2d8a-efcf-4ae3-bf9b-978993914bc4.html)
- 2026-11-18 · Yahoo: [Texas picks U.S. Senate race for first statewide ballot audit - Yahoo](https://www.yahoo.com/news/politics/articles/texas-picks-u-senate-race-185211295.html)
- 2026-11-17 · the Texas Secretary of State: [Texas Secretary of State Initiates Two Audits of the Nov. 3 Election as Prescribed by Law](https://www.sos.state.tx.us/about/newsreleases/2026/111626.shtml)
- 2026-11-10 · Crossroads Today: [Texas post-election audits begin](https://www.crossroadstoday.com/news/texas-post-election-audits-begin/article_56752332-0e54-4f71-a83e-db9741557839.html)

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/TX.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/TX.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/TX.md)), the hand-written note this page is built from
- Official documents: [`evidence/TX/`](https://github.com/nealmcb/audit-results/tree/main/evidence/TX/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/TX)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Captures of https://www.sos.texas.gov/elections/forms/seminar/2026/planning-risk-limiting-audits.pdf: [`captures/tx-rla-planning-deck/`](https://github.com/nealmcb/audit-results/tree/main/captures/tx-rla-planning-deck/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/tx-rla-planning-deck)), dated copies, one per change
- Captures of https://www.sos.texas.gov/elections/: [`captures/tx-elections-home/`](https://github.com/nealmcb/audit-results/tree/main/captures/tx-elections-home/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/tx-elections-home)), dated copies, one per change
- Captures of https://www.sos.state.tx.us/about/newsreleases/2026/111626.shtml: [`captures/tx-sos-rla-release-2026-11-16/`](https://github.com/nealmcb/audit-results/tree/main/captures/tx-sos-rla-release-2026-11-16/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/tx-sos-rla-release-2026-11-16)), dated copies, one per change
- Captures of https://www.sos.state.tx.us/elections/fad/index.shtml: [`captures/tx-sos-audit-program/`](https://github.com/nealmcb/audit-results/tree/main/captures/tx-sos-audit-program/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/tx-sos-audit-program)), dated copies, one per change
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

