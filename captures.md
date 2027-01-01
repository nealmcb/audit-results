---
layout: default
title: Captures
---


# Captures of state audit pages

Each watched page is fetched every 30 minutes until it goes quiet, then less often (at least every 12 hours; pages that refuse automated fetches, once a day). Requests are conditional, so an unchanged page may answer HTTP 304. A copy is kept whenever its content changes; the time is when we fetched it (UTC), and the sha256 identifies the exact bytes. Some sites turn away automatic fetches; their pages have to be saved by a person in a web browser (see [Pages that turn away automatic capture](access.md)).

## AZ: az-sos-hand-count

https://azsos.gov/node/876

hand count before canvass

Watched since 2026-11-10T15:17:39Z; fetched successfully until 2026-12-22T05:08:00Z, turned away since (HTTP 403, "Forbidden"); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T05:08:00Z | `d3e8ba3c9aa78c0f…` | [20261222T050800Z-browser.txt](captures/az-sos-hand-count/20261222T050800Z-browser.txt) |

## CA: ca-1pct-2026-general

https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally/2026-november-general-election

California's county 1% manual tally reports for the 2026 general (52 of 58 posted Dec 17)

Watched since 2026-12-22T18:05:48Z. The site has turned away every automatic fetch (HTTP 200), so copies have to be saved by a person in a web browser; see [Pages that turn away automatic capture](access.md).

## CA: ca-1pct-manual-tally

https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally

SOS index of county 1% manual tally reports; the 2026 general section is expected with certification (counties by Dec 3, SOS Dec 11)

Watched since 2026-12-01T17:51:11Z; fetched successfully until 2026-12-17T22:06:00Z, turned away since (HTTP 200); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-01T17:51:11Z | `9fe599982a68d5ce…` | [20261201T175111Z.html](captures/ca-1pct-manual-tally/20261201T175111Z.html) |

## CO: co-arapahoe-calendar-data

https://www.arapahoeco.gov/_assets_/plugins/revizeCalendar/calendar_data_handler.php?webspace=arapahoe&relative_revize_url=//cms2.revize.com&protocol=https:

county calendar event data: RLA Wed Nov 18, canvass Fri Nov 20 (events 351, 352)

Watched since 2026-11-17T01:29:58Z; fetched successfully until 2026-12-02T12:09:44Z, turned away since (HTTP 403, "Forbidden"); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-17T01:29:58Z | `cf1fdd85681b27dd…` | [20261117T012958Z.bin](captures/co-arapahoe-calendar-data/20261117T012958Z.bin) |
| 2026-11-30T20:27:34Z | `1a60b368cbf6ddd4…` | [20261130T202734Z.bin](captures/co-arapahoe-calendar-data/20261130T202734Z.bin) |

## CO: co-audit-center

https://www.sos.state.co.us/pubs/elections/auditCenter.html

RLA files: target contests, manifests, CVR hash values, seed (seed Nov 16)

Watched since 2026-11-13T20:01:55Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-13T20:01:55Z | `50cb8ef5c2f78f11…` | [20261113T200155Z.html](captures/co-audit-center/20261113T200155Z.html) |
| 2026-11-16T16:22:15Z | `966990375f300290…` | [20261116T162215Z.html](captures/co-audit-center/20261116T162215Z.html) |
| 2026-11-16T16:41:18Z | `2fea7052330a6f4a…` | [20261116T164118Z.html](captures/co-audit-center/20261116T164118Z.html) |
| 2026-11-16T20:58:16Z | `9f06311d8822b161…` | [20261116T205816Z.html](captures/co-audit-center/20261116T205816Z.html) |
| 2026-11-17T17:49:05Z | `075a3db202f53d10…` | [20261117T174905Z.html](captures/co-audit-center/20261117T174905Z.html) |
| 2026-11-18T22:24:01Z | `e7c6d05b343f2a5d…` | [20261118T222401Z.html](captures/co-audit-center/20261118T222401Z.html) |
| 2026-11-19T18:40:11Z | `1fb721b42867d61f…` | [20261119T184011Z.html](captures/co-audit-center/20261119T184011Z.html) |
| 2026-12-02T08:38:04Z | `16c6613f8cf53cf3…` | [20261202T083804Z.html](captures/co-audit-center/20261202T083804Z.html) |
| 2026-12-10T09:08:02Z | `afdc045d423d5c82…` | [20261210T090802Z.html](captures/co-audit-center/20261210T090802Z.html) |

## CO: co-boulder-results-release

https://content.govdelivery.com/accounts/COBOULDER/bulletins/43407ee

Boulder County results after RLA, Nov 24

Watched since 2026-11-30T20:29:03Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-30T20:29:03Z | `525f5b7f086a0cba…` | [20261130T202903Z.html](captures/co-boulder-results-release/20261130T202903Z.html) |

## CO: co-certification-release

https://content.govdelivery.com/accounts/COSOS/bulletins/431cd09

Colorado statewide certification release, Nov 27

Watched since 2026-11-30T20:29:01Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-30T20:29:01Z | `dbb448bf5131b61a…` | [20261130T202901Z.html](captures/co-certification-release/20261130T202901Z.html) |

## CO: co-rla-2026-general-batch-comparison

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/batchCountComparison.csv

ballot manifest and CVR batch comparison

Watched since 2026-11-16T22:47:27Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-16T22:47:27Z | `37edab875e746c92…` | [20261116T224727Z.csv](captures/co-rla-2026-general-batch-comparison/20261116T224727Z.csv) |

## CO: co-rla-2026-general-canonical-list

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/2026GeneralCanonicalList.csv

canonical list of contests and choices

Watched since 2026-11-16T22:47:36Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-16T22:47:36Z | `4bc21cf518d6be5e…` | [20261116T224736Z.csv](captures/co-rla-2026-general-canonical-list/20261116T224736Z.csv) |

## CO: co-rla-2026-general-complete-release

https://content.govdelivery.com/accounts/COSOS/bulletins/431cb69

release: statewide RLA complete Nov 19

Watched since 2026-11-19T22:47:35Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-19T22:47:35Z | `dd901977a079da47…` | [20261119T224735Z.html](captures/co-rla-2026-general-complete-release/20261119T224735Z.html) |

## CO: co-rla-2026-general-contests

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/2026GeneralRLAContestList.xlsx

target contests

Watched since 2026-11-13T20:01:59Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-13T20:01:59Z | `880cc6b89dd81458…` | [20261113T200159Z.xlsx](captures/co-rla-2026-general-contests/20261113T200159Z.xlsx) |

## CO: co-rla-2026-general-contests-by-county

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/contestsByCounty.csv

contest IDs by county

Watched since 2026-11-16T22:47:29Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-16T22:47:29Z | `4412457d715dba73…` | [20261116T224729Z.csv](captures/co-rla-2026-general-contests-by-county/20261116T224729Z.csv) |

## CO: co-rla-2026-general-county-manifests

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/countyManifest.html

county ballot manifests

Watched since 2026-11-16T16:40:59Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-16T16:40:59Z | `844762b780ff3f69…` | [20261116T164059Z.html](captures/co-rla-2026-general-county-manifests/20261116T164059Z.html) |

## CO: co-rla-2026-general-county-tallies

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/tabulateCountyPlurality.csv

candidate vote totals by county

Watched since 2026-11-16T22:47:31Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-16T22:47:31Z | `44f717a5416236a7…` | [20261116T224731Z.csv](captures/co-rla-2026-general-county-tallies/20261116T224731Z.csv) |

## CO: co-rla-2026-general-risk-limit

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/riskLimit.html

risk-limit notice (3%)

Watched since 2026-11-13T20:01:57Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-13T20:01:57Z | `c02b1c75cb4eeeb7…` | [20261113T200157Z.html](captures/co-rla-2026-general-risk-limit/20261113T200157Z.html) |
| 2026-11-16T16:40:17Z | `2759d12f57a78419…` | [20261116T164017Z.html](captures/co-rla-2026-general-risk-limit/20261116T164017Z.html) |

## CO: co-rla-2026-general-round1-activityreport

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round1/activityReport.xlsx

audit activity report, round 1

Watched since 2026-11-18T22:47:56Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T22:47:56Z | `cd659b309e5e7ae5…` | [20261118T224756Z.xlsx](captures/co-rla-2026-general-round1-activityreport/20261118T224756Z.xlsx) |

## CO: co-rla-2026-general-round1-contest

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round1/contest.csv

contests list, round 1

Watched since 2026-11-18T22:47:48Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T22:47:48Z | `663cc14907c78272…` | [20261118T224748Z.csv](captures/co-rla-2026-general-round1-contest/20261118T224748Z.csv) |

## CO: co-rla-2026-general-round1-contestcomparison

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round1/contestComparison.csv

audit comparison report, round 1

Watched since 2026-11-18T22:47:53Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T22:47:53Z | <small>8ad8b93e747cb236<wbr>8465cd47665772a6<wbr>c89057bdad85aeb9<wbr>4bf173d9133c1559</small> | [20261118T224753Z.csv](https://github.com/nealmcb/auditcenter/blob/357c682a45367f1da2fc8faacbeb3d6717f150c8/2026/general/files/round1/contestComparison.csv) (identical copy elsewhere) |

## CO: co-rla-2026-general-round1-contestselection

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round1/contestSelection.csv

contest margins and CVR IDs, round 1

Watched since 2026-11-18T22:47:50Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T22:47:50Z | `b2539326ad10e807…` | [20261118T224750Z.csv](captures/co-rla-2026-general-round1-contestselection/20261118T224750Z.csv) |

## CO: co-rla-2026-general-round1-resultsreport

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round1/resultsReport.xlsx

audit results report, round 1

Watched since 2026-11-18T22:47:58Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T22:47:58Z | `021a30a7c959ba9c…` | [20261118T224758Z.xlsx](captures/co-rla-2026-general-round1-resultsreport/20261118T224758Z.xlsx) |

## CO: co-rla-2026-general-round1-stategeneral

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round1/stateGeneral.xlsx

state audit report, round 1

Watched since 2026-11-18T22:48:01Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T22:48:01Z | `2becb6871083382d…` | [20261118T224801Z.xlsx](captures/co-rla-2026-general-round1-stategeneral/20261118T224801Z.xlsx) |

## CO: co-rla-2026-general-round2-activityreport

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round2/activityReport.xlsx

audit activity report, round 2

Watched since 2026-11-19T18:47:43Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-19T18:47:43Z | `383d130e99b60b25…` | [20261119T184743Z.xlsx](captures/co-rla-2026-general-round2-activityreport/20261119T184743Z.xlsx) |

## CO: co-rla-2026-general-round2-contest

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round2/contest.csv

contests list, round 2

Watched since 2026-11-18T22:48:03Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T22:48:03Z | `69681810b8420a87…` | [20261118T224803Z.csv](captures/co-rla-2026-general-round2-contest/20261118T224803Z.csv) |

## CO: co-rla-2026-general-round2-contestcomparison

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round2/contestComparison.csv

audit comparison report, round 2

Watched since 2026-11-19T18:47:39Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-19T18:47:39Z | <small>edb71736deab1065<wbr>fa1975dc2a7df594<wbr>13f68ae3375cc894<wbr>670752717d6b106c</small> | [20261119T184739Z.csv](https://github.com/nealmcb/auditcenter/blob/357c682a45367f1da2fc8faacbeb3d6717f150c8/2026/general/files/round2/contestComparison.csv) (identical copy elsewhere) |

## CO: co-rla-2026-general-round2-contestselection

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round2/contestSelection.csv

contest margins and CVR IDs, round 2

Watched since 2026-11-18T22:48:06Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T22:48:06Z | `4eb106315f3f0052…` | [20261118T224806Z.csv](captures/co-rla-2026-general-round2-contestselection/20261118T224806Z.csv) |

## CO: co-rla-2026-general-round2-resultsreport

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round2/resultsReport.xlsx

audit results report, round 2

Watched since 2026-11-19T18:47:45Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-19T18:47:45Z | `0f6c5ef58147f672…` | [20261119T184745Z.xlsx](captures/co-rla-2026-general-round2-resultsreport/20261119T184745Z.xlsx) |

## CO: co-rla-2026-general-round2-stategeneral

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round2/stateGeneral.xlsx

state audit report, round 2

Watched since 2026-11-19T18:47:47Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-19T18:47:47Z | `fb58bd19e3d7a02f…` | [20261119T184747Z.xlsx](captures/co-rla-2026-general-round2-stategeneral/20261119T184747Z.xlsx) |

## CO: co-rla-2026-general-seed-notice

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/seedNotice.html

notice of random seed, with CORLA version

Watched since 2026-11-17T18:48:02Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-17T18:48:02Z | `fc7dffd727f775eb…` | [20261117T184802Z.html](captures/co-rla-2026-general-seed-notice/20261117T184802Z.html) |

## CO: co-rla-2026-general-seed-release

https://content.govdelivery.com/accounts/COSOS/bulletins/431c9c8

release giving the 20-digit seed rolled Nov 16

Watched since 2026-11-16T18:47:51Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-16T18:47:51Z | `3c32ec2c6b319b22…` | [20261116T184751Z.html](captures/co-rla-2026-general-seed-release/20261116T184751Z.html) |

## CO: co-rla-2026-general-tallies

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/tabulatePlurality.csv

candidate vote totals summary

Watched since 2026-11-16T22:47:34Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-16T22:47:34Z | `2f2692a178807162…` | [20261116T224734Z.csv](captures/co-rla-2026-general-tallies/20261116T224734Z.csv) |

## CO: co-rla-2026-general-upload-hashes

https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/uploadStatusCountyUploads.csv

upload status and county data file hash values

Watched since 2026-11-16T16:41:01Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-16T16:41:01Z | `773713f555ed98c8…` | [20261116T164101Z.csv](captures/co-rla-2026-general-upload-hashes/20261116T164101Z.csv) |

## CT: ct-sots-press-releases

https://portal.ct.gov/sots/press-releases/2026-press-releases

Secretary of the State releases: audit results, the RLA pilot

Watched since 2026-12-22T19:06:18Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T19:06:18Z | `bd3ed59f4493717a…` | [20261222T190618Z.html](captures/ct-sots-press-releases/20261222T190618Z.html) |
| 2026-12-22T19:36:58Z | `0588957e15fa04fa…` | [20261222T193658Z.html](captures/ct-sots-press-releases/20261222T193658Z.html) |
| 2026-12-22T20:07:22Z | `e7b30991d885f31a…` | [20261222T200722Z.html](captures/ct-sots-press-releases/20261222T200722Z.html) |
| 2026-12-22T20:37:37Z | `c6f6ff00433d3310…` | [20261222T203737Z.html](captures/ct-sots-press-releases/20261222T203737Z.html) |
| 2026-12-22T21:08:10Z | `e49c4cd537289266…` | [20261222T210810Z.html](captures/ct-sots-press-releases/20261222T210810Z.html) |
| 2026-12-22T21:38:24Z | `b80aa72ccc78bee0…` | [20261222T213824Z.html](captures/ct-sots-press-releases/20261222T213824Z.html) |
| 2026-12-22T22:08:28Z | `de715a8117c13d7a…` | [20261222T220828Z.html](captures/ct-sots-press-releases/20261222T220828Z.html) |
| 2026-12-22T22:38:35Z | `7b384eaee069257e…` | [20261222T223835Z.html](captures/ct-sots-press-releases/20261222T223835Z.html) |
| 2026-12-23T00:10:05Z | `e0a8f1501fb49b8d…` | [20261223T001005Z.html](captures/ct-sots-press-releases/20261223T001005Z.html) |
| 2026-12-23T00:40:13Z | `89ebc191c925ea9c…` | [20261223T004013Z.html](captures/ct-sots-press-releases/20261223T004013Z.html) |
| 2026-12-23T02:12:17Z | `2e1d898479d8947f…` | [20261223T021217Z.html](captures/ct-sots-press-releases/20261223T021217Z.html) |
| 2026-12-23T02:42:32Z | `9c73e005c892c16d…` | [20261223T024232Z.html](captures/ct-sots-press-releases/20261223T024232Z.html) |
| 2026-12-23T06:13:21Z | `8470de73c50947b4…` | [20261223T061321Z.html](captures/ct-sots-press-releases/20261223T061321Z.html) |
| 2026-12-23T09:44:01Z | `60caef0816cd25d5…` | [20261223T094401Z.html](captures/ct-sots-press-releases/20261223T094401Z.html) |
| 2026-12-23T10:14:04Z | `2fca7ffb5c2c0fd6…` | [20261223T101404Z.html](captures/ct-sots-press-releases/20261223T101404Z.html) |
| 2026-12-23T10:44:11Z | `ea05094264a6c090…` | [20261223T104411Z.html](captures/ct-sots-press-releases/20261223T104411Z.html) |
| 2026-12-23T12:15:27Z | `5a4405205a063bca…` | [20261223T121527Z.html](captures/ct-sots-press-releases/20261223T121527Z.html) |
| 2026-12-23T12:45:32Z | `6abf2c8b98e4c79e…` | [20261223T124532Z.html](captures/ct-sots-press-releases/20261223T124532Z.html) |
| 2026-12-23T16:17:26Z | `2171f479adcfb05e…` | [20261223T161726Z.html](captures/ct-sots-press-releases/20261223T161726Z.html) |
| 2026-12-23T17:47:51Z | `3f3c789ec4c5cbf6…` | [20261223T174751Z.html](captures/ct-sots-press-releases/20261223T174751Z.html) |
| 2026-12-23T18:17:55Z | `4bde385c3cc23fc2…` | [20261223T181755Z.html](captures/ct-sots-press-releases/20261223T181755Z.html) |
| 2026-12-23T19:48:10Z | `f517e98be421e7d7…` | [20261223T194810Z.html](captures/ct-sots-press-releases/20261223T194810Z.html) |
| 2026-12-23T20:18:17Z | `412862a525c28c30…` | [20261223T201817Z.html](captures/ct-sots-press-releases/20261223T201817Z.html) |
| 2026-12-23T20:48:21Z | `23fca0537a52d189…` | [20261223T204821Z.html](captures/ct-sots-press-releases/20261223T204821Z.html) |
| 2026-12-24T12:24:15Z | `5106ddc228a035f2…` | [20261224T122415Z.html](captures/ct-sots-press-releases/20261224T122415Z.html) |
| 2026-12-24T13:55:53Z | `c0a8372b8a4b075d…` | [20261224T135553Z.html](captures/ct-sots-press-releases/20261224T135553Z.html) |
| 2026-12-24T15:26:10Z | `5b9700cda6c9bf09…` | [20261224T152610Z.html](captures/ct-sots-press-releases/20261224T152610Z.html) |
| 2026-12-24T16:56:32Z | `e3a023301cbd7319…` | [20261224T165632Z.html](captures/ct-sots-press-releases/20261224T165632Z.html) |
| 2026-12-24T18:26:44Z | `b298dc95583a740e…` | [20261224T182644Z.html](captures/ct-sots-press-releases/20261224T182644Z.html) |
| 2026-12-24T18:56:51Z | `dadd8a2cee7906e3…` | [20261224T185651Z.html](captures/ct-sots-press-releases/20261224T185651Z.html) |
| 2026-12-24T19:26:57Z | `58b7ec191e8e4eec…` | [20261224T192657Z.html](captures/ct-sots-press-releases/20261224T192657Z.html) |
| 2026-12-24T19:57:03Z | `dbaf94509acde8fa…` | [20261224T195703Z.html](captures/ct-sots-press-releases/20261224T195703Z.html) |
| 2026-12-24T20:27:09Z | `bc734b1a2171cdef…` | [20261224T202709Z.html](captures/ct-sots-press-releases/20261224T202709Z.html) |
| 2026-12-24T20:57:13Z | `2e6820fc15850588…` | [20261224T205713Z.html](captures/ct-sots-press-releases/20261224T205713Z.html) |
| 2026-12-24T21:27:23Z | `0d5ac9db7230280b…` | [20261224T212723Z.html](captures/ct-sots-press-releases/20261224T212723Z.html) |
| 2026-12-25T00:58:56Z | `67e586aec97bc8ad…` | [20261225T005856Z.html](captures/ct-sots-press-releases/20261225T005856Z.html) |
| 2026-12-25T01:30:30Z | `24f5c7fcbf482da3…` | [20261225T013030Z.html](captures/ct-sots-press-releases/20261225T013030Z.html) |
| 2026-12-25T05:01:09Z | `a51662396aa988c6…` | [20261225T050109Z.html](captures/ct-sots-press-releases/20261225T050109Z.html) |
| 2026-12-25T05:31:17Z | `05832f858414c4f0…` | [20261225T053117Z.html](captures/ct-sots-press-releases/20261225T053117Z.html) |
| 2026-12-25T06:01:20Z | `ef645fa491dd892e…` | [20261225T060120Z.html](captures/ct-sots-press-releases/20261225T060120Z.html) |
| 2026-12-25T06:31:23Z | `8483ba5f885fbb4c…` | [20261225T063123Z.html](captures/ct-sots-press-releases/20261225T063123Z.html) |
| 2026-12-25T07:01:29Z | `3e319ee183e32029…` | [20261225T070129Z.html](captures/ct-sots-press-releases/20261225T070129Z.html) |
| 2026-12-25T07:31:35Z | `abf7b65348230069…` | [20261225T073135Z.html](captures/ct-sots-press-releases/20261225T073135Z.html) |
| 2026-12-25T15:05:01Z | `b447b30c74cbe87e…` | [20261225T150501Z.html](captures/ct-sots-press-releases/20261225T150501Z.html) |
| 2026-12-25T15:35:04Z | `66d1f6c80c38b5c6…` | [20261225T153504Z.html](captures/ct-sots-press-releases/20261225T153504Z.html) |
| 2026-12-26T04:34:07Z | `ace079798ab65909…` | [20261226T043407Z.html](captures/ct-sots-press-releases/20261226T043407Z.html) |
| 2026-12-26T05:04:29Z | `47e8915b961bb227…` | [20261226T050429Z.html](captures/ct-sots-press-releases/20261226T050429Z.html) |
| 2026-12-26T05:34:32Z | `319de8f73404214b…` | [20261226T053432Z.html](captures/ct-sots-press-releases/20261226T053432Z.html) |
| 2026-12-26T06:04:35Z | `4562a9612fb1d399…` | [20261226T060435Z.html](captures/ct-sots-press-releases/20261226T060435Z.html) |
| 2026-12-26T06:34:38Z | `1e1413706c182a12…` | [20261226T063438Z.html](captures/ct-sots-press-releases/20261226T063438Z.html) |
| 2026-12-26T07:04:42Z | `bcd5b19ac8059f3b…` | [20261226T070442Z.html](captures/ct-sots-press-releases/20261226T070442Z.html) |
| 2026-12-26T08:34:49Z | `a884ffd7a2fefeeb…` | [20261226T083449Z.html](captures/ct-sots-press-releases/20261226T083449Z.html) |
| 2026-12-26T10:04:56Z | `bee6810db473bb47…` | [20261226T100456Z.html](captures/ct-sots-press-releases/20261226T100456Z.html) |
| 2026-12-26T13:35:08Z | `8a652e82595d8e72…` | [20261226T133508Z.html](captures/ct-sots-press-releases/20261226T133508Z.html) |
| 2026-12-26T14:05:11Z | `f0d79d854ac60286…` | [20261226T140511Z.html](captures/ct-sots-press-releases/20261226T140511Z.html) |
| 2026-12-26T14:35:14Z | `68d163a76a7699eb…` | [20261226T143514Z.html](captures/ct-sots-press-releases/20261226T143514Z.html) |
| 2026-12-26T15:05:17Z | `42b903e24e5a4704…` | [20261226T150517Z.html](captures/ct-sots-press-releases/20261226T150517Z.html) |
| 2026-12-26T16:38:44Z | `0f78d5abed4eb54c…` | [20261226T163844Z.html](captures/ct-sots-press-releases/20261226T163844Z.html) |
| 2026-12-26T17:09:06Z | `772872ee00aff151…` | [20261226T170906Z.html](captures/ct-sots-press-releases/20261226T170906Z.html) |
| 2026-12-26T17:39:10Z | `5ad0e07a5d3c993d…` | [20261226T173910Z.html](captures/ct-sots-press-releases/20261226T173910Z.html) |
| 2026-12-26T18:09:16Z | `f778c1d5d44a4849…` | [20261226T180916Z.html](captures/ct-sots-press-releases/20261226T180916Z.html) |
| 2026-12-26T18:39:19Z | `5f490426a3a7658a…` | [20261226T183919Z.html](captures/ct-sots-press-releases/20261226T183919Z.html) |
| 2026-12-27T02:09:44Z | `19d9baefcdcfaee6…` | [20261227T020944Z.html](captures/ct-sots-press-releases/20261227T020944Z.html) |
| 2026-12-27T02:39:47Z | `bfb4984b6213ad07…` | [20261227T023947Z.html](captures/ct-sots-press-releases/20261227T023947Z.html) |
| 2026-12-27T03:09:50Z | `b16e3545fff09903…` | [20261227T030950Z.html](captures/ct-sots-press-releases/20261227T030950Z.html) |
| 2026-12-27T03:39:54Z | `dfc888daaf8a78d6…` | [20261227T033954Z.html](captures/ct-sots-press-releases/20261227T033954Z.html) |
| 2026-12-27T04:09:57Z | `33083edc93b9129c…` | [20261227T040957Z.html](captures/ct-sots-press-releases/20261227T040957Z.html) |
| 2026-12-27T04:43:32Z | `cf89bac2164ec1e2…` | [20261227T044332Z.html](captures/ct-sots-press-releases/20261227T044332Z.html) |
| 2026-12-27T05:13:54Z | `2ef96020e3d1c4a8…` | [20261227T051354Z.html](captures/ct-sots-press-releases/20261227T051354Z.html) |
| 2026-12-27T05:43:57Z | `42365a49592fd835…` | [20261227T054357Z.html](captures/ct-sots-press-releases/20261227T054357Z.html) |
| 2026-12-27T21:18:09Z | `6f83688191521be4…` | [20261227T211809Z.html](captures/ct-sots-press-releases/20261227T211809Z.html) |
| 2026-12-27T21:48:12Z | `e92fa304e94e4503…` | [20261227T214812Z.html](captures/ct-sots-press-releases/20261227T214812Z.html) |
| 2026-12-27T23:18:19Z | `5468c5771743b8f7…` | [20261227T231819Z.html](captures/ct-sots-press-releases/20261227T231819Z.html) |
| 2026-12-28T00:48:26Z | `e0d34fa5a11818cf…` | [20261228T004826Z.html](captures/ct-sots-press-releases/20261228T004826Z.html) |
| 2026-12-28T01:18:29Z | `1c32ff5d005d6d80…` | [20261228T011829Z.html](captures/ct-sots-press-releases/20261228T011829Z.html) |
| 2026-12-28T01:48:32Z | `7cc87f999fcd4474…` | [20261228T014832Z.html](captures/ct-sots-press-releases/20261228T014832Z.html) |
| 2026-12-28T17:26:36Z | `9127a75f50c7e32b…` | [20261228T172636Z.html](captures/ct-sots-press-releases/20261228T172636Z.html) |
| 2026-12-28T17:56:40Z | `50ea95ed9f1703c3…` | [20261228T175640Z.html](captures/ct-sots-press-releases/20261228T175640Z.html) |
| 2026-12-28T18:26:43Z | `51f6e565055e98a9…` | [20261228T182643Z.html](captures/ct-sots-press-releases/20261228T182643Z.html) |
| 2026-12-28T18:56:47Z | `37b0538951e4a36b…` | [20261228T185647Z.html](captures/ct-sots-press-releases/20261228T185647Z.html) |
| 2026-12-29T02:27:16Z | `448c2a7ff570947d…` | [20261229T022716Z.html](captures/ct-sots-press-releases/20261229T022716Z.html) |
| 2026-12-29T02:57:19Z | `96e27ecf6e067efc…` | [20261229T025719Z.html](captures/ct-sots-press-releases/20261229T025719Z.html) |
| 2026-12-29T10:31:37Z | `a59e17cf2436ccdc…` | [20261229T103137Z.html](captures/ct-sots-press-releases/20261229T103137Z.html) |
| 2026-12-29T11:01:40Z | `df36e25f3ca85621…` | [20261229T110140Z.html](captures/ct-sots-press-releases/20261229T110140Z.html) |
| 2026-12-29T12:31:49Z | `78d9f53c304ae568…` | [20261229T123149Z.html](captures/ct-sots-press-releases/20261229T123149Z.html) |
| 2026-12-29T14:02:00Z | `ec8c7256f342a180…` | [20261229T140200Z.html](captures/ct-sots-press-releases/20261229T140200Z.html) |
| 2026-12-29T14:32:04Z | `f1d493eff72ed2a0…` | [20261229T143204Z.html](captures/ct-sots-press-releases/20261229T143204Z.html) |
| 2026-12-29T15:02:08Z | `8bea6feff872aaac…` | [20261229T150208Z.html](captures/ct-sots-press-releases/20261229T150208Z.html) |
| 2026-12-29T15:32:12Z | `07f6a481e01e28ca…` | [20261229T153212Z.html](captures/ct-sots-press-releases/20261229T153212Z.html) |
| 2026-12-29T16:02:16Z | `c24fda56ce8e2128…` | [20261229T160216Z.html](captures/ct-sots-press-releases/20261229T160216Z.html) |
| 2026-12-29T19:59:36Z | `1b76bba0bc6cfeb7…` | [20261229T195936Z.html](captures/ct-sots-press-releases/20261229T195936Z.html) |
| 2026-12-29T20:29:40Z | `58e67c0d5dcd8d0d…` | [20261229T202940Z.html](captures/ct-sots-press-releases/20261229T202940Z.html) |
| 2026-12-29T20:59:43Z | `10d4af28d6e33a04…` | [20261229T205943Z.html](captures/ct-sots-press-releases/20261229T205943Z.html) |
| 2026-12-29T21:29:53Z | `9dc184555b68eeec…` | [20261229T212953Z.html](captures/ct-sots-press-releases/20261229T212953Z.html) |

## CT: ct-uconn-audit-reports

https://voter.engr.uconn.edu/audits-2/

UConn VoTeR Center's audit analyses

Watched since 2026-12-22T19:06:21Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T19:06:21Z | `d40a982dda9717ad…` | [20261222T190621Z.html](captures/ct-uconn-audit-reports/20261222T190621Z.html) |
| 2026-12-29T17:05:40Z | `1a0dce0ad682043a…` | [20261229T170540Z.html](captures/ct-uconn-audit-reports/20261229T170540Z.html) |

## DC: dc-2026-elections

https://www.dcboe.org/elections/2026-elections

DC Board of Elections 2026 page: audit notices, draw and tables

Watched since 2026-12-22T19:06:32Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T19:06:32Z | `ceb7b954c9903bf9…` | [20261222T190632Z.html](captures/dc-2026-elections/20261222T190632Z.html) |

## DC: dc-audit-selections

https://www.dcboe.org/getContentAsset/13a662ac-2a85-4d4a-9540-2de88e176abc/5ebbd046-860b-4ee1-81c8-43d0e3bc446e/GE2026_Election-Audit-selections_10022026_FINAL.pdf?language=en

audit Nov 21

Watched since 2026-11-10T15:17:44Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:44Z | `5afe172df10a2dad…` | [20261110T151744Z.pdf](captures/dc-audit-selections/20261110T151744Z.pdf) |

## DE: de-post-election-audits

https://elections.delaware.gov/elections/post_election_audits.html

Delaware's audit index: each county's phase minutes

Watched since 2026-12-22T19:06:16Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T19:06:16Z | `5fa2b5376eb05000…` | [20261222T190616Z.html](captures/de-post-election-audits/20261222T190616Z.html) |

## GA: ga-ballot-image-audit

https://sos.ga.gov/page/ballot-image-audit

Georgia's ballot image audit page (refuses scripts)

Watched since 2026-12-22T18:05:46Z. The site has turned away every automatic fetch (HTTP 403, "Forbidden"), so copies have to be saved by a person in a web browser; see [Pages that turn away automatic capture](access.md).

## GA: ga-clayton-rla-notice

https://www.claytoncountyga.gov/news/risk-limiting-audit-november-3-2026-general-election/

county RLA notice: starts Nov 12, 12 pm

Watched since 2026-11-12T05:25:03Z. The site has turned away every automatic fetch (HTTP 307, curl: (6) Could not resolve host: www.claytoncountyga.gov), so copies have to be saved by a person in a web browser; see [Pages that turn away automatic capture](access.md).

## GA: ga-cobb-certification-release

https://www.cobbcounty.gov/news/cobb-county-certifies-results-november-3-general-electionspecial-election

audits Nov 13, 16, 17; enhanced ballot-image audit

Watched since 2026-11-12T05:25:00Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-12T05:25:00Z | `b87ae4a6c0dd4fa1…` | [20261112T052500Z.html](captures/ga-cobb-certification-release/20261112T052500Z.html) |

## GA: ga-cobb-rla-results

https://www.cobbcounty.gov/news/cobb-county-post-election-audits-verify-november-3-election-results

Cobb County release: RLA and ballot image audit results

Watched since 2026-11-18T14:47:58Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T14:47:58Z | `7292061a86dd9c0a…` | [20261118T144758Z.html](captures/ga-cobb-rla-results/20261118T144758Z.html) |

## GA: ga-crawford-rla-notice

https://www.crawfordcountyga.org/notice-risk-limiting-audit-4/

county count Nov 13

Watched since 2026-11-10T15:16:52Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:16:52Z | `f5be44fd89856295…` | [20261110T151652Z.html](captures/ga-crawford-rla-notice/20261110T151652Z.html) |
| 2026-11-10T15:49:40Z | `40ae8bd725e2ac25…` | [20261110T154940Z.html](captures/ga-crawford-rla-notice/20261110T154940Z.html) |
| 2026-11-17T19:21:39Z | `c5e5125089c9fbab…` | [20261117T192139Z.html](captures/ga-crawford-rla-notice/20261117T192139Z.html) |
| 2026-11-17T19:52:33Z | `59c70325e74decf5…` | [20261117T195233Z.html](captures/ga-crawford-rla-notice/20261117T195233Z.html) |
| 2026-11-20T00:56:54Z | `b354b00b3a134ab8…` | [20261120T005654Z.html](captures/ga-crawford-rla-notice/20261120T005654Z.html) |
| 2026-12-11T23:20:10Z | `c2f6299f9a34a3fa…` | [20261211T232010Z.html](captures/ga-crawford-rla-notice/20261211T232010Z.html) |
| 2026-12-16T15:27:39Z | `030ff774189434b1…` | [20261216T152739Z.html](captures/ga-crawford-rla-notice/20261216T152739Z.html) |
| 2026-12-31T17:31:08Z | `8a4c03428ee5267f…` | [20261231T173108Z.html](captures/ga-crawford-rla-notice/20261231T173108Z.html) |
| 2026-12-31T21:04:44Z | `c3ee30174045f36c…` | [20261231T210444Z.html](captures/ga-crawford-rla-notice/20261231T210444Z.html) |

## GA: ga-crawford-rla-results

https://www.crawfordcountyga.org/notice-risk-limiting-audit-results/

Crawford County notice: RLAs complete Nov 19

Watched since 2026-11-20T02:47:53Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-20T02:47:53Z | `287382753720bfe3…` | [20261120T024753Z.html](captures/ga-crawford-rla-results/20261120T024753Z.html) |
| 2026-12-11T21:19:25Z | `30bbcb036fe93702…` | [20261211T211925Z.html](captures/ga-crawford-rla-results/20261211T211925Z.html) |
| 2026-12-11T21:49:43Z | `f8682484e22122a9…` | [20261211T214943Z.html](captures/ga-crawford-rla-results/20261211T214943Z.html) |
| 2026-12-16T13:57:28Z | `78823060686b0ea2…` | [20261216T135728Z.html](captures/ga-crawford-rla-results/20261216T135728Z.html) |
| 2026-12-31T17:33:45Z | `80b7473d831cbcd4…` | [20261231T173345Z.html](captures/ga-crawford-rla-results/20261231T173345Z.html) |
| 2026-12-31T21:04:49Z | `118424b23301b8c5…` | [20261231T210449Z.html](captures/ga-crawford-rla-results/20261231T210449Z.html) |

## GA: ga-forsyth-elections

https://www.forsythco.com/government/departments/voter-registrations-elections/current-upcoming-elections/

RLA results to be posted here

Watched since 2026-11-12T05:24:55Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-12T05:24:55Z | `d7d6acd24c358fcb…` | [20261112T052455Z.html](captures/ga-forsyth-elections/20261112T052455Z.html) |
| 2026-11-14T05:42:35Z | `d3b1f504b4df9275…` | [20261114T054235Z.html](captures/ga-forsyth-elections/20261114T054235Z.html) |
| 2026-11-17T22:26:54Z | `bc137bcbe571ce81…` | [20261117T222654Z.html](captures/ga-forsyth-elections/20261117T222654Z.html) |
| 2026-11-23T19:45:38Z | `e9366690ea36cc95…` | [20261123T194538Z.html](captures/ga-forsyth-elections/20261123T194538Z.html) |
| 2026-11-30T20:26:55Z | `dcdc446e44b15f89…` | [20261130T202655Z.html](captures/ga-forsyth-elections/20261130T202655Z.html) |
| 2026-12-14T21:43:27Z | `68bd0db8d420cf20…` | [20261214T214327Z.html](captures/ga-forsyth-elections/20261214T214327Z.html) |
| 2026-12-26T16:36:36Z | `5a02ac2090102bc6…` | [20261226T163636Z.html](captures/ga-forsyth-elections/20261226T163636Z.html) |
| 2026-12-28T20:26:54Z | `7cf6f0deb1e91b70…` | [20261228T202654Z.html](captures/ga-forsyth-elections/20261228T202654Z.html) |

## GA: ga-forsyth-rla-notice

https://forsythco.b-cdn.net/app/uploads/2026/11/Public-Notice-of-RLA-11-03-26-General-General-Election-Special-Elections-UA-1.pdf

county RLA notice: starts Nov 12, 1 pm

Watched since 2026-11-12T05:24:52Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-12T05:24:52Z | `74e1b92fae51225a…` | [20261112T052452Z.pdf](captures/ga-forsyth-rla-notice/20261112T052452Z.pdf) |

## GA: ga-forsyth-rla-results-notice

https://forsythco.b-cdn.net/app/uploads/2026/11/Public-Notice-of-Audit-Results-11-17-2026-with-links-UA-rev.pdf

RLA results notice, posted Nov 17

Watched since 2026-11-17T22:48:10Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-17T22:48:10Z | `b3f02c4a85e242d4…` | [20261117T224810Z.pdf](captures/ga-forsyth-rla-results-notice/20261117T224810Z.pdf) |

## GA: ga-forsyth-rla-tally-bre

https://www.forsythco.com/app/uploads/2026/11/11-03-26-RLA-BRE-selected-Batch-Tally-Sheet-1.pdf

audit board tally sheet, batch chosen by the county board

Watched since 2026-11-17T22:48:17Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-17T22:48:17Z | `3813dc1f07089a93…` | [20261117T224817Z.pdf](captures/ga-forsyth-rla-tally-bre/20261117T224817Z.pdf) |

## GA: ga-forsyth-rla-tally-sos

https://www.forsythco.com/app/uploads/2026/11/11-03-26-RLA.-SOS-selected-Batches-Tally-Sheets.pdf

audit board tally sheets, SOS-selected batches

Watched since 2026-11-17T22:48:15Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-17T22:48:15Z | `62d0fcfba901398a…` | [20261117T224815Z.pdf](captures/ga-forsyth-rla-tally-sos/20261117T224815Z.pdf) |

## GA: ga-forsyth-rla-totals

https://www.forsythco.com/app/uploads/2026/11/11-13-2026-RLA-Totals-of-11-03-26-General-Election-and-Special-Elections.pdf

breakdown of RLA hand-count results

Watched since 2026-11-17T22:48:12Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-17T22:48:12Z | `966b230e992e88dc…` | [20261117T224812Z.pdf](captures/ga-forsyth-rla-totals/20261117T224812Z.pdf) |

## GA: ga-fulton-rla-notice

https://www.fultoncountyga.gov/-/media/November-3-Election-notices/Notice-of-Risk-Limiting-Audit--1132026.pdf

county count Nov 13-17

Watched since 2026-11-10T15:16:50Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:16:50Z | `9fa3d5b57fd370d5…` | [20261110T151650Z.pdf](captures/ga-fulton-rla-notice/20261110T151650Z.pdf) |

## GA: ga-gwinnett-rla-notice

https://www.gwinnettcounty.com/documents/d/gwinnett-county/notice-november-3-general-special-election-risk-limiting-ballot-image-audit?download=true

county RLA notice: starts Nov 12, 12 pm

Watched since 2026-11-12T05:24:50Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-12T05:24:50Z | `f7f4885457e290af…` | [20261112T052450Z.pdf](captures/ga-gwinnett-rla-notice/20261112T052450Z.pdf) |

## GA: ga-richmond-rla-notice

https://www.augustaga.gov/m/newsflash/Home/Detail/4291

county RLA notice: starts Nov 13, 9 am

Watched since 2026-11-12T05:24:58Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-12T05:24:58Z | `48a3dfd357c0e490…` | [20261112T052458Z.html](captures/ga-richmond-rla-notice/20261112T052458Z.html) |
| 2026-11-16T18:26:30Z | `f9ae0e487592abd8…` | [20261116T182630Z.html](captures/ga-richmond-rla-notice/20261116T182630Z.html) |
| 2026-11-18T22:54:48Z | `821d3af3a4507c00…` | [20261118T225448Z.html](captures/ga-richmond-rla-notice/20261118T225448Z.html) |
| 2026-11-21T15:41:00Z | `e6fcacf5314146a5…` | [20261121T154100Z.html](captures/ga-richmond-rla-notice/20261121T154100Z.html) |
| 2026-11-21T19:19:42Z | `c0759d760c04fef9…` | [20261121T191942Z.html](captures/ga-richmond-rla-notice/20261121T191942Z.html) |
| 2026-11-23T19:45:41Z | `868286a746a4bd3b…` | [20261123T194541Z.html](captures/ga-richmond-rla-notice/20261123T194541Z.html) |
| 2026-11-30T20:26:58Z | `49b74c8fde44a1eb…` | [20261130T202658Z.html](captures/ga-richmond-rla-notice/20261130T202658Z.html) |
| 2026-12-02T12:09:39Z | `868286a746a4bd3b…` | [20261202T120939Z.html](captures/ga-richmond-rla-notice/20261202T120939Z.html) |
| 2026-12-02T15:40:21Z | `1becc12db78b61dc…` | [20261202T154021Z.html](captures/ga-richmond-rla-notice/20261202T154021Z.html) |
| 2026-12-03T07:14:21Z | `f687b86ecd7d4247…` | [20261203T071421Z.html](captures/ga-richmond-rla-notice/20261203T071421Z.html) |
| 2026-12-05T11:00:25Z | `53356d04f7ba7080…` | [20261205T110025Z.html](captures/ga-richmond-rla-notice/20261205T110025Z.html) |
| 2026-12-06T14:37:49Z | `eba0aee92159d656…` | [20261206T143749Z.html](captures/ga-richmond-rla-notice/20261206T143749Z.html) |
| 2026-12-07T18:25:12Z | `58b365e8572bafa7…` | [20261207T182512Z.html](captures/ga-richmond-rla-notice/20261207T182512Z.html) |
| 2026-12-16T11:56:13Z | `eba0aee92159d656…` | [20261216T115613Z.html](captures/ga-richmond-rla-notice/20261216T115613Z.html) |

## GA: ga-sos-audit-information

https://sos.ga.gov/page/elections-audit-information

RLA artifacts, hashes; kickoff expected Nov 12

Watched since 2026-11-10T15:16:45Z; fetched successfully until 2026-12-22T05:09:00Z, turned away since (HTTP 403, "Forbidden"); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:34:04Z | `a5c736916a083eb5…` | [20261110T153404Z-browser.html](captures/ga-sos-audit-information/20261110T153404Z-browser.html) |
| 2026-12-22T05:09:00Z | `3f73c434eef9f3ed…` | [20261222T050900Z-browser.txt](captures/ga-sos-audit-information/20261222T050900Z-browser.txt) |

## GA: ga-sos-news

https://sos.ga.gov/news

RLA kickoff media advisory and results release

Watched since 2026-11-10T15:16:48Z; fetched successfully until 2026-12-22T05:10:00Z, turned away since (HTTP 403, "Forbidden"); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:34:19Z | `398c4f56bcceaac4…` | [20261110T153419Z-browser.html](captures/ga-sos-news/20261110T153419Z-browser.html) |
| 2026-12-22T05:10:00Z | `b47dfa31f35fea32…` | [20261222T051000Z-browser.txt](captures/ga-sos-news/20261222T051000Z-browser.txt) |

## GA: ga-sos-rla-results-release

https://sos.ga.gov/news/historic-number-risk-limiting-audits-confirm-election-outcomes

SOS release: RLAs confirm outcomes

Watched since 2026-11-20T02:47:56Z. The site has turned away every automatic fetch (HTTP 403, "Forbidden", curl: (6) Could not resolve host: sos.ga.gov), so copies have to be saved by a person in a web browser; see [Pages that turn away automatic capture](access.md).

## ID: id-election-audits

https://voteidaho.gov/election-results/election-audits/

Idaho's audit reports (2026 general report posted by Nov 30)

Watched since 2026-12-22T18:05:36Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T18:05:36Z | `3328b09c0ae7c778…` | [20261222T180536Z.html](captures/id-election-audits/20261222T180536Z.html) |

## IN: in-vstop-bsu-reports

https://sites.bsu.edu/vstop/post-election-audits/audit-reports/

VSTOP's own audit reports page

Watched since 2026-12-22T19:06:27Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T19:06:27Z | `9dde3fd8d741aa0d…` | [20261222T190627Z.html](captures/in-vstop-bsu-reports/20261222T190627Z.html) |

## IN: in-vstop-rla-reports

https://www.in.gov/sos/elections/vstop/vstop-post-election-risk-limiting-audit-reports/

Indiana VSTOP post-election audit reports (2026 primary posted; general to come)

Watched since 2026-12-22T18:05:39Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T18:05:39Z | `f6d3976545ce4e75…` | [20261222T180539Z.html](captures/in-vstop-rla-reports/20261222T180539Z.html) |

## KS: ks-audit-dates-xlsx

https://kssos.org/elections/26elec/2026-General-Election-Post-Election-Audit-Dates.xlsx

county audit dates

Watched since 2026-11-10T15:19:31Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:19:31Z | `7b81042f1e64a9cf…` | [20261110T151931Z.xlsx](captures/ks-audit-dates-xlsx/20261110T151931Z.xlsx) |

## KS: ks-post-election-audit

https://kssos.org/elections/post-election-audit.html

county audit dates spreadsheet

Watched since 2026-11-10T15:17:24Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:24Z | `9f7921d81957d9a2…` | [20261110T151724Z.html](captures/ks-post-election-audit/20261110T151724Z.html) |

## MD: md-2026-calendar

https://elections.maryland.gov/elections/2026/2026_Election_Calendar.pdf

RLA contest selection Nov 23, due Dec 2

Watched since 2026-11-10T15:17:07Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:07Z | `21225ab8a188feb3…` | [20261110T151707Z.pdf](captures/md-2026-calendar/20261110T151707Z.pdf) |
| 2026-11-19T20:46:07Z | `8319b01f12e0c257…` | [20261119T204607Z.pdf](captures/md-2026-calendar/20261119T204607Z.pdf) |

## MD: md-anne-arundel-rla

https://www.aacounty.org/elections/meeting-calendar/2026-general-election-risk-limiting-audit

Anne Arundel County RLA notice, Dec 1; batches and counts to be posted

Watched since 2026-11-30T20:28:58Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-30T20:28:58Z | `ac6e2f24e30ff083…` | [20261130T202858Z.html](captures/md-anne-arundel-rla/20261130T202858Z.html) |

## MD: md-ballot-audit-plan

https://elections.maryland.gov/voting_system/ballot_audit_plan.html

2026 audit plan

Watched since 2026-11-10T15:19:29Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:19:29Z | `fcfdb66b84834740…` | [20261110T151929Z.html](captures/md-ballot-audit-plan/20261110T151929Z.html) |
| 2026-11-10T15:50:39Z | `a53fbacfb6d3571d…` | [20261110T155039Z.html](captures/md-ballot-audit-plan/20261110T155039Z.html) |
| 2026-11-17T18:50:49Z | `83400ec8810d111c…` | [20261117T185049Z.html](captures/md-ballot-audit-plan/20261117T185049Z.html) |
| 2026-11-17T19:21:57Z | `9858b0ea8c07f733…` | [20261117T192157Z.html](captures/md-ballot-audit-plan/20261117T192157Z.html) |
| 2026-12-08T22:59:52Z | `4eaebcc84fd86e02…` | [20261208T225952Z.html](captures/md-ballot-audit-plan/20261208T225952Z.html) |

## MD: md-rla-page

https://elections.maryland.gov/voting_system/ballot_audit_plan_manual.html

RLA results and ceremony posting

Watched since 2026-11-10T15:19:26Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:19:26Z | `333c0123002fa005…` | [20261110T151926Z.html](captures/md-rla-page/20261110T151926Z.html) |
| 2026-11-10T15:50:37Z | `8f71ce59a6ef2ec7…` | [20261110T155037Z.html](captures/md-rla-page/20261110T155037Z.html) |
| 2026-11-30T20:26:44Z | `e0606d8e7e95b92d…` | [20261130T202644Z.html](captures/md-rla-page/20261130T202644Z.html) |
| 2026-12-04T00:20:13Z | `0df03a4ef11e4d61…` | [20261204T002013Z.html](captures/md-rla-page/20261204T002013Z.html) |
| 2026-12-15T21:50:30Z | `35031c52c0810fcd…` | [20261215T215030Z.html](captures/md-rla-page/20261215T215030Z.html) |

## MI: mi-election-admin-info

https://www.michigan.gov/sos/elections/admin-info

Michigan election administration: audit reports

Watched since 2026-12-22T19:06:37Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T19:06:37Z | `f7f11b213fb447e8…` | [20261222T190637Z.html](captures/mi-election-admin-info/20261222T190637Z.html) |

## MN: mn-post-election-reviews

https://www.sos.mn.gov/elections-voting/how-elections-work/post-election-reviews/

selected precincts

Watched since 2026-11-10T15:17:46Z; fetched successfully until 2026-11-19T20:14:22Z, turned away since (HTTP 200); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-19T20:14:22Z | `16ed6501be147baf…` | [20261119T201422Z.html](captures/mn-post-election-reviews/20261119T201422Z.html) |

## MT: mt-elections

https://sosmt.gov/elections/

State Board dice draw Nov 10-12

Watched since 2026-11-10T15:17:19Z; fetched successfully until 2026-12-04T17:31:00Z, turned away since (HTTP 403, "Forbidden"); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-04T17:31:00Z | `9dfb93a16709fa86…` | [20261204T173100Z-browser.txt](captures/mt-elections/20261204T173100Z-browser.txt) |

## NC: nc-election-results-releases

https://www.ncsbe.gov/press-release-terms/election-results

Nov 4 sample selection release

Watched since 2026-11-10T15:17:26Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:26Z | `bb0f18dbb597cf1a…` | [20261110T151726Z.html](captures/nc-election-results-releases/20261110T151726Z.html) |
| 2026-11-10T21:15:18Z | `3b6f76d34bd78e8e…` | [20261110T211518Z.html](captures/nc-election-results-releases/20261110T211518Z.html) |
| 2026-11-13T16:28:21Z | `94ef572588fec23c…` | [20261113T162821Z.html](captures/nc-election-results-releases/20261113T162821Z.html) |
| 2026-11-20T22:37:17Z | `34ad3962cd616b73…` | [20261120T223717Z.html](captures/nc-election-results-releases/20261120T223717Z.html) |
| 2026-11-23T19:45:03Z | `12282c0160a8a836…` | [20261123T194503Z.html](captures/nc-election-results-releases/20261123T194503Z.html) |
| 2026-11-30T20:26:16Z | `d53f8e37e8cfb988…` | [20261130T202616Z.html](captures/nc-election-results-releases/20261130T202616Z.html) |
| 2026-12-22T23:09:06Z | `b0bd92262642dd62…` | [20261222T230906Z.html](captures/nc-election-results-releases/20261222T230906Z.html) |

## NC: nc-post-election-audits

https://www.ncsbe.gov/about-elections/election-security/post-election-procedures-and-audits

NC State Board's post-election procedures and audits page

Watched since 2026-12-22T18:05:41Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T18:05:41Z | `c82f24c9b98549b3…` | [20261222T180541Z.html](captures/nc-post-election-audits/20261222T180541Z.html) |

## ND: nd-post-election-audits

https://www.sos.nd.gov/elections/election-security/post-election-audits

selected polling locations

Watched since 2026-11-10T15:17:28Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:28Z | `932faafad08f66f3…` | [20261110T151728Z.html](captures/nd-post-election-audits/20261110T151728Z.html) |

## NE: ne-sos-elections

https://sos.nebraska.gov/elections

2026 election documents, including the canvass book

Watched since 2026-12-22T17:35:29Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T17:35:29Z | `ba2693ae2aa8baed…` | [20261222T173529Z.html](captures/ne-sos-elections/20261222T173529Z.html) |

## NE: ne-sos-news-releases

https://sos.nebraska.gov/news-releases

Secretary of State news releases: the statewide manual audit results (2022's came Dec 14)

Watched since 2026-12-22T17:35:26Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T17:35:26Z | `605e9b34519fc258…` | [20261222T173526Z.html](captures/ne-sos-news-releases/20261222T173526Z.html) |
| 2026-12-23T21:18:25Z | `b89f8d4f3cfb9650…` | [20261223T211825Z.html](captures/ne-sos-news-releases/20261223T211825Z.html) |
| 2026-12-23T21:48:38Z | `5467d9ddee7a64f9…` | [20261223T214838Z.html](captures/ne-sos-news-releases/20261223T214838Z.html) |
| 2026-12-30T05:21:41Z | `7ba81e5898afa9f8…` | [20261230T052141Z.html](captures/ne-sos-news-releases/20261230T052141Z.html) |

## NM: nm-election-audits

https://www.sos.nm.gov/voting-and-elections/election-audits/

New Mexico's election audits page

Watched since 2026-12-22T18:05:44Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T18:05:44Z | `f2a1001b9ab63a86…` | [20261222T180544Z.html](captures/nm-election-audits/20261222T180544Z.html) |

## NM: nm-elections

https://www.sos.nm.gov/voting-and-elections/

auditor precinct selection by Nov 15

Watched since 2026-11-10T15:17:49Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:49Z | `6669d7a41791658a…` | [20261110T151749Z.html](captures/nm-elections/20261110T151749Z.html) |
| 2026-12-10T11:09:58Z | `9a4519fca7cec933…` | [20261210T110958Z.html](captures/nm-elections/20261210T110958Z.html) |
| 2026-12-10T18:41:25Z | `91e98597f31ef942…` | [20261210T184125Z.html](captures/nm-elections/20261210T184125Z.html) |
| 2026-12-14T10:40:49Z | `7a170ea0546a5294…` | [20261214T104049Z.html](captures/nm-elections/20261214T104049Z.html) |
| 2026-12-14T18:13:04Z | `a3809b1c440a930a…` | [20261214T181304Z.html](captures/nm-elections/20261214T181304Z.html) |
| 2026-12-15T09:47:11Z | `e768da9fb37ade15…` | [20261215T094711Z.html](captures/nm-elections/20261215T094711Z.html) |
| 2026-12-22T14:34:43Z | `45000002916aad06…` | [20261222T143443Z.html](captures/nm-elections/20261222T143443Z.html) |
| 2026-12-22T16:05:01Z | `5cdc7ecf75989ecd…` | [20261222T160501Z.html](captures/nm-elections/20261222T160501Z.html) |
| 2026-12-30T17:23:56Z | `b74ef612f3379103…` | [20261230T172356Z.html](captures/nm-elections/20261230T172356Z.html) |

## NV: nv-rla

https://www.nvsos.gov/elections/election-information/2026-election-information

2026 election information page, which links each election's RLA certificate (the old RLA page is gone)

Watched since 2026-11-10T15:17:17Z. The site has turned away every automatic fetch (HTTP 200 or a "verify you are human" page instead of the content), so copies have to be saved by a person in a web browser; see [Pages that turn away automatic capture](access.md).

## OK: ok-2026-audits

https://oklahoma.gov/elections/security-integrity/post-election-audits/post-election-audit-archives/2026-post-election-audits.html

Oklahoma's 2026 audit reports

Watched since 2026-12-22T19:06:25Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T19:06:25Z | `826aba22b2e78cce…` | [20261222T190625Z.html](captures/ok-2026-audits/20261222T190625Z.html) |

## OR: or-current-election

https://sos.oregon.gov/voting/pages/current-election.aspx

selection Nov 25

Watched since 2026-11-10T15:17:41Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:41Z | `94c84a2043e41d38…` | [20261110T151741Z.html](captures/or-current-election/20261110T151741Z.html) |
| 2026-11-10T15:19:17Z | `25a7c134a84187b8…` | [20261110T151917Z.html](captures/or-current-election/20261110T151917Z.html) |
| 2026-11-10T15:50:27Z | `e260342109130b16…` | [20261110T155027Z.html](captures/or-current-election/20261110T155027Z.html) |
| 2026-11-24T08:14:32Z | `66b00285fdbce8ee…` | [20261124T081432Z.html](captures/or-current-election/20261124T081432Z.html) |
| 2026-12-10T21:11:45Z | `271a6224eb5eb8a5…` | [20261210T211145Z.html](captures/or-current-election/20261210T211145Z.html) |
| 2026-12-10T22:42:56Z | `5a40c3d784157bd0…` | [20261210T224256Z.html](captures/or-current-election/20261210T224256Z.html) |

## PA: pa-dos-newsroom

https://www.pa.gov/agencies/dos/newsroom

day-of RLA dice-roll release (Nov 13), with seed and livestream

Watched since 2026-11-13T00:55:28Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-13T00:55:28Z | `94ff62018721654c…` | [20261113T005528Z.html](captures/pa-dos-newsroom/20261113T005528Z.html) |

## PA: pa-post-election-audits

https://www.pa.gov/en/agencies/vote/elections/post-election-audits.html

RLA dice roll Nov 13 (Governor)

Watched since 2026-11-10T15:16:55Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:16:55Z | `8b5c2d15bc6ad3d4…` | [20261110T151655Z.html](captures/pa-post-election-audits/20261110T151655Z.html) |
| 2026-11-10T15:49:43Z | `925987592c687b0b…` | [20261110T154943Z.html](captures/pa-post-election-audits/20261110T154943Z.html) |
| 2026-11-13T18:57:07Z | `45e60eab24cbfe4c…` | [20261113T185707Z.html](captures/pa-post-election-audits/20261113T185707Z.html) |
| 2026-11-20T15:13:53Z | `c054cd31ab8e8295…` | [20261120T151353Z.html](captures/pa-post-election-audits/20261120T151353Z.html) |
| 2026-12-15T23:51:36Z | `88fa979d976f3647…` | [20261215T235136Z.html](captures/pa-post-election-audits/20261215T235136Z.html) |
| 2026-12-16T00:23:29Z | `03c458916ab8aef4…` | [20261216T002329Z.html](captures/pa-post-election-audits/20261216T002329Z.html) |

## PA: pa-rla-2026-general-report

https://www.pa.gov/content/dam/copapwp-pagov/en/vote/elections/risk-limiting-audit-reports/2026-general-election/audit-report-november-3-2026-general-election-2026-11-19t1653z.csv

Arlo audit report, 2026 general RLA (generated 2026-11-19 16:53 UTC)

Watched since 2026-11-20T18:47:23Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-20T18:47:23Z | `98cb8c7e6b835a41…` | [20261120T184723Z.csv](captures/pa-rla-2026-general-report/20261120T184723Z.csv) |

## RI: ri-rla-center

https://elections.ri.gov/elections/risk-limiting-audit-center

targets by Nov 13; seed ceremony

Watched since 2026-11-10T15:17:12Z; fetched successfully until 2026-12-19T20:29:00Z, turned away since (HTTP 403, "Forbidden"); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-04T17:30:00Z | `4871112d46e6c2b8…` | [20261204T173000Z-browser.txt](captures/ri-rla-center/20261204T173000Z-browser.txt) |
| 2026-12-19T20:29:00Z | `2e323201596d13f7…` | [20261219T202900Z-browser.txt](captures/ri-rla-center/20261219T202900Z-browser.txt) |

## SC: sc-election-audits

https://scvotes.gov/elections-statistics/election-audits/

ballot-image audit

Watched since 2026-11-10T15:17:36Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:36Z | `05a2fcf1f52c4173…` | [20261110T151736Z.html](captures/sc-election-audits/20261110T151736Z.html) |
| 2026-11-10T16:03:04Z | `39d59c31de604070…` | [20261110T160304Z.html](captures/sc-election-audits/20261110T160304Z.html) |
| 2026-11-10T16:34:16Z | `05a2fcf1f52c4173…` | [20261110T163416Z.html](captures/sc-election-audits/20261110T163416Z.html) |
| 2026-11-10T17:05:28Z | `39d59c31de604070…` | [20261110T170528Z.html](captures/sc-election-audits/20261110T170528Z.html) |
| 2026-11-10T17:36:38Z | `05a2fcf1f52c4173…` | [20261110T173638Z.html](captures/sc-election-audits/20261110T173638Z.html) |
| 2026-11-10T18:07:48Z | `c2fdd2d9454d186f…` | [20261110T180748Z.html](captures/sc-election-audits/20261110T180748Z.html) |
| 2026-11-10T19:10:29Z | `be4e209577e690e3…` | [20261110T191029Z.html](captures/sc-election-audits/20261110T191029Z.html) |
| 2026-11-10T19:41:45Z | `05a2fcf1f52c4173…` | [20261110T194145Z.html](captures/sc-election-audits/20261110T194145Z.html) |
| 2026-11-10T20:13:01Z | `be4e209577e690e3…` | [20261110T201301Z.html](captures/sc-election-audits/20261110T201301Z.html) |
| 2026-11-10T20:44:11Z | `05a2fcf1f52c4173…` | [20261110T204411Z.html](captures/sc-election-audits/20261110T204411Z.html) |
| 2026-11-10T21:15:26Z | `c2fdd2d9454d186f…` | [20261110T211526Z.html](captures/sc-election-audits/20261110T211526Z.html) |
| 2026-11-10T21:46:37Z | `be4e209577e690e3…` | [20261110T214637Z.html](captures/sc-election-audits/20261110T214637Z.html) |
| 2026-11-10T22:17:52Z | `05a2fcf1f52c4173…` | [20261110T221752Z.html](captures/sc-election-audits/20261110T221752Z.html) |
| 2026-11-10T23:20:12Z | `c2fdd2d9454d186f…` | [20261110T232012Z.html](captures/sc-election-audits/20261110T232012Z.html) |
| 2026-11-10T23:51:22Z | `39d59c31de604070…` | [20261110T235122Z.html](captures/sc-election-audits/20261110T235122Z.html) |
| 2026-11-11T00:22:32Z | `c9a963e1ce346f46…` | [20261111T002232Z.html](captures/sc-election-audits/20261111T002232Z.html) |
| 2026-11-11T01:24:58Z | `158f379cdbdaa127…` | [20261111T012458Z.html](captures/sc-election-audits/20261111T012458Z.html) |
| 2026-11-11T01:56:11Z | `36116d38f1ea7a04…` | [20261111T015611Z.html](captures/sc-election-audits/20261111T015611Z.html) |
| 2026-11-11T02:27:22Z | `c2fe7db1574c5197…` | [20261111T022722Z.html](captures/sc-election-audits/20261111T022722Z.html) |
| 2026-11-11T02:58:36Z | `c9a963e1ce346f46…` | [20261111T025836Z.html](captures/sc-election-audits/20261111T025836Z.html) |
| 2026-11-11T03:29:48Z | `158f379cdbdaa127…` | [20261111T032948Z.html](captures/sc-election-audits/20261111T032948Z.html) |
| 2026-11-11T04:32:09Z | `c9a963e1ce346f46…` | [20261111T043209Z.html](captures/sc-election-audits/20261111T043209Z.html) |
| 2026-11-11T05:03:24Z | `c2fe7db1574c5197…` | [20261111T050324Z.html](captures/sc-election-audits/20261111T050324Z.html) |
| 2026-11-11T05:34:34Z | `c9a963e1ce346f46…` | [20261111T053434Z.html](captures/sc-election-audits/20261111T053434Z.html) |
| 2026-11-11T06:36:55Z | `36116d38f1ea7a04…` | [20261111T063655Z.html](captures/sc-election-audits/20261111T063655Z.html) |
| 2026-11-11T07:39:15Z | `158f379cdbdaa127…` | [20261111T073915Z.html](captures/sc-election-audits/20261111T073915Z.html) |
| 2026-11-11T08:10:25Z | `e093b8e61b75e443…` | [20261111T081025Z.html](captures/sc-election-audits/20261111T081025Z.html) |
| 2026-11-11T09:12:44Z | `9a49091256a2899b…` | [20261111T091244Z.html](captures/sc-election-audits/20261111T091244Z.html) |
| 2026-11-11T09:43:53Z | `e093b8e61b75e443…` | [20261111T094353Z.html](captures/sc-election-audits/20261111T094353Z.html) |
| 2026-11-11T10:46:13Z | `fb310525e9bd49da…` | [20261111T104613Z.html](captures/sc-election-audits/20261111T104613Z.html) |
| 2026-11-11T11:17:24Z | `9a49091256a2899b…` | [20261111T111724Z.html](captures/sc-election-audits/20261111T111724Z.html) |
| 2026-11-11T12:19:43Z | `9608683ece35c6f8…` | [20261111T121943Z.html](captures/sc-election-audits/20261111T121943Z.html) |
| 2026-11-11T13:22:02Z | `5c56995a1ad32e8f…` | [20261111T132202Z.html](captures/sc-election-audits/20261111T132202Z.html) |
| 2026-11-11T13:53:12Z | `9608683ece35c6f8…` | [20261111T135312Z.html](captures/sc-election-audits/20261111T135312Z.html) |
| 2026-11-11T14:55:32Z | `ed7e952cc1159fa1…` | [20261111T145532Z.html](captures/sc-election-audits/20261111T145532Z.html) |
| 2026-11-11T15:26:42Z | `5c56995a1ad32e8f…` | [20261111T152642Z.html](captures/sc-election-audits/20261111T152642Z.html) |
| 2026-11-11T15:57:51Z | `ed7e952cc1159fa1…` | [20261111T155751Z.html](captures/sc-election-audits/20261111T155751Z.html) |
| 2026-11-11T17:00:12Z | `9608683ece35c6f8…` | [20261111T170012Z.html](captures/sc-election-audits/20261111T170012Z.html) |
| 2026-11-11T17:31:23Z | `90db8e6fcb6ce248…` | [20261111T173123Z.html](captures/sc-election-audits/20261111T173123Z.html) |
| 2026-11-11T18:02:34Z | `9608683ece35c6f8…` | [20261111T180234Z.html](captures/sc-election-audits/20261111T180234Z.html) |
| 2026-11-11T18:33:45Z | `5c56995a1ad32e8f…` | [20261111T183345Z.html](captures/sc-election-audits/20261111T183345Z.html) |
| 2026-11-11T19:04:56Z | `90db8e6fcb6ce248…` | [20261111T190456Z.html](captures/sc-election-audits/20261111T190456Z.html) |
| 2026-11-11T19:36:07Z | `ed7e952cc1159fa1…` | [20261111T193607Z.html](captures/sc-election-audits/20261111T193607Z.html) |
| 2026-11-11T20:38:34Z | `90db8e6fcb6ce248…` | [20261111T203834Z.html](captures/sc-election-audits/20261111T203834Z.html) |
| 2026-11-11T21:09:45Z | `9608683ece35c6f8…` | [20261111T210945Z.html](captures/sc-election-audits/20261111T210945Z.html) |
| 2026-11-11T21:40:56Z | `5c56995a1ad32e8f…` | [20261111T214056Z.html](captures/sc-election-audits/20261111T214056Z.html) |
| 2026-11-11T23:14:34Z | `9608683ece35c6f8…` | [20261111T231434Z.html](captures/sc-election-audits/20261111T231434Z.html) |
| 2026-11-11T23:45:49Z | `90db8e6fcb6ce248…` | [20261111T234549Z.html](captures/sc-election-audits/20261111T234549Z.html) |
| 2026-11-12T00:17:02Z | `94c643f3f98a57dd…` | [20261112T001702Z.html](captures/sc-election-audits/20261112T001702Z.html) |
| 2026-11-12T00:48:14Z | `8a619b6a3b3ff4e8…` | [20261112T004814Z.html](captures/sc-election-audits/20261112T004814Z.html) |
| 2026-11-12T01:19:25Z | `05d53e2cdbdc9afc…` | [20261112T011925Z.html](captures/sc-election-audits/20261112T011925Z.html) |
| 2026-11-12T01:50:39Z | `b99e03783ed4c50a…` | [20261112T015039Z.html](captures/sc-election-audits/20261112T015039Z.html) |
| 2026-11-12T02:21:52Z | `05d53e2cdbdc9afc…` | [20261112T022152Z.html](captures/sc-election-audits/20261112T022152Z.html) |
| 2026-11-12T03:24:21Z | `b99e03783ed4c50a…` | [20261112T032421Z.html](captures/sc-election-audits/20261112T032421Z.html) |
| 2026-11-12T03:55:34Z | `05d53e2cdbdc9afc…` | [20261112T035534Z.html](captures/sc-election-audits/20261112T035534Z.html) |
| 2026-11-12T04:26:47Z | `94c643f3f98a57dd…` | [20261112T042647Z.html](captures/sc-election-audits/20261112T042647Z.html) |
| 2026-11-12T04:58:06Z | `b99e03783ed4c50a…` | [20261112T045806Z.html](captures/sc-election-audits/20261112T045806Z.html) |
| 2026-11-12T05:29:22Z | `8a619b6a3b3ff4e8…` | [20261112T052922Z.html](captures/sc-election-audits/20261112T052922Z.html) |
| 2026-11-12T06:00:52Z | `94c643f3f98a57dd…` | [20261112T060052Z.html](captures/sc-election-audits/20261112T060052Z.html) |
| 2026-11-12T06:32:41Z | `8a619b6a3b3ff4e8…` | [20261112T063241Z.html](captures/sc-election-audits/20261112T063241Z.html) |
| 2026-11-12T07:04:26Z | `b99e03783ed4c50a…` | [20261112T070426Z.html](captures/sc-election-audits/20261112T070426Z.html) |
| 2026-11-12T07:36:05Z | `94c643f3f98a57dd…` | [20261112T073605Z.html](captures/sc-election-audits/20261112T073605Z.html) |
| 2026-11-12T08:07:34Z | `0341fbbfe9ab53ae…` | [20261112T080734Z.html](captures/sc-election-audits/20261112T080734Z.html) |
| 2026-11-12T08:39:02Z | `0f2f440e9862fb7f…` | [20261112T083902Z.html](captures/sc-election-audits/20261112T083902Z.html) |
| 2026-11-12T09:10:33Z | `0341fbbfe9ab53ae…` | [20261112T091033Z.html](captures/sc-election-audits/20261112T091033Z.html) |
| 2026-11-12T09:42:03Z | `0f2f440e9862fb7f…` | [20261112T094203Z.html](captures/sc-election-audits/20261112T094203Z.html) |
| 2026-11-12T10:13:32Z | `16be0d414152860d…` | [20261112T101332Z.html](captures/sc-election-audits/20261112T101332Z.html) |
| 2026-11-12T10:44:58Z | `0f2f440e9862fb7f…` | [20261112T104458Z.html](captures/sc-election-audits/20261112T104458Z.html) |
| 2026-11-12T11:16:24Z | `16be0d414152860d…` | [20261112T111624Z.html](captures/sc-election-audits/20261112T111624Z.html) |
| 2026-11-12T11:47:53Z | `0f2f440e9862fb7f…` | [20261112T114753Z.html](captures/sc-election-audits/20261112T114753Z.html) |
| 2026-11-12T12:19:21Z | `f28770fca54a0815…` | [20261112T121921Z.html](captures/sc-election-audits/20261112T121921Z.html) |
| 2026-11-12T12:51:04Z | `34cf2cd0b83c5bd0…` | [20261112T125104Z.html](captures/sc-election-audits/20261112T125104Z.html) |
| 2026-11-12T13:54:01Z | `43c2e9404d651ab3…` | [20261112T135401Z.html](captures/sc-election-audits/20261112T135401Z.html) |
| 2026-11-12T14:25:29Z | `f28770fca54a0815…` | [20261112T142529Z.html](captures/sc-election-audits/20261112T142529Z.html) |
| 2026-11-12T14:56:57Z | `43c2e9404d651ab3…` | [20261112T145657Z.html](captures/sc-election-audits/20261112T145657Z.html) |
| 2026-11-12T15:28:26Z | `ec0d528cf419139a…` | [20261112T152826Z.html](captures/sc-election-audits/20261112T152826Z.html) |
| 2026-11-12T15:59:54Z | `f28770fca54a0815…` | [20261112T155954Z.html](captures/sc-election-audits/20261112T155954Z.html) |
| 2026-11-12T16:31:23Z | `34cf2cd0b83c5bd0…` | [20261112T163123Z.html](captures/sc-election-audits/20261112T163123Z.html) |
| 2026-11-12T17:34:27Z | `f28770fca54a0815…` | [20261112T173427Z.html](captures/sc-election-audits/20261112T173427Z.html) |
| 2026-11-12T18:05:56Z | `34cf2cd0b83c5bd0…` | [20261112T180556Z.html](captures/sc-election-audits/20261112T180556Z.html) |
| 2026-11-12T18:37:25Z | `ec0d528cf419139a…` | [20261112T183725Z.html](captures/sc-election-audits/20261112T183725Z.html) |
| 2026-11-12T19:09:00Z | `43c2e9404d651ab3…` | [20261112T190900Z.html](captures/sc-election-audits/20261112T190900Z.html) |
| 2026-11-12T20:11:58Z | `f28770fca54a0815…` | [20261112T201158Z.html](captures/sc-election-audits/20261112T201158Z.html) |
| 2026-11-12T20:43:33Z | `34cf2cd0b83c5bd0…` | [20261112T204333Z.html](captures/sc-election-audits/20261112T204333Z.html) |
| 2026-11-12T21:46:47Z | `f28770fca54a0815…` | [20261112T214647Z.html](captures/sc-election-audits/20261112T214647Z.html) |
| 2026-11-12T22:48:44Z | `f28770fca54a0815…` | [20261112T224844Z.html](captures/sc-election-audits/20261112T224844Z.html) |
| 2026-11-30T20:26:24Z | `668c62d7e2453d96…` | [20261130T202624Z.html](captures/sc-election-audits/20261130T202624Z.html) |
| 2026-12-04T12:23:27Z | `eab6a7290eb1bc4a…` | [20261204T122327Z.html](captures/sc-election-audits/20261204T122327Z.html) |
| 2026-12-04T13:53:48Z | `213e1e367db615cc…` | [20261204T135348Z.html](captures/sc-election-audits/20261204T135348Z.html) |
| 2026-12-07T05:56:51Z | `12b8563033e6efff…` | [20261207T055651Z.html](captures/sc-election-audits/20261207T055651Z.html) |

## SC: sc-hand-count-audit-2026

https://scvotes.gov/hand-count-audit-for-the-2026-statewide-general-election/

selected precincts and contests

Watched since 2026-11-10T15:17:31Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:31Z | `ef1cb463c7596c54…` | [20261110T151731Z.html](captures/sc-hand-count-audit-2026/20261110T151731Z.html) |
| 2026-11-11T08:10:22Z | `a0d21dcda1b49794…` | [20261111T081022Z.html](captures/sc-hand-count-audit-2026/20261111T081022Z.html) |
| 2026-11-12T08:07:31Z | `37223284f7181fcc…` | [20261112T080731Z.html](captures/sc-hand-count-audit-2026/20261112T080731Z.html) |
| 2026-11-12T22:48:41Z | `37223284f7181fcc…` | [20261112T224841Z.html](captures/sc-hand-count-audit-2026/20261112T224841Z.html) |

## SD: sd-2026-election-history

https://sdsos.gov/elections-voting/election-resources/election-history/2026/

South Dakota's 2026 election history: audit certificates

Watched since 2026-12-22T19:06:29Z. The site has turned away every automatic fetch (HTTP 403, "Forbidden"), so copies have to be saved by a person in a web browser; see [Pages that turn away automatic capture](access.md).

## TX: tx-elections-home

https://www.sos.texas.gov/elections/

RLA seed event notice

Watched since 2026-11-10T15:17:05Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-02T20:41:17Z | `7fc50a0eb55a0fb4…` | [20261202T204117Z.html](captures/tx-elections-home/20261202T204117Z.html) |

## TX: tx-rla-planning-deck

https://www.sos.texas.gov/elections/forms/seminar/2026/planning-risk-limiting-audits.pdf

first SB 827 RLA Nov 19-20

Watched since 2026-11-10T15:17:03Z; fetched successfully until 2026-12-01T20:34:10Z, turned away since (HTTP 404); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:03Z | `973b2503638fa5ae…` | [20261110T151703Z.pdf](captures/tx-rla-planning-deck/20261110T151703Z.pdf) |

## TX: tx-sos-audit-program

https://www.sos.state.tx.us/elections/fad/index.shtml

SOS Audit Program page, where RLA results are expected

Watched since 2026-11-18T20:38:58Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T20:38:58Z | `9f32f2b4ff871f4d…` | [20261118T203858Z.html](captures/tx-sos-audit-program/20261118T203858Z.html) |
| 2026-11-21T01:13:12Z | `a9b16976c9d9a4d5…` | [20261121T011312Z.html](captures/tx-sos-audit-program/20261121T011312Z.html) |
| 2026-11-30T20:27:55Z | `6822637b6662a2f1…` | [20261130T202755Z.html](captures/tx-sos-audit-program/20261130T202755Z.html) |
| 2026-12-02T12:09:51Z | `ceb8e4f33c81f997…` | [20261202T120951Z.html](captures/tx-sos-audit-program/20261202T120951Z.html) |

## TX: tx-sos-rla-release-2026-11-16

https://www.sos.state.tx.us/about/newsreleases/2026/111626.shtml

release: seed generated Nov 18, 2:30 pm CT; U.S. Senate

Watched since 2026-11-17T18:48:04Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-17T18:48:04Z | `b59f56781b9a49c2…` | [20261117T184804Z.html](captures/tx-sos-rla-release-2026-11-16/20261117T184804Z.html) |
| 2026-11-18T20:21:13Z | `c90a541c4b978eef…` | [20261118T202113Z.html](captures/tx-sos-rla-release-2026-11-16/20261118T202113Z.html) |
| 2026-11-21T12:04:35Z | `456e780c0b93277a…` | [20261121T120435Z.html](captures/tx-sos-rla-release-2026-11-16/20261121T120435Z.html) |
| 2026-11-30T20:27:38Z | `cc666387f48b811c…` | [20261130T202738Z.html](captures/tx-sos-rla-release-2026-11-16/20261130T202738Z.html) |
| 2026-12-02T12:09:47Z | `ceb8e4f33c81f997…` | [20261202T120947Z.html](captures/tx-sos-rla-release-2026-11-16/20261202T120947Z.html) |

## VA: va-rla

https://www.elections.virginia.gov/resultsreports/election-security/rla

State Board RLA selection; RLA before Dec 7

Watched since 2026-11-10T15:17:14Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:14Z | `38bd7f3df669f778…` | [20261110T151714Z.html](captures/va-rla/20261110T151714Z.html) |
| 2026-11-13T05:25:55Z | `38bd7f3df669f778…` | [20261113T052555Z.html](captures/va-rla/20261113T052555Z.html) |
| 2026-11-17T06:37:29Z | `34a154cfeea0bc44…` | [20261117T063729Z.html](captures/va-rla/20261117T063729Z.html) |

## VT: vt-results-data

https://sos.vermont.gov/elections/election-info-resources/elections-results-data

Vermont results and audit comparisons

Watched since 2026-12-22T19:06:34Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-22T19:06:34Z | `4b77b527a398f1c9…` | [20261222T190634Z.html](captures/vt-results-data/20261222T190634Z.html) |
| 2026-12-29T05:01:14Z | `d2524a4df4b3757d…` | [20261229T050114Z.html](captures/vt-results-data/20261229T050114Z.html) |
| 2026-12-29T20:59:50Z | `0d01e6b13b985c87…` | [20261229T205950Z.html](captures/vt-results-data/20261229T205950Z.html) |

## WA: wa-king-observing

https://kingcounty.gov/en/dept/elections/about-us/security-and-accountability/observing-elections-activities

King County's observing schedule: RLA Nov 19, 9:00 am

Watched since 2026-11-18T17:10:19Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-18T17:10:19Z | `eb1c8dc4bbe8a9f3…` | [20261118T171019Z.html](captures/wa-king-observing/20261118T171019Z.html) |
| 2026-11-19T01:31:03Z | `0452df0c4a546a88…` | [20261119T013103Z.html](captures/wa-king-observing/20261119T013103Z.html) |
| 2026-11-19T23:54:56Z | `c80e72e62dc128cf…` | [20261119T235456Z.html](captures/wa-king-observing/20261119T235456Z.html) |
| 2026-11-20T05:52:14Z | `6dd9b9ec971a8566…` | [20261120T055214Z.html](captures/wa-king-observing/20261120T055214Z.html) |
| 2026-11-23T19:46:36Z | `26fa8671ad414f31…` | [20261123T194636Z.html](captures/wa-king-observing/20261123T194636Z.html) |
| 2026-11-23T21:20:16Z | `090bb2d513c41d9c…` | [20261123T212016Z.html](captures/wa-king-observing/20261123T212016Z.html) |
| 2026-11-30T20:27:52Z | `9a7864006bf5a2c3…` | [20261130T202752Z.html](captures/wa-king-observing/20261130T202752Z.html) |
| 2026-12-04T00:20:23Z | `e15a9738861005fc…` | [20261204T002023Z.html](captures/wa-king-observing/20261204T002023Z.html) |
| 2026-12-04T15:54:03Z | `d9089c9aef5fd0b7…` | [20261204T155403Z.html](captures/wa-king-observing/20261204T155403Z.html) |
| 2026-12-10T09:08:09Z | `40245b62e5ae51c7…` | [20261210T090809Z.html](captures/wa-king-observing/20261210T090809Z.html) |
| 2026-12-10T16:41:16Z | `909279b318876584…` | [20261210T164116Z.html](captures/wa-king-observing/20261210T164116Z.html) |
| 2026-12-12T08:22:21Z | `b9eeb4852b784e32…` | [20261212T082221Z.html](captures/wa-king-observing/20261212T082221Z.html) |

## WA: wa-post-election-audits

https://www.sos.wa.gov/elections/data-research/election-technology/post-election-audits

WA audit index

Watched since 2026-11-10T15:17:01Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-10T15:17:01Z | `2419b6664cc32906…` | [20261110T151701Z.html](captures/wa-post-election-audits/20261110T151701Z.html) |
| 2026-11-10T15:18:40Z | `7743ed9b7841e22e…` | [20261110T151840Z.html](captures/wa-post-election-audits/20261110T151840Z.html) |
| 2026-11-10T15:49:48Z | `a30566af34c688ce…` | [20261110T154948Z.html](captures/wa-post-election-audits/20261110T154948Z.html) |
| 2026-11-10T16:33:42Z | `c4486535e1709a97…` | [20261110T163342Z.html](captures/wa-post-election-audits/20261110T163342Z.html) |
| 2026-11-12T16:30:47Z | `51a03472df9095f6…` | [20261112T163047Z.html](captures/wa-post-election-audits/20261112T163047Z.html) |
| 2026-11-13T22:08:53Z | `fef3267d9ae50642…` | [20261113T220853Z.html](captures/wa-post-election-audits/20261113T220853Z.html) |

## WI: wi-audit-selection

https://elections.wi.gov/2026-audit

WEC 2026 post-election voting equipment audit: selection list, then results (node/11791 was the 2024 notice)

Watched since 2026-11-10T15:17:21Z; fetched successfully until 2026-12-22T13:27:00Z, turned away since (HTTP 403, "Forbidden"); see [Pages that turn away automatic capture](access.md).

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-12-04T17:30:00Z | `092269528a08326b…` | [20261204T173000Z-browser.txt](captures/wi-audit-selection/20261204T173000Z-browser.txt) |
| 2026-12-22T13:27:00Z | `6cb59950372a214d…` | [20261222T132700Z-browser.txt](captures/wi-audit-selection/20261222T132700Z-browser.txt) |

## WI: wi-madison-audit-notice

https://www.cityofmadison.com/city-hall/committees/meeting-schedule/documents/agendas/Public%20Notice_1.pdf

City of Madison voting equipment audit notice, Nov 20

Watched since 2026-11-20T23:53:49Z.

| Changed at (UTC) | sha256 | Copy |
|---|---|---|
| 2026-11-20T23:53:49Z | `8d8b30675980241e…` | [20261120T235349Z.pdf](captures/wi-madison-audit-notice/20261120T235349Z.pdf) |


## Data and sources

The data and documents behind this page, in the site's public repository:

- Captures: [`captures/`](https://github.com/nealmcb/audit-results/tree/main/captures/) ([history](https://github.com/nealmcb/audit-results/commits/main/captures)), every saved copy, by page
- Fetch log: [`captures/log.jsonl`](https://github.com/nealmcb/audit-results/blob/main/captures/log.jsonl) ([history](https://github.com/nealmcb/audit-results/commits/main/captures/log.jsonl)), every fetch, with its time, status and hashes
- Watched pages: [`watchlist.json`](https://github.com/nealmcb/audit-results/blob/main/watchlist.json) ([history](https://github.com/nealmcb/audit-results/commits/main/watchlist.json))
