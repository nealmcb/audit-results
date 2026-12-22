---
layout: default
title: California
---


# California

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

## The 1% manual tally

California's audit, the 1% manual tally (Elections Code § 15360), checks some of every contest. Each
county hand-tallies the ballots of 1% of its precincts, chosen at random after the polls close, or
1% of its precincts plus 1% of its vote-by-mail batches; then, for each contest not already in the
sample, it tallies one more precinct or batch where that contest appears. So every contest on every
ballot is hand-counted somewhere, and every county counts its own part of each state and federal
contest. The tally is not risk-limiting: how much of a contest is checked doesn't depend on its
margin, and a local contest may be checked in a single precinct. Counties must give at least five
days' public notice of the random selection and the tally, and report the results, every
discrepancy and how it was resolved, to the Secretary of State with the certified canvass.

### How many contests

The November 3, 2026 general election had 178 state and federal contests: 8 statewide offices, 14
propositions, 4 Board of Equalization districts, 52 U.S. House districts, 20 State Senate districts
and 80 Assembly districts. They were on the ballot in 1,692 county pieces, each of which its county
hand-tallied in part (Secretary of State's
[Statement of Vote](https://www.sos.ca.gov/elections/prior-elections/statewide-election-results/general-election-november-3-2026/statement-vote),
counted with `scripts/ca_manual_tally.py contests`). Local contests add many more: Ballotpedia
counted 458 local ballot measures
([Dec 15](https://news.ballotpedia.org/2026/12/15/california-voters-decided-on-578-local-ballot-measures-in-2026-the-second-lowest-total-for-an-even-numbered-year-in-a-decade/)),
and we have found no count of local candidate contests (city, county, school and special-district
offices).

### The county reports

The Secretary of State posted 52 counties' reports on December 17
([2026 general](https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally/2026-november-general-election));
copies, with hashes, are in the
[evidence folder](https://github.com/nealmcb/audit-results/tree/main/evidence/CA/manual-tally-2026-general).
Not posted as of December 22: Mariposa, Modoc, Riverside, Santa Barbara, Shasta and Yolo.

Each report is the Secretary of State's two-page form, sometimes with attachments: the method, the
notice and tally dates, the number of public observers, ballots counted and ballots hand-tallied,
precincts and batches in the election and in the sample, how the sample was drawn, and a
description of discrepancies and how each was resolved. A few attach results by precinct or batch
(Los Angeles lists each sampled box's ballot cards and variances), but none we have read gives the
hand and machine counts contest by contest, and we have not found contest-by-contest results, or any
statewide summary or analysis of the tallies, published anywhere.

### What the 52 reports show

We transcribed the forms (the typed entries aren't machine-readable text), so these figures may
contain reading errors; corrections are welcome.

- **Ballots hand-tallied:** 325,945 of the 12,411,785 ballots the reporting counties counted
  (2.6%): 64,423 of 1,747,740 polling-place and vote-center ballots (3.7%) and 261,522 of
  10,664,045 vote-by-mail ballots (2.5%). San Bernardino's report gives no totals and is left out;
  San Diego reports its vote-by-mail tally in ballot cards. County shares run from 0.6% (Kings) to
  42% (Inyo). Five counties hand-tallied no polling-place or vote-center ballots.
- **Method:** 33 counties used the two-part method (precincts plus vote-by-mail batches), 19 the
  one-part method.
- **Discrepancies:** 28 counties reported none. 22 reported some, adding up to about 58 votes where
  the reports give numbers; nearly all were traced to how ballots were marked or adjudicated (light
  or partial marks, cross-outs, adjudication choices). Six reports leave a discrepancy unresolved
  or don't say how it was resolved (see below).
- **Public observers:** 25 counties reported at least one member of the public observing in person
  (the most: Los Angeles 20, Orange 13, Fresno 10, Napa 8), and 26 reported none. Alameda and
  Santa Cruz livestreamed without counting viewers.

### Which ballots could be drawn

For a sample to check all the ballots, every precinct and batch has to be in the pool it is drawn
from. In eight counties the reports show a pool smaller than the total counted, usually because the
drawing came before all ballots were tabulated:

| County | Drawn from | Total reported | Not in the pool |
|---|---|---|---|
| Alameda | 2,888 batch tickets | 2,958 batches | 70 |
| Amador | 30 batches ("highest batch on draw day") | 56 batches | 26 |
| Contra Costa | 2,067 vote-by-mail batches (election night) | 3,749 batches | about 1,682 |
| Kings | 552 batches in the semifinal canvass | 916 batches | 364 |
| San Diego | 7,646 batches in the semi-official canvass | 11,009 batches | 3,363 |
| Sonoma | 1,614 batches | 3,516 batches | 1,902 |
| San Bernardino | mail ballots received within 7 days of Election Day | not stated | not stated |
| Stanislaus | 3,413 batches "scanned at time of draw" | not stated | not known |

Section 15360 lets counties tally the ballots of the semifinal official canvass, so a drawing soon
after Election Day leaves out ballots counted later. Nineteen counties drew by November 6, and only
Fresno reports a second drawing for batches tabulated afterward. Most of the other reports don't
say how big the pool was. Drawing again from the later batches, as Fresno did, or drawing after
tabulation ends, would let every ballot be checked, and publishing the list of precincts and
batches before the drawing would let anyone confirm what was eligible.

### Loose ends in the reports

Section 15360 asks each report to describe every discrepancy and how it was resolved. In six
reports, the discrepancy stands or its resolution isn't given:

- **Sutter**: two votes left out of the official results, a "No" on Proposition 4 on a ballot
  missed in inspection and a "Yes" on Proposition 37 adjudicated incorrectly.
- **Santa Clara**: precinct 3810 is missing 3 ballot cards (machine 561, hand count 558 for one
  candidate).
- **Humboldt**: the tally board read a vote on a ballot that officials had adjudicated as an
  overvote; review confirmed the original adjudication and the count was not changed.
- **Yuba**: a variance of 2, from a ballot-inspection error on two ballots with crossed-out marks,
  explained but not said to be corrected.
- **Inyo**: a few discrepancies from voter marking, described in an attachment that isn't posted;
  "no instances needed to be resolved" because none affected an outcome.
- **Marin**: differences in overvotes in several batches and contests, with no resolution given.

Five reports refer to attachments that aren't in the posted file: Inyo (its certification
describing the discrepancies), Orange (its variance report), Sierra (its selection sheet), Solano
(its report on the process) and Ventura (its notice and lists of precincts and batches). San
Bernardino's posted attachment has only its odd-numbered pages. Posting the complete reports would
fill these gaps.

### How the samples were drawn

The law requires precincts and batches "chosen at random", and counties describe many ways of
doing it: ten-sided dice, chips or tickets drawn from a drum, random-number websites (random.org,
calculator.net, wheelofnames.com, pickerwheel.com), and the election management system's own
"random sample" job (Napa, Lake, Santa Clara). Some descriptions leave room for choice: Lassen
wrote "Hand selected random precincts"; Glenn, "5 batches were chosen to Canvass all contests"; Plumas drew
precincts "that would equal an 8% manual tally"; Placer ran its random-number generator six times
and then rolled a die to pick which set to use. Tulare and Monterey pick a scanner first and then a
batch on it, which gives batches on lightly used scanners a better chance of being drawn. Ten
counties dated their public notice after Election Day.

The tally gives the most confidence when anyone can check that the sample was random and complete:
a public seed from dice rolled in public, a published method that turns the seed into the sample
(software such as [Arlo](https://www.voting.works/risk-limiting-audits) or a published sampler),
and the list of eligible precincts and batches published before the drawing. Then observers, in
person or online, can reproduce the sample for themselves.

## 2026 audit dates

### Full calendar, Nov 10 – Jan 2027

- **Dec 3**: County canvass deadline (1% manual tallies done before it). · _computed_. <https://www.sos.ca.gov/administration/news-releases-and-advisories/2026-news-releases-and-advisories/office-california-secretary-state-issues-unprocessed-ballot-report>
- **Dec 11**: SOS certification. · _official_. <https://www.sos.ca.gov/administration/news-releases-and-advisories/2026-news-releases-and-advisories/office-california-secretary-state-issues-unprocessed-ballot-report>
- **Thu Dec 17**: Secretary of State posts 52 counties' 1% manual tally reports for the general election (not yet: Mariposa, Modoc, Riverside, Santa Barbara, Shasta, Yolo). · _official (copies in the evidence folder)_. <https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally/2026-november-general-election>

## Watched pages

- <https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally> (SOS index of county 1% manual tally reports; the 2026 general section is expected with certification (counties by Dec 3, SOS Dec 11); [turns away automatic capture](../access.md); 1 saved copy)
- <https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally/2026-november-general-election> (California's county 1% manual tally reports for the 2026 general (52 of 58 posted Dec 17); [turns away automatic capture](../access.md); 0 saved copies)

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/CA.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/CA.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/CA.md)), the hand-written note this page is built from
- Official documents: [`evidence/CA/`](https://github.com/nealmcb/audit-results/tree/main/evidence/CA/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/CA)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Captures of https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally: [`captures/ca-1pct-manual-tally/`](https://github.com/nealmcb/audit-results/tree/main/captures/ca-1pct-manual-tally/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/ca-1pct-manual-tally)), dated copies, one per change
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

