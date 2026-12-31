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
We have found four counties' certifications so far:

| County | Finished | Third contest | Ballots counted by hand | Differences |
|---|---|---|---|---|
| [Dallas](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/dallas-county-2026-general-hand-count-audit.pdf) | Dec 16 | County Judge | 24,102 from 3 early voting sites, 5 election day sites and 8 mail precincts | none |
| [Travis](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/travis-county-2026-general-hand-count-audit.pdf) | Nov 20 | U.S. Representative, District 11 | 32,920 from 3 early voting sites, 3 election day sites and 3 mail precincts | none |
| [Walker](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/walker-county-2026-general-hand-count-audit.pdf) | Dec 4 | State Representative, District 12 | 17,502 from 1 early voting site, 3 election day sites and 3 mail precincts | none |
| [Concho](https://github.com/nealmcb/audit-results/blob/main/evidence/TX/concho-county-2026-general-hand-count-audit.pdf) | Nov 16 | U.S. Representative, District 11 | 3 precincts, all methods of voting | one line, apparently a typing error |

The ballot totals are our sums of the votes, undervotes and overvotes on each form. Concho's form
gives Ken Paxton 44 machine-counted votes and 4 hand-counted votes on election day in precinct 407;
every other line matches, so the 4 looks like a 44 with a digit missing.

| Contest | Winner | Margin |
|---|---|---|
| U.S. Senator | James Talarico | 1,205,314 votes (11.2%) |
| Chief Justice, Supreme Court | Maggie Ellis | 483,164 votes (4.9%) |
| Dallas County Judge | Clay Jenkins | 309,165 votes (40.3%) |
| U.S. Representative, District 11 | August Pfluger | 44,315 votes (18.9%) |
| State Representative, District 12 | Trey Wharton | 29,469 votes (40.5%) |

The margins below the first are computed from the vote totals given by Wikipedia
([Chief Justice](https://en.wikipedia.org/wiki/2026_Texas_Supreme_Court_election),
[Dallas County](https://en.wikipedia.org/wiki/2026_Dallas_County_elections),
[Congress](https://en.wikipedia.org/wiki/2026_United_States_House_of_Representatives_elections_in_Texas),
[State House](https://en.wikipedia.org/wiki/2026_Texas_House_of_Representatives_election)).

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
