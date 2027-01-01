---
layout: default
title: Pages that turn away automatic capture
---

<style>
  .wrapper { max-width: min(96vw, 1500px); }
  .access table { width: auto; font-size: 0.9em; }
  .access td, .access th { white-space: nowrap; padding: 3px 8px; }
  .access td:nth-child(2) { white-space: normal; min-width: 22em; }
</style>

# Pages that turn away automatic capture

This site keeps timestamped copies of the official pages where states and counties post their audit plans, data and results (see [Captures](captures.md)). A small program, our *capture script*, visits each watched page every 30 minutes, the way a web browser would but without a person at the keyboard, and saves a copy whenever the page changes. Copies made before an audit's random draw matter most: they show what the data being audited looked like before anyone knew which ballots would be checked.

## What we have found

Of the 93 pages we watch, **19 have turned the capture script away** at least once, and **8 turn it away every time**. Counting pages we tried during searches, sites in 15 states have done so: AZ, CA, CO, FL, GA, MD, MN, MT, NV, OH, OR, RI, SD, TX, WI. Of the watched pages, Cloudflare answers for 8, Imperva answers for 1, Sucuri answers for 1, and for 9 we could not tell which service.

Instead of the page, the site sends one of two things:

- **"403 Forbidden"**: a short refusal. (403 is the web's standard code for "you may not see this".)
- **A "verify you are human" page**: a check that a person in a browser passes automatically or with a click, but a program can't. The site reports success (HTTP 200), so these have to be recognized by their content.

## Why it happens

These sites put a security service such as Cloudflare, Imperva or Sucuri in front of their pages, to fend off floods of automated traffic, scrapers and attacks. The service guesses whether each visitor is a person, from signals like whether the visitor runs the page's scripts, how its software identifies itself and how often it returns. A program that fetches a page on a schedule fails those tests by design, however politely it behaves. As far as we can tell the blocking is a general setting for the whole site, not aimed at this project or at audit pages, and none of these pages needs a login. Our script fetches each page at most every 30 minutes, asks only whether it has changed, and never tries to get around a check.

## What we do instead

- **A person saves the page from an ordinary browser.** We have done this by hand and with Claude Cowork, an AI assistant that operates a real browser; such copies are marked "saved by hand" below and on [Captures](captures.md). They are only as frequent as someone's attention, so changes between visits can be missed.
- **Other copies of the same content**: email bulletins (Colorado and Texas send their releases through GovDelivery), news reprints, official social media posts, and the Internet Archive's [Wayback Machine](https://web.archive.org/).
- **Asking the office**: for the file itself, for a plain feed of updates, or for audit pages to be left open to archiving; and, where needed, a public records request.

## What it costs: one example from Texas

Texas counties must hand count a sample of ballots after the election and post the results. By December
31 we had found sixteen counties' reports for November 3 (see [Texas](states/TX.md)). We tested the
sixteen links that day with a simple script:

- **Twelve counties sent the file**: Bexar, Concho, Dallas, Denton, El Paso, Harris, Kendall, Lubbock,
  Montgomery, Tarrant, Travis and Walker. Harris and Travis use Cloudflare, so a site can have that
  protection and still serve its audit reports to everyone.
- **Four refused it**: Brazos, Hays, Johnson and Williamson. Their web sites refused it on other
  pages we tried too, so a script could not even find out that a report had been posted.

For those four, an AI assistant working in a real browser found the pages and saved three files, and
then its downloads stopped working. A volunteer had to fetch the rest by hand.

How a report is posted matters too. Tarrant County's is a single 495 MB PDF. Its first 25 pages are the
certification, in searchable text; the other 918 are scanned images with no text. Posting the
certification as its own small file, next to the scans, would help anyone on a phone or a slow connection,
and searchable text helps people who use screen readers.

## Post it once, and nobody has to ask

Running an audit is careful work, and the people who do it deserve credit for it. They get less than they
should when the results are hard to find. Every extra step means fewer people see the work, and
people who came to check, and perhaps to say thank you, leave frustrated instead. That does nothing for
confidence, trust or appreciation, on either side.

When election offices describe what makes this hard, they often point to outsiders: AI, bots, or people
who send request after request for records. Those burdens are real, but putting the records on the web is often part of
the cure.

### Records requests

Election offices have been flooded with public records requests since 2020, some of them copied from a
template and some apparently meant to disrupt. Others come from people who simply could not find a
record online. The U.S. Election Assistance Commission suggests an online "Public Records Reading Room" for
documents people often ask for, and says that by anticipating what the public needs, "election officials
can save valuable time for themselves and their constituents"
([EAC best practices](https://www.eac.gov/sites/default/files/electionofficials/Public_Records_Requests_Best_Practices_508.pdf)).
New Jersey's 2024 law calls for records to be posted on a public web site where feasible, and lets
officials direct requesters there
([CEIR](https://electioninnovation.org/wp-content/uploads/CEIR_Public-Records-Requests-Brief_June-2024.pdf)).

There is room to grow. In a 2024 national survey of local election officials, 83% favored charging extra
fees for unduly burdensome requests, while 48% favored posting commonly requested records online and 39%
were neutral
([Elections & Voting Information Center](https://www.pdx.edu/evic/blog/unduly-burdensome-public-records-requests-and-their-effects-local-election-officials)).
Posting won't stop every request, but an audit report on an open page is one that nobody needs to ask
for, and a link answers the next ten people who do.

### Artificial intelligence

Concern about artificial intelligence is now part of how election offices talk about their web sites. In
October 2026, Georgia's Secretary of State looked into an AI agent run by Anthropic and found that it had
reached only information that was already public. He also said of AI, "that is one of the things that
keeps us up at night"
([Georgia Public Broadcasting](https://www.gpb.org/news/2026/10/27/ai-company-anthropic-only-accessed-free-public-election-info-says-georgia-secretary)).
(This site is built with Claude, which Anthropic makes.)

Protecting voter registration systems and lookup tools from abuse is necessary, and attacks are real: on
Election Day an election office reported a failed attempt to break in to its online services
([Nextgov/FCW](https://www.nextgov.com/cybersecurity/2026/11/election-office-reports-failed-attempts-hack-its-online-services/417021/)).
Audit notices and results are different. They are published so that people will read, copy and check
them, and it does no harm if a program reads them too.

Refusing programs also turns away more than AI: archives, news alerts, researchers, and simple scripts
like ours, which uses no AI to fetch pages. And it can send voters who ask an AI assistant about an
election to older or less reliable sources.

Often nobody at the office chose this. None of the refusals we have seen gives AI as the reason, and
other surveys point to default settings:

- A check of 51 state and DC election sites on November 13, 2026 found that 16 turned away a simple AI
  agent, while only two states' published rules for robots blocked AI assistants in general. The authors
  note that AI services on a security company's approved list may still get through
  ([X1Y1](https://dev.to/x1y1co/can-an-ai-assistant-read-your-election-office-we-checked-all-50-states-dc-and-35-countries-4aa6)).
- A study of state and local .gov sites in October 2026 found 20 election offices whose rules shut out
  ChatGPT's search while letting Google in. Across all the governments it found doing this, about half
  had the identical file, apparently a web platform's default
  ([Josh Blackburn](https://joshblackburn.co/studies/ai-crawler-access/)).

## What election offices can do

- **Ask your web vendor** whether audit, results and public notice pages are behind a bot check, and have
  those pages exempted. Keep the protection on forms, logins and lookup tools.
- **Post audit notices, reports and worksheets as soon as they are final**, without waiting for a request,
  and when a request does bring out a record others may want, post that too.
- **If traffic is the worry, limit the rate** instead of refusing every program, or post the files where
  copying is welcome, such as a public file repository.
- **Post the summary as its own small, searchable file**, with the scans and any spreadsheet alongside.
- **Keep the address of each report stable**, and list all audit reports on one page.
- **Test it**: ask someone outside the office to download the report with a simple script.

## Help wanted

Most useful: people who can save a page from their own browser when it changes, such as the day results are expected to be posted, and send us the file. See [Help wanted](help-wanted.md).

## Watched pages that have turned the script away

<div class="table-scroll access" markdown="1">

| State | Page | What the site sent | Service | Turned away | First turned away | Saved by hand |
|---|---|---|---|---|---|---|
| [AZ](states/AZ.md) | [azsos.gov](https://azsos.gov/node/876): hand count before canvass | 403 "Forbidden" | Cloudflare | 196 of 197 fetches | Nov 10 | 1 |
| [CA](states/CA.md) | [sos.ca.gov](https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally/2026-november-general-election): California's county 1% manual tally reports for the 2026 general (52 of 58 posted Dec 17) | "verify you are human" page | not identified | every fetch | Dec 22 |  |
| [CA](states/CA.md) | [sos.ca.gov](https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally): SOS index of county 1% manual tally reports; the 2026 general section is expected with certification (counties by Dec 3, SOS Dec 11) | "verify you are human" page | not identified | 27 of 63 fetches | Dec 18 |  |
| [CO](states/CO.md) | [arapahoeco.gov](https://www.arapahoeco.gov/_assets_/plugins/revizeCalendar/calendar_data_handler.php?webspace=arapahoe&relative_revize_url=//cms2.revize.com&protocol=https:): county calendar event data: RLA Wed Nov 18, canvass Fri Nov 20 (events 351, 352) | 403 "Forbidden" | not identified | 56 of 242 fetches | Dec 3 |  |
| [GA](states/GA.md) | [sos.ga.gov](https://sos.ga.gov/page/ballot-image-audit): Georgia's ballot image audit page (refuses scripts) | 403 "Forbidden" | not identified | every fetch | Dec 22 |  |
| [GA](states/GA.md) | [claytoncountyga.gov](https://www.claytoncountyga.gov/news/risk-limiting-audit-november-3-2026-general-election/): county RLA notice: starts Nov 12, 12 pm | endless redirects (HTTP 307) | Sucuri | 111 of 112 fetches | Nov 12 |  |
| [GA](states/GA.md) | [sos.ga.gov](https://sos.ga.gov/page/elections-audit-information): RLA artifacts, hashes; kickoff expected Nov 12 | 403 "Forbidden" | Cloudflare | every fetch | Nov 10 | 2 |
| [GA](states/GA.md) | [sos.ga.gov](https://sos.ga.gov/news): RLA kickoff media advisory and results release | 403 "Forbidden" | Cloudflare | every fetch | Nov 10 | 2 |
| [GA](states/GA.md) | [sos.ga.gov](https://sos.ga.gov/news/historic-number-risk-limiting-audits-confirm-election-outcomes): SOS release: RLAs confirm outcomes | 403 "Forbidden" | Cloudflare | 35 of 36 fetches | Nov 20 |  |
| [MD](states/MD.md) | [elections.maryland.gov](https://elections.maryland.gov/elections/2026/2026_Election_Calendar.pdf): RLA contest selection Nov 23, due Dec 2 | 403 "Forbidden" | not identified | 2 of 229 fetches | Dec 9 |  |
| [MD](states/MD.md) | [elections.maryland.gov](https://elections.maryland.gov/voting_system/ballot_audit_plan.html): 2026 audit plan | 403 "Forbidden" | not identified | 1 of 231 fetches | Dec 10 |  |
| [MD](states/MD.md) | [elections.maryland.gov](https://elections.maryland.gov/voting_system/ballot_audit_plan_manual.html): RLA results and ceremony posting | 403 "Forbidden" | not identified | 1 of 235 fetches | Dec 10 |  |
| [MN](states/MN.md) | [sos.mn.gov](https://www.sos.mn.gov/elections-voting/how-elections-work/post-election-reviews/): selected precincts | "verify you are human" page | not identified | 111 of 229 fetches | Nov 13 |  |
| [MT](states/MT.md) | [sosmt.gov](https://sosmt.gov/elections/): State Board dice draw Nov 10-12 | 403 "Forbidden" | Cloudflare | every fetch | Nov 10 | 1 |
| [NV](states/NV.md) | [nvsos.gov](https://www.nvsos.gov/elections/election-information/2026-election-information): 2026 election information page, which links each election's RLA certificate (the old RLA page is gone) | "verify you are human" page | Imperva | 109 of 226 fetches | Nov 13 |  |
| [RI](states/RI.md) | [elections.ri.gov](https://elections.ri.gov/elections/risk-limiting-audit-center): targets by Nov 13; seed ceremony | 403 "Forbidden" | Cloudflare | every fetch | Nov 10 | 2 |
| [SD](states/SD.md) | [sdsos.gov](https://sdsos.gov/elections-voting/election-resources/election-history/2026/): South Dakota's 2026 election history: audit certificates | 403 "Forbidden" | not identified | every fetch | Dec 22 |  |
| [TX](states/TX.md) | [sos.texas.gov](https://www.sos.texas.gov/elections/): RLA seed event notice | 403 "Forbidden" | Cloudflare | 157 of 218 fetches | Nov 10 |  |
| [WI](states/WI.md) | [elections.wi.gov](https://elections.wi.gov/2026-audit): WEC 2026 post-election voting equipment audit: selection list, then results (node/11791 was the 2024 notice) | 403 "Forbidden" | Cloudflare | every fetch | Nov 10 | 2 |

</div>

## Other pages that turned us away

Found during searches; not watched on a schedule.

<div class="table-scroll access" markdown="1">

| State | Page | What the site sent | Service |
|---|---|---|---|
| [FL](states/FL.md) | [colliervotes.gov](https://www.colliervotes.gov/DocumentCenter/View/1973/2026-General-Canvassing-Board-Calendar-PDF): Collier County canvassing board calendar | 403 "Forbidden" | not identified |
| [GA](states/GA.md) | [sos.ga.gov](https://sos.ga.gov/news/raffensperger-releases-additional-statewide-audit-confirming-every-election-outcome): Georgia's ballot image audit release | 403 "Forbidden" | Cloudflare |
| [OH](states/OH.md) | [lucascountyohiovotes.gov](https://www.lucascountyohiovotes.gov/public_notices/index.php): Lucas County Board of Elections public notices | 403 "Forbidden" | Cloudflare |
| [OR](states/OR.md) | [sos.oregon.gov](https://sos.oregon.gov/voting/pages/current-election.aspx): Oregon current-election page | connection reset | not identified |
| [TX](states/TX.md) | [elections.brazoscountytx.gov](https://elections.brazoscountytx.gov/wp-content/uploads/2026/11/PEHCA-certification-Nov2026.pdf): Brazos County's hand count audit certification | 403 "Forbidden" | Cloudflare |
| [TX](states/TX.md) | [hayscountytx.gov](https://www.hayscountytx.gov/DocumentCenter/View/5652/PEHCA-Summary-and-Certification-20261103-General): Hays County's hand count audit certification | 403 "Forbidden" | Cloudflare |
| [TX](states/TX.md) | [johnsoncountytx.org](https://www.johnsoncountytx.org/home/showpublisheddocument/21850/639329239573000000): Johnson County's hand count audit certification | 403 "Forbidden" | Akamai |
| [TX](states/TX.md) | [wilcotx.gov](https://www.wilcotx.gov/DocumentCenter/View/23066/November-3-2026-PECHA-Summary-and-Certification-14-11f): Williamson County's hand count audit certification | 403 "Forbidden" | Cloudflare |

</div>

