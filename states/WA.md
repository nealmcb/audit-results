---
layout: default
title: Washington
---


# Washington

[← All states](index.md) · [Calendar](../calendar.md) · [Captures](../captures.md)

Washington runs ballot-comparison risk-limiting audits in Arlo, at a 5% risk limit, on November 19:
Supreme Court Justice Position 7 statewide in all 39 counties; Congressional District 1 in King and
Snohomish; and one contest each in Kitsap (Prosecuting Attorney), Spokane (Legislative District 6
State Representative Position 2), Thurston (Sheriff) and Whatcom (City of Bellingham Proposition
2026-06).

The Elections Division rolled the seed in public on Friday, November 6, and streamed it on YouTube
([recording](https://youtube.com/live/Jp2coFs32m8), unlisted). The captions, kept in
`evidence/WA/`, show the 20 dice called one at a time from about 23:02:50 to 23:04:20 UTC (YouTube
gives the stream's start as 23:02:09 UTC), and the read-back of the seed `04912937865602606747`,
which matches the one posted on the Secretary of State's site.

In the recording (each link starts a couple of seconds before the moment, as the captions lag the
speech):

- [0:37](https://www.youtube.com/watch?v=Jp2coFs32m8&t=35s) "Please begin rolling"; the first die is
  called at about 0:42
- [2:11](https://www.youtube.com/watch?v=Jp2coFs32m8&t=129s) the last die is called
- [2:13](https://www.youtube.com/watch?v=Jp2coFs32m8&t=131s) the seed is read back
- [2:38](https://www.youtube.com/watch?v=Jp2coFs32m8&t=156s) the contest draws begin; the statewide
  candidates are listed at about 3:24
- [5:28](https://www.youtube.com/watch?v=Jp2coFs32m8&t=326s) the statewide contest is drawn: Supreme
  Court Justice Position 7
- [6:00](https://www.youtube.com/watch?v=Jp2coFs32m8&t=358s) the congressional draw begins; District
  5 is left out at about 6:48
- [7:44](https://www.youtube.com/watch?v=Jp2coFs32m8&t=462s) Congressional District 1 is drawn
- [8:19](https://www.youtube.com/watch?v=Jp2coFs32m8&t=497s) Kitsap County's contests are listed;
  the Prosecuting Attorney is drawn at about 9:24
- [10:13](https://www.youtube.com/watch?v=Jp2coFs32m8&t=611s) Spokane County's contests are listed;
  Legislative District 6 is drawn at about 11:56
- [12:25](https://www.youtube.com/watch?v=Jp2coFs32m8&t=743s) Thurston County's contests are listed;
  the Sheriff is drawn at about 13:43
- [14:06](https://www.youtube.com/watch?v=Jp2coFs32m8&t=844s) Whatcom County's contests are listed;
  City of Bellingham Proposition 2026-06 is drawn at about 15:34
- [15:57](https://www.youtube.com/watch?v=Jp2coFs32m8&t=955s) the selections are summarized

The contests were then drawn by lot: the statewide contest from eight slips (three initiatives and
five Supreme Court positions), the congressional district from all districts except the 5th, and
one contest for each of the four counties from lists of their contests.

Reproducing the sample needs the counties' ballot manifests and cast vote records; we have asked
the Elections Division for them.

Wanted: the manifests and CVRs for the six audits, their upload times, and Arlo's sample lists.

## 2026 audit dates

### Main audit period (Nov 10–24)

- **Thu Nov 19**: County RLAs: Supreme Court Pos. 7 statewide, CD1, and four local contests. King County's starts at 9:00 am PT (17:00 UTC). · _official ([SOS audit page](https://www.sos.wa.gov/elections/data-research/election-technology/post-election-audits); King County's time from its [observing elections activities](https://kingcounty.gov/en/dept/elections/about-us/security-and-accountability/observing-elections-activities) page)_. Seed already rolled Fri Nov 6 (`04912937865602606747`, confirmed in the recording). Reproducing the sample needs the counties' manifests and CVRs, requested from the Elections Division on Nov 13

### Already happened (selections, seeds and draws)

- **Fri Nov 6**: Public dice roll, seed and contest selection, 3 pm PT (23:00 UTC), on YouTube; the 20 dice were called from about 23:02:50 to 23:04:20 UTC, then the contests were drawn by lot (statewide at about 23:07:41, CD1 at 23:09:55, then the four county contests). · _official ([recording](https://youtube.com/live/Jp2coFs32m8), captions)_.

### Full calendar, Nov 10 – Jan 2027

- **Nov 19**: County RLAs. · _official_. <https://www.sos.wa.gov/node/11554>
- **Nov 24**: County certification. · _computed_. <https://app.leg.wa.gov/RCW/default.aspx?cite=29A.60.190>
- **Dec 3**: State certification. · _computed_. <https://app.leg.wa.gov/RCW/default.aspx?cite=29A.60.250>

## Watched pages

- <https://www.sos.wa.gov/elections/data-research/election-technology/post-election-audits> (WA audit index; fetched regularly; 6 saved copies)
- <https://kingcounty.gov/en/dept/elections/about-us/security-and-accountability/observing-elections-activities> (King County's observing schedule: RLA Nov 19, 9:00 am; fetched regularly; 12 saved copies)

## Data and sources

The data and documents behind this page, in the site's public repository:

- The text above: [`state-notes/WA.md`](https://github.com/nealmcb/audit-results/blob/main/state-notes/WA.md) ([history](https://github.com/nealmcb/audit-results/commits/main/state-notes/WA.md)), the hand-written note this page is built from
- Official documents: [`evidence/WA/`](https://github.com/nealmcb/audit-results/tree/main/evidence/WA/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence/WA)), copies of the state's and counties' audit documents, with their sources and SHA-256 hashes in [`evidence/SOURCES.md`](https://github.com/nealmcb/audit-results/blob/main/evidence/SOURCES.md)
- Captures of https://www.sos.wa.gov/elections/data-research/election-technology/post-election-audits: [`captures/wa-post-election-audits/`](https://github.com/nealmcb/audit-results/tree/main/captures/wa-post-election-audits/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/wa-post-election-audits)), dated copies, one per change
- Captures of https://kingcounty.gov/en/dept/elections/about-us/security-and-accountability/observing-elections-activities: [`captures/wa-king-observing/`](https://github.com/nealmcb/audit-results/tree/main/captures/wa-king-observing/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/wa-king-observing)), dated copies, one per change
- Dates: [`calendar-source.md`](https://github.com/nealmcb/audit-results/blob/main/calendar-source.md) ([history](https://github.com/nealmcb/audit-results/commits/main/calendar-source.md)), the calendar's master table (this state's rows)
- Audited contests: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), every audited contest (this state's rows)
- News: [`news/news.jsonl`](https://github.com/nealmcb/audit-results/blob/main/news/news.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/news/news.jsonl)), the news log (items tagged with this state)

