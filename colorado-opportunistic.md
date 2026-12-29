---
layout: default
title: "Colorado: opportunistic contests"
---


<style>
  .wrapper { max-width: min(96vw, 1700px); }
  .contests table { width: auto; font-size: 0.9em; }
  .contests td, .contests th { white-space: nowrap; padding: 3px 8px; }
  .summary table { width: auto; font-size: 0.9em; }
  .summary td, .summary th { padding: 3px 8px; }
  .summary td:first-child { white-space: nowrap; }
  .contests sup { font-size: 0.7em; }
  .table-notes { font-size: 0.85em; }
  .callout { border-left: 6px solid #0072B2; background: #eef5fb; padding: 0.6em 1em; margin: 0.8em 0 1.2em;
             font-size: 1.1em; }
  .callout p { margin: 0.3em 0; }
  .table-notes p { margin: 0.1em 0; }
</style>

# Colorado: opportunistic contests, 2026 general

Colorado's risk-limiting audit of the November 3, 2026 general election targeted 71 contests or county portions of contests (see [Audited contests](../contests/#colorado)). Its audit boards compared every contest on each card drawn, so many other contests were **audited opportunistically: on cards drawn for other contests; no sample was sized for them, so no risk limit applies**. This page lists all 929 contests ColoradoRLA did not target as wholes: 863 with at least one examined card, 13 whose county portions were targeted (their counts cover every examined card carrying the contest, in every county), and 53 that no drawn card carried.

Winners, margins, ballot cards and the diluted margin (the margin over the ballot cards in the counties where the contest appears) are summed from ColoradoRLA's county tabulations. Discrepancies are counted per card and contest from ColoradoRLA's round-2 comparison export, typed as ColoradoRLA types them (o2/o1: two- and one-vote overstatements, u1/u2: understatements; a "no consensus" entry counts as an overstatement); a card drawn twice counts once. The City of Boulder mayoral contest is ranked-choice; its margin is the smallest assertion margin.

**Opportunistic risk (not a risk limit)**: how strongly the cards drawn for other contests support this contest's reported winner, measured the way ColoradoRLA measures its targets (Kaplan-Markov, γ = 1.03905, capped at 100%). No sample was sized for these contests, so the audit made no promise about them: a low figure is real evidence, and a high one means the evidence is thin, not that the outcome is wrong. Counties were sampled at very different rates, so each county's cards are cut back to the lowest county rate among the contest's counties ("cards used"), and a drawn card that doesn't carry the contest counts as showing no misstatement of it, as in ColoradoRLA's own method. Where the order of the draws couldn't be rebuilt, the cards kept are the first in file order. For a contest no drawn card carried, the figure comes from the cards drawn in its counties. Uncontested contests have none.

**San Juan County** is not part of Colorado's risk-limiting audit, so "statewide" here means the other 63 counties. San Juan counts its ballots by hand and does not use a vote tabulation system, so it has no cast vote records for an audit to check. The Secretary of State's [risk-limit notice for the 2026 general election](https://www.coloradosos.gov/pubs/elections/RLA/2026/general/riskLimit.html) says: "The following county will not conduct a post-election audit because they hand count ballots and do not use a vote tabulation system: San Juan." Election Rule 21.1.3 lets counties exempted by law tabulate by hand ([8 CCR 1505-1](https://www.coloradosos.gov/pubs/rule_making/CurrentRules/8CCR1505-1/ElectionRules.pdf)). A full hand count is itself a check of every ballot, but no one compares it with a second, independent count unless there is a recount.

The data are in [co-2026-opportunistic-contests.csv](https://github.com/nealmcb/audit-results/blob/main/data/co-2026-opportunistic-contests.csv), from ColoradoRLA's round-2 exports (captured Nov 18), including the inputs to each risk figure.

<div class="table-scroll contests" markdown="1">

| Contest | Scope | Counties | Winner(s) | Margin (votes) | Diluted margin | Cards examined | o2 | o1 | u1 | u2 | Coverage | Cards used | Opportunistic risk (not a risk limit) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Amendment 81 (CONSTITUTIONAL) | statewide |  | No/Against | 283,963 | 6.5% | 4,629 | 0 | 0 | 0 | 1 | compared | 1,055 | <0.01% |
| Amendment 82 (CONSTITUTIONAL) | statewide |  | No/Against | 196,630 | 4.5% | 4,629 | 0 | 1 | 1 | 0 | compared | 1,055 | <0.01% |
| Amendment 83 (CONSTITUTIONAL) | statewide |  | No/Against | 256,505 | 5.9% | 4,629 | 2 | 0 | 1 | 0 | compared | 1,055 | <0.01% |
| Amendment 84 (CONSTITUTIONAL) | statewide |  | No/Against | 713,484 | 16.3% | 4,629 | 2 | 1 | 0 | 0 | compared | 1,055 | <0.01% |
| Amendment 85 (CONSTITUTIONAL) | statewide |  | Yes/For | 60,853 | 1.4% | 4,629 | 1 | 0 | 0 | 1 | compared | 1,055 | 0.09% |
| Amendment 86 (CONSTITUTIONAL) | statewide |  | No/Against | 161,805 | 3.7% | 4,648 | 3 | 0 | 0 | 0 | compared | 1,055 | <0.01% |
| Amendment 87 (CONSTITUTIONAL) | statewide |  | Yes/For | 91,140 | 2.1% | 4,683 | 1 | 3 | 0 | 2 | compared | 1,055 | <0.01% |
| Colorado Court of Appeals Judge - Freyre | statewide |  | Yes | 778,429 | 17.8% | 4,629 | 1 | 0 | 0 | 0 | compared | 1,055 | <0.01% |
| Colorado Court of Appeals Judge - Harris | statewide |  | Yes | 709,730 | 16.2% | 4,629 | 1 | 0 | 3 | 0 | portions targeted<sup><a href="#opp-1">1</a></sup> | 1,055 | <0.01% |
| Colorado Court of Appeals Judge - Lum | statewide |  | Yes | 765,547 | 17.5% | 4,629 | 1 | 1 | 0 | 0 | portions targeted<sup><a href="#opp-2">2</a></sup> | 1,055 | <0.01% |
| Colorado Court of Appeals Judge - Moultrie | statewide |  | Yes | 731,177 | 16.7% | 4,629 | 1 | 1 | 0 | 0 | portions targeted<sup><a href="#opp-3">3</a></sup> | 1,055 | <0.01% |
| Colorado Court of Appeals Judge - Schock | statewide |  | Yes | 716,476 | 16.3% | 4,629 | 1 | 1 | 0 | 0 | compared | 1,055 | <0.01% |
| Colorado Court of Appeals Judge - Sullivan | statewide |  | Yes | 681,532 | 15.5% | 4,629 | 1 | 1 | 1 | 0 | portions targeted<sup><a href="#opp-4">4</a></sup> | 1,055 | <0.01% |
| Colorado Supreme Court Justice - Hood | statewide |  | Yes | 672,135 | 15.3% | 4,629 | 1 | 1 | 1 | 0 | portions targeted<sup><a href="#opp-5">5</a></sup> | 1,055 | <0.01% |
| Proposition 132 (STATUTORY) | statewide |  | Yes/For | 139,537 | 3.2% | 4,666 | 0 | 0 | 1 | 2 | portions targeted<sup><a href="#opp-6">6</a></sup> | 1,055 | <0.01% |
| Proposition 133 (STATUTORY) | statewide |  | Yes/For | 640,964 | 14.6% | 4,666 | 0 | 0 | 0 | 2 | compared | 1,055 | <0.01% |
| Proposition 134 (STATUTORY) | statewide |  | Yes/For | 114,164 | 2.6% | 4,671 | 0 | 1 | 0 | 1 | compared | 1,055 | <0.01% |
| Proposition 135 (STATUTORY) | statewide |  | Yes/For | 100,371 | 2.3% | 4,679 | 0 | 1 | 0 | 0 | portions targeted<sup><a href="#opp-7">7</a></sup> | 1,055 | <0.01% |
| Proposition 136 (STATUTORY) | statewide |  | No/Against | 148,179 | 3.4% | 4,679 | 2 | 1 | 1 | 0 | portions targeted<sup><a href="#opp-8">8</a></sup> | 1,055 | <0.01% |
| Proposition 137 (STATUTORY) | statewide |  | Yes/For | 104,898 | 2.4% | 4,679 | 5 | 0 | 0 | 2 | portions targeted<sup><a href="#opp-9">9</a></sup> | 1,055 | 0.01% |
| Proposition NN (STATUTORY) | statewide |  | Yes/For | 374,964 | 8.6% | 4,683 | 3 | 0 | 1 | 0 | compared | 1,055 | <0.01% |
| 12th Judicial District Ballot Question 7A | multi-county | 6 counties | No/Against | 9,894 | 47.4% | 280 | 1 | 0 | 0 | 0 | compared | 127 | <0.01% |
| 17th Judicial District Ballot Question 7E | multi-county | Adams; Broomfield | Yes/For | 151,877 | 33.2% | 197 | 0 | 0 | 0 | 0 | compared | 221 | <0.01% |
| Allenspark Fire Protection District Ballot Issue 7C | multi-county | Boulder; Larimer | Yes/For | 406 | 0.1% | 1 | 0 | 0 | 0 | 0 | compared | 203 | 94.9% |
| Archuleta County School District 50JT Ballot Issue 5A | multi-county | Archuleta; Hinsdale | Yes/For | 109 | 1.3% | 22 | 0 | 0 | 0 | 0 | compared | 25 | 85.4% |
| BURLINGTON SCHOOL DISTRICT RE-6J BALLOT ISSUE 5D | multi-county | KitCarson; Yuma | Yes/For | 464 | 6.8% | 26 | 0 | 0 | 0 | 0 | compared | 104 | 3.1% |
| Basalt & Rural Fire Protection District Ballot Issue 7A | multi-county | Eagle; Pitkin | Yes/For | 1,932 | 2.9% | 12 | 0 | 0 | 0 | 0 | compared | 120 | 18.6% |
| Bennett Fire Protection District Ballot Issue 7F | multi-county | Adams; Arapahoe | No/Against | 44 | 0.0% | 4 | 0 | 0 | 0 | 0 | compared | 461 | 99.0% |
| Bennett Fire Protection District Ballot Issue 7G | multi-county | Adams; Arapahoe | No/Against | 77 | 0.0% | 4 | 0 | 0 | 0 | 0 | compared | 461 | 98.2% |
| Bennett School District 29J Ballot Issue 5A | multi-county | Adams; Arapahoe | No/Against | 279 | 0.0% | 3 | 0 | 0 | 0 | 0 | compared | 461 | 93.7% |
| Buffalo School District RE-4J Referred Ballot Issue 5A | multi-county | Logan; Morgan; Washington | YES / FOR | 94 | 0.3% | 11 | 0 | 0 | 0 | 0 | compared | 146 | 80.9% |
| Central Colorado Water Conservancy District Ballot Issue 7B | multi-county | Adams; Morgan; Weld | No/Against | 3,660 | 0.6% | 28 | 0 | 0 | 0 | 0 | compared | 285 | 42.7% |
| City of Aurora Ballot Issue 3A | multi-county | Adams; Arapahoe; Douglas | No/Against | 21,205 | 1.8% | 59 | 0 | 0 | 0 | 0 | compared | 566 | 0.72% |
| City of Aurora Ballot Issue 3B | multi-county | Adams; Arapahoe; Douglas | No/Against | 33,018 | 2.8% | 59 | 0 | 0 | 0 | 0 | compared | 566 | 0.04% |
| City of Aurora Ballot Issue 3C | multi-county | Adams; Arapahoe; Douglas | No/Against | 15,102 | 1.3% | 61 | 0 | 0 | 0 | 0 | compared | 566 | 3.0% |
| City of Aurora Ballot Question 3D | multi-county | Adams; Arapahoe; Douglas | No/Against | 3,787 | 0.3% | 58 | 0 | 0 | 0 | 0 | compared | 566 | 41.5% |
| City of Longmont Ballot Issue 3A | multi-county | Boulder; Weld | No/Against | 15,042 | 3.0% | 18 | 0 | 0 | 0 | 0 | compared | 137 | 14.0% |
| City of Longmont Ballot Question 3B | multi-county | Boulder; Weld | Yes/For | 28,676 | 5.7% | 18 | 0 | 0 | 0 | 0 | compared | 137 | 2.3% |
| City of Longmont Ballot Question 3C | multi-county | Boulder; Weld | Yes/For | 5,648 | 1.1% | 18 | 0 | 0 | 0 | 0 | compared | 137 | 47.9% |
| City of Longmont Ballot Question 3D | multi-county | Boulder; Weld | Yes/For | 8,713 | 1.7% | 18 | 0 | 0 | 0 | 0 | compared | 137 | 32.1% |
| City of Northglenn Ballot Issue 3H | multi-county | Adams; Weld | No/Against | 4,811 | 0.8% | 11 | 0 | 0 | 0 | 0 | compared | 275 | 32.6% |
| Conifer Fire Protection District Ballot Issue 7D | multi-county | Douglas; Jefferson | Yes/For | 829 | 0.1% | 1 | 0 | 0 | 0 | 0 | compared | 354 | 84.7% |
| District Court Judge - 11th Judicial District - Hunter | multi-county | Chaffee; Custer; Fremont; Park | Yes | 4,144 | 8.7% | 279 | 1 | 0 | 0 | 0 | compared | 172 | 0.06% |
| District Court Judge - 11th Judicial District - Vise | multi-county | Chaffee; Custer; Fremont; Park | Yes | 4,089 | 8.6% | 279 | 1 | 0 | 0 | 0 | compared | 172 | 0.07% |
| District Court Judge - 12th Judicial District - Gonzales | multi-county | 6 counties | Yes | 6,646 | 31.9% | 280 | 0 | 0 | 0 | 0 | compared | 127 | <0.01% |
| District Court Judge - 12th Judicial District - Hopkins | multi-county | 6 counties | Yes | 5,193 | 24.9% | 280 | 0 | 0 | 0 | 0 | compared | 127 | <0.01% |
| District Court Judge - 13th Judicial District - Christiansen | multi-county | 7 counties | No | 4,038 | 9.8% | 432 | 0 | 0 | 0 | 0 | portions targeted<sup><a href="#opp-10">10</a></sup> | 192 | <0.01% |
| District Court Judge - 14th Judicial District - Schneider | multi-county | Grand; Moffat; Routt | Yes | 7,749 | 24.8% | 316 | 0 | 0 | 0 | 0 | compared | 293 | <0.01% |
| District Court Judge - 15th Judicial District - Johnson | multi-county | Baca; Cheyenne; Kiowa; Prowers | Yes | 1,221 | 16.7% | 257 | 0 | 0 | 0 | 0 | compared | 149 | <0.01% |
| District Court Judge - 17th Judicial District - Datz | multi-county | Adams; Broomfield | Yes | 66,215 | 14.5% | 179 | 0 | 0 | 0 | 0 | compared | 221 | <0.01% |
| District Court Judge - 17th Judicial District - Finn | multi-county | Adams; Broomfield | Yes | 47,259 | 10.3% | 179 | 0 | 0 | 0 | 0 | compared | 221 | <0.01% |
| District Court Judge - 17th Judicial District - Loew | multi-county | Adams; Broomfield | Yes | 68,251 | 14.9% | 179 | 0 | 0 | 0 | 0 | compared | 221 | <0.01% |
| District Court Judge - 17th Judicial District - Ruff | multi-county | Adams; Broomfield | Yes | 57,201 | 12.5% | 179 | 0 | 0 | 0 | 0 | compared | 221 | <0.01% |
| District Court Judge - 17th Judicial District - Southerland | multi-county | Adams; Broomfield | Yes | 66,943 | 14.6% | 179 | 0 | 0 | 0 | 0 | compared | 221 | <0.01% |
| District Court Judge - 1st Judicial District - Contiguglia | multi-county | Gilpin; Jefferson | Yes | 67,119 | 10.5% | 184 | 0 | 0 | 0 | 0 | compared | 265 | <0.01% |
| District Court Judge - 1st Judicial District - Loewer | multi-county | Gilpin; Jefferson | Yes | 77,334 | 12.2% | 184 | 0 | 0 | 0 | 0 | compared | 265 | <0.01% |
| District Court Judge - 1st Judicial District - Miloud | multi-county | Gilpin; Jefferson | Yes | 73,666 | 11.6% | 184 | 0 | 0 | 0 | 0 | compared | 265 | <0.01% |
| District Court Judge - 1st Judicial District - Poland | multi-county | Gilpin; Jefferson | Yes | 83,304 | 13.1% | 184 | 0 | 0 | 0 | 0 | compared | 265 | <0.01% |
| District Court Judge - 1st Judicial District - Rhamey | multi-county | Gilpin; Jefferson | Yes | 69,389 | 10.9% | 184 | 0 | 0 | 0 | 0 | compared | 265 | <0.01% |
| District Court Judge - 1st Judicial District - Russell | multi-county | Gilpin; Jefferson | Yes | 78,887 | 12.4% | 184 | 0 | 0 | 0 | 0 | compared | 265 | <0.01% |
| District Court Judge - 1st Judicial District - Zenisek | multi-county | Gilpin; Jefferson | Yes | 78,957 | 12.4% | 184 | 0 | 0 | 0 | 0 | compared | 265 | <0.01% |
| District Court Judge - 22nd Judicial District - Furse | multi-county | Dolores; Montezuma | Yes | 1,823 | 13.0% | 110 | 0 | 1 | 0 | 0 | compared | 77 | 0.70% |
| District Court Judge - 23rd Judicial District - Baum | multi-county | Douglas; Elbert; Lincoln | YES | 66,674 | 28.0% | 326 | 0 | 0 | 0 | 0 | compared | 226 | <0.01% |
| District Court Judge - 23rd Judicial District - Klingensmith | multi-county | Douglas; Elbert; Lincoln | YES | 37,816 | 15.9% | 326 | 0 | 0 | 0 | 0 | compared | 226 | <0.01% |
| District Court Judge - 23rd Judicial District - Slade | multi-county | Douglas; Elbert; Lincoln | YES | 69,119 | 29.0% | 326 | 0 | 0 | 0 | 0 | portions targeted<sup><a href="#opp-11">11</a></sup> | 226 | <0.01% |
| District Court Judge - 23rd Judicial District - Warhola | multi-county | Douglas; Elbert; Lincoln | YES | 65,987 | 27.7% | 326 | 0 | 1 | 0 | 0 | compared | 226 | <0.01% |
| District Court Judge - 3rd Judicial District - Fowler | multi-county | Huerfano; LasAnimas | Yes | 1,768 | 16.8% | 128 | 0 | 0 | 0 | 0 | compared | 126 | <0.01% |
| District Court Judge - 4th Judicial District - Bain | multi-county | ElPaso; Teller | Yes | 77,975 | 23.2% | 225 | 0 | 0 | 0 | 0 | compared | 162 | <0.01% |
| District Court Judge - 4th Judicial District - Gurney | multi-county | ElPaso; Teller | Yes | 61,055 | 18.2% | 225 | 0 | 0 | 0 | 0 | compared | 162 | <0.01% |
| District Court Judge - 4th Judicial District - McGuire | multi-county | ElPaso; Teller | Yes | 60,384 | 18.0% | 225 | 0 | 0 | 0 | 0 | compared | 162 | <0.01% |
| District Court Judge - 4th Judicial District - Philipps | multi-county | ElPaso; Teller | Yes | 76,558 | 22.8% | 225 | 0 | 0 | 0 | 0 | compared | 162 | <0.01% |
| District Court Judge - 4th Judicial District - Sokol | multi-county | ElPaso; Teller | Yes | 70,369 | 20.9% | 225 | 0 | 0 | 0 | 0 | compared | 162 | <0.01% |
| District Court Judge - 4th Judicial District - Werner | multi-county | ElPaso; Teller | Yes | 67,855 | 20.2% | 225 | 1 | 1 | 0 | 0 | compared | 162 | <0.01% |
| District Court Judge - 7th Judicial District - Jackson | multi-county | 6 counties | Yes | 12,657 | 20.4% | 372 | 0 | 0 | 0 | 0 | portions targeted<sup><a href="#opp-12">12</a></sup> | 172 | <0.01% |
| District Court Judge - 7th Judicial District - Starritt | multi-county | 6 counties | Yes | 12,244 | 19.7% | 372 | 0 | 0 | 0 | 0 | compared | 172 | <0.01% |
| District Court Judge - 9th Judicial District - Myer | multi-county | Garfield; Pitkin; RioBlanco | YES | 11,496 | 15.6% | 125 | 0 | 0 | 0 | 0 | compared | 98 | 0.05% |
| Douglas County School District RE-1 Ballot Issue 5A | multi-county | Douglas; Elbert | NO/AGAINST | 17,760 | 7.5% | 209 | 0 | 0 | 0 | 0 | compared | 224 | 0.03% |
| Eagle County School District RE50J Ballot Issue 5B | multi-county | Eagle; Garfield; Routt | Yes/For | 3,401 | 3.0% | 30 | 0 | 0 | 0 | 0 | compared | 152 | 11.2% |
| Elbert Fire Protection District Ballot Issue 7B | multi-county | ElPaso; Elbert | NO | 541 | 0.2% | 7 | 0 | 0 | 0 | 0 | compared | 163 | 88.2% |
| Evergreen Fire Protection District Ballot Issue 7B | multi-county | ClearCreek; Jefferson | Yes/For | 6,163 | 1.0% | 71 | 0 | 0 | 0 | 0 | compared | 265 | 29.1% |
| Front Range Passenger Rail District Ballot Issue 7A | multi-county | 12 counties | Yes/For | 55,766 | 1.5% | 978 | 0 | 0 | 0 | 0 | portions targeted<sup><a href="#opp-13">13</a></sup> | 927 | 0.15%<sup><a href="#opp-14">14</a></sup> |
| Greater Brighton Fire Protection District Ballot Issue 7D | multi-county | Adams; Weld | No/Against | 1,544 | 0.3% | 16 | 0 | 0 | 0 | 0 | compared | 275 | 69.8% |
| Groundwater Management Subdistrict of the Central Colorad…<sup><a href="#opp-15">15</a></sup> | multi-county | Adams; Morgan; Weld | No/Against | 1,993 | 0.3% | 13 | 0 | 0 | 0 | 0 | compared | 285 | 62.9% |
| Holyoke School District No RE 1J Ballot Question #5A | multi-county | Phillips; Sedgwick; Yuma | Yes/For | 632 | 9.1% | 24 | 0 | 0 | 0 | 0 | compared | 105 | 0.89% |
| Jefferson County School District R-1 Ballot Issue 5A | multi-county | Broomfield; Jefferson | Yes/For | 327 | 0.1% | 136 | 0 | 0 | 0 | 0 | compared | 280 | 93.7% |
| Jefferson County School District R-1 Ballot Issue 5B | multi-county | Broomfield; Jefferson | No/Against | 7,302 | 1.1% | 136 | 0 | 0 | 0 | 0 | compared | 280 | 23.1% |
| Poudre Valley Fire Protection District Ballot Issue 7E | multi-county | Larimer; Weld | Yes/For | 3,828 | 0.7% | 16 | 0 | 0 | 0 | 0 | compared | 229 | 46.3% |
| Regent of the University of Colorado - Congressional Dist…<sup><a href="#opp-16">16</a></sup> | multi-county | 11 counties | Edie Hooton | 158,741 | 9.7% | 771 | 0 | 0 | 0 | 0 | compared | 441 | <0.01% |
| Regent of the University of Colorado - Congressional Dist…<sup><a href="#opp-17">17</a></sup> | multi-county | 5 counties | Ilana Spiegel | 86,906 | 3.6% | 162 | 0 | 0 | 0 | 0 | compared | 586 | <0.01% |
| Regent of the University of Colorado - Congressional Dist…<sup><a href="#opp-18">18</a></sup> | multi-county | 11 counties | Nolbert Chavez | 68,078 | 4.2% | 604 | 1 | 0 | 0 | 0 | compared | 677 | <0.01% |
| Regional Transportation District Director - District B | multi-county | Adams; Denver | John Glenn | 4,522 | 0.4% | 22 | 0 | 0 | 0 | 0 | compared | 251 | 59.2% |
| Regional Transportation District Director - District J | multi-county | Adams; Jefferson | Coleman Erickson | 0 |  | 44 | 0 | 0 | 0 | 0 | compared |  |  |
| Regional Transportation District Director - District K | multi-county | Adams; Weld | Jessica Sandgren | 2,364 | 0.4% | 33 | 0 | 0 | 0 | 0 | compared | 275 | 57.7% |
| Regional Transportation District Director - District L | multi-county | Adams; Jefferson | Ian Harwick | 0 |  | 44 | 0 | 0 | 0 | 0 | compared |  |  |
| Regional Transportation District Director - District N | multi-county | Arapahoe; Jefferson | Cindy Arcuri | 0 |  | 56 | 0 | 0 | 0 | 0 | compared |  |  |
| Representative to the 120th United States Congress - Dist…<sup><a href="#opp-19">19</a></sup> | multi-county | Arapahoe; Denver; Jefferson | Melat Kiros | 196,012 | 10.9% | 77 | 0 | 0 | 0 | 0 | compared | 433 | <0.01% |
| Representative to the 120th United States Congress - Dist…<sup><a href="#opp-20">20</a></sup> | multi-county | 11 counties | Joe Neguse | 191,145 | 11.7% | 771 | 0 | 0 | 0 | 0 | compared | 441 | <0.01% |
| Representative to the 120th United States Congress - Dist…<sup><a href="#opp-21">21</a></sup> | multi-county | 26 counties | Jeff Hurd | 6,200 | 1.2% | 1,480 | 0 | 0 | 0 | 0 | compared | 619 | 2.4% |
| Representative to the 120th United States Congress - Dist…<sup><a href="#opp-22">22</a></sup> | multi-county | 21 counties | Eileen Laubacher | 3,525 | 0.2% | 1,201 | 0 | 0 | 0 | 0 | compared | 883 | 49.3% |
| Representative to the 120th United States Congress - Dist…<sup><a href="#opp-23">23</a></sup> | multi-county | 5 counties | Jason Crow | 102,733 | 4.2% | 162 | 1 | 0 | 1 | 0 | compared | 586 | <0.01% |
| Representative to the 120th United States Congress - Dist…<sup><a href="#opp-24">24</a></sup> | multi-county | 11 counties | Brittany Pettersen | 93,060 | 5.7% | 604 | 1 | 0 | 0 | 0 | compared | 677 | <0.01% |
| Representative to the 120th United States Congress - Dist…<sup><a href="#opp-25">25</a></sup> | multi-county | Adams; Larimer; Weld | Manny Rutinel | 43,245 | 4.5% | 180 | 0 | 0 | 0 | 0 | compared | 403 | 0.02% |
| Roaring Fork School District RE-1 Ballot Issue 5C: Mill L…<sup><a href="#opp-26">26</a></sup> | multi-county | Eagle; Garfield; Pitkin | YES | 3,167 | 2.7% | 42 | 0 | 0 | 0 | 0 | compared | 158 | 13.0% |
| Rye Fire Protection District Ballot Issue 7B | multi-county | Custer; Huerfano; Pueblo | Yes/For | 584 | 0.4% | 4 | 0 | 0 | 0 | 0 | compared | 182 | 70.5% |
| State Board of Education Member - Congressional District 1 | multi-county | Arapahoe; Denver; Jefferson | Lisa Escárcega | 199,939 | 11.1% | 77 | 0 | 0 | 0 | 0 | compared | 433 | <0.01% |
| State Board of Education Member - Congressional District 3 | multi-county | 26 counties | Sherri M Wright | 6,192 | 1.2% | 1,480 | 0 | 0 | 0 | 0 | compared | 619 | 2.4% |
| State Board of Education Member - Congressional District 7 | multi-county | 11 counties | Karla Esser | 84,645 | 5.2% | 604 | 1 | 1 | 0 | 0 | compared | 677 | <0.01% |
| State Representative - District 1 | multi-county | Denver; Jefferson | Javier Mabrey | 14,074 | 1.1% | 4 | 0 | 0 | 0 | 0 | compared | 303 | 19.5% |
| State Representative - District 13 | multi-county | 6 counties | Consuelo Redhorse | 8,583 | 16.0% | 443 | 1 | 0 | 0 | 0 | compared | 194 | <0.01% |
| State Representative - District 18 | multi-county | ElPaso; Teller | Amy T Paschal | 8,080 | 2.4% | 26 | 0 | 0 | 0 | 0 | compared | 162 | 15.2% |
| State Representative - District 19 | multi-county | Boulder; Weld | Jillaire McMillan | 8,529 | 1.7% | 43 | 0 | 0 | 0 | 0 | compared | 137 | 32.9% |
| State Representative - District 24 | multi-county | Adams; Jefferson | Lisa Feret | 13,188 | 1.3% | 26 | 0 | 0 | 0 | 0 | compared | 436 | 7.1% |
| State Representative - District 26 | multi-county | Eagle; Moffat; RioBlanco; Routt | Meghan Lukens | 7,195 | 10.2% | 295 | 0 | 0 | 0 | 0 | compared | 127 | 0.17% |
| State Representative - District 29 | multi-county | Adams; Jefferson | Lori Goldstein | 12,841 | 1.2% | 20 | 0 | 0 | 0 | 0 | compared | 436 | 7.6% |
| State Representative - District 3 | multi-county | Arapahoe; Denver | Gena Ozols | 14,292 | 1.2% | 14 | 0 | 0 | 0 | 0 | compared | 281 | 19.0% |
| State Representative - District 33 | multi-county | Adams; Broomfield; Weld | Kenny Van Nguyen | 15,402 | 2.5% | 96 | 0 | 0 | 0 | 0 | compared | 295 | 2.7% |
| State Representative - District 35 | multi-county | Adams; Jefferson | Lorena Garcia | 0 |  | 11 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 36 | multi-county | Adams; Arapahoe | Michael Carter | 13,756 | 1.4% | 14 | 0 | 0 | 0 | 0 | compared | 461 | 4.1% |
| State Representative - District 38 | multi-county | Arapahoe; Jefferson | Gretchen Rydin | 22,158 | 1.9% | 26 | 0 | 0 | 0 | 0 | compared | 487 | 1.2% |
| State Representative - District 47 | multi-county | 9 counties | Ty Winter | 9,307 | 5.6% | 490 | 0 | 0 | 0 | 0 | compared | 207 | 0.36% |
| State Representative - District 48 | multi-county | Adams; Weld | Carlos Barron | 3,518 | 0.6% | 23 | 0 | 0 | 0 | 0 | compared | 275 | 44.1% |
| State Representative - District 49 | multi-county | Boulder; ClearCreek; Gilpin; Larimer | Lesley Smith | 18,817 | 2.5% | 205 | 0 | 0 | 0 | 0 | compared | 205 | 8.6% |
| State Representative - District 54 | multi-county | Delta; Mesa | Jason Bias | 13,910 | 13.9% | 85 | 0 | 0 | 0 | 0 | compared | 203 | <0.01% |
| State Representative - District 56 | multi-county | 7 counties | Chris Richardson | 23,557 | 1.8% | 255 | 0 | 0 | 0 | 0 | compared | 626 | 0.42% |
| State Representative - District 57 | multi-county | Eagle; Garfield; Pitkin | Elizabeth Velasco | 8,884 | 7.5% | 83 | 0 | 0 | 0 | 0 | compared | 158 | 0.31% |
| State Representative - District 58 | multi-county | 8 counties | Larry Don Suckla | 0 |  | 401 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 59 | multi-county | Archuleta; LaPlata; Montezuma | Katie Stewart | 8,247 | 16.1% | 143 | 0 | 0 | 0 | 0 | compared | 119 | <0.01% |
| State Representative - District 60 | multi-county | 5 counties | Matt Alexander | 13,789 | 7.2% | 250 | 0 | 0 | 0 | 0 | compared | 237 | 0.02% |
| State Representative - District 61 | multi-county | Arapahoe; Douglas | Eliza Hamrick | 8,720 | 1.1% | 26 | 0 | 0 | 0 | 0 | compared | 393 | 11.3% |
| State Representative - District 62 | multi-county | 8 counties | Matthew Martinez | 6,455 | 3.9% | 315 | 0 | 0 | 0 | 0 | compared | 204 | 2.0% |
| State Representative - District 63 | multi-county | 7 counties | Dusty Johnson | 0 |  | 395 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 64 | multi-county | Larimer; Weld | Scott L. Slaugh | 4,785 | 0.9% | 37 | 0 | 0 | 0 | 0 | compared | 229 | 38.2% |
| State Representative - District 65 | multi-county | Larimer; Weld | Lori Garcia Sander | 0 |  | 34 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 9 | multi-county | Arapahoe; Denver | Monica VanBuskirk | 20,310 | 1.7% | 14 | 0 | 0 | 0 | 0 | compared | 281 | 9.4% |
| State Senator - District 1 | multi-county | 7 counties | Byron Pelton | 25,499 | 13.4% | 429 | 0 | 0 | 0 | 0 | compared | 186 | <0.01% |
| State Senator - District 15 | multi-county | Boulder; Larimer | Janice Marchman | 12,917 | 1.7% | 25 | 0 | 0 | 0 | 0 | compared | 203 | 18.5% |
| State Senator - District 17 | multi-county | Boulder; Weld | Katie Wallace | 43,539 | 8.6% | 31 | 0 | 0 | 0 | 0 | compared | 137 | 0.31% |
| State Senator - District 21 | multi-county | Adams; Arapahoe | Adrienne Benavidez | 16,272 | 1.7% | 31 | 0 | 0 | 0 | 0 | compared | 461 | 2.3% |
| State Senator - District 25 | multi-county | Adams; Broomfield; Weld | William Lindstedt | 26,754 | 4.4% | 112 | 0 | 0 | 0 | 0 | compared | 295 | 0.19% |
| State Senator - District 27 | multi-county | Arapahoe; Douglas | Tom Sullivan | 17,573 | 2.3% | 45 | 0 | 0 | 0 | 0 | compared | 393 | 1.2% |
| State Senator - District 32 | multi-county | Arapahoe; Denver; Jefferson | Emily Sirota | 37,542 | 2.1% | 20 | 0 | 0 | 0 | 0 | compared | 433 | 1.3% |
| State Senator - District 35 | multi-county | 13 counties | Rod Pelton | 34,383 | 9.2% | 732 | 0 | 0 | 0 | 0 | compared | 178 | 0.03% |
| State Senator - District 4 | multi-county | 8 counties | Teddy Collins | 11,359 | 1.2% | 417 | 0 | 0 | 0 | 1 | compared | 380 | 10.3% |
| State Senator - District 7 | multi-county | Delta; Mesa | Janice Rich | 0 |  | 164 | 0 | 0 | 0 | 0 | compared |  |  |
| State Senator - District 8 | multi-county | 10 counties | Dylan Roberts | 14,864 | 9.3% | 785 | 0 | 0 | 0 | 0 | compared | 211 | <0.01% |
| Telluride School District R-1 Ballot Issue 5A: Save our S…<sup><a href="#opp-27">27</a></sup> | multi-county | Dolores; SanMiguel | Yes/For | 781 | 14.2% | 78 | 0 | 0 | 0 | 0 | compared | 114 | 0.03% |
| Timberline Fire Protection District Ballot Issue 7B | multi-county | Boulder; Gilpin | YES/FOR | 479 | 0.1% | 46 | 0 | 0 | 0 | 0 | compared | 97 | 93.9% |
| Town of Basalt Ballot Issue 3A: Increase Sales Tax for Pu…<sup><a href="#opp-28">28</a></sup> | multi-county | Eagle; Pitkin | Yes/For | 61 | 0.1% | 2 | 0 | 0 | 0 | 0 | compared | 120 | 94.9% |
| Town of Berthoud Ballot Issue 3G | multi-county | Larimer; Weld | No/Against | 1,448 | 0.3% | 5 | 0 | 0 | 0 | 0 | compared | 229 | 74.7% |
| Town of Erie Ballot Issue 3E | multi-county | Boulder; Weld | Yes/For | 3,034 | 0.6% | 15 | 0 | 0 | 0 | 0 | compared | 137 | 67.4% |
| Town of Erie Ballot Issue 3F | multi-county | Boulder; Weld | No/Against | 3,644 | 0.7% | 15 | 0 | 0 | 0 | 0 | compared | 137 | 62.2% |
| Town of Green Mountain Falls - Mayor | multi-county | ElPaso; Teller | Todd Dixon | 0 |  | 0 | 0 | 0 | 0 | 0 | no card examined |  |  |
| Town of Green Mountain Falls - Trustee | multi-county | ElPaso; Teller | Brandy Moralez; Ted Hunt Watson II | 0 |  | 0 | 0 | 0 | 0 | 0 | no card examined |  |  |
| Town of Green Mountain Falls Ballot Issue 3A | multi-county | ElPaso; Teller | No/Against | 132 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 162 | 97.0%<sup><a href="#opp-29">29</a></sup> |
| Town of Lochbuie Trustee | multi-county | Adams; Weld | Shannon Donnelly; Catherine Moya; Kat…<sup><a href="#opp-30">30</a></sup> | 50 | 0.0% | 4 | 0 | 0 | 0 | 0 | compared | 275 | 98.8% |
| Upper San Juan Health Service District Ballot Issue 7B | multi-county | Archuleta; Hinsdale; Mineral | Yes/For | 3,855 | 43.0% | 22 | 0 | 0 | 0 | 0 | compared | 27 | 0.19% |
| Weld County School District RE-5J Ballot Issue 5A | multi-county | Larimer; Weld | Yes/For | 1,175 | 0.2% | 8 | 0 | 0 | 0 | 0 | compared | 229 | 79.0% |
| Weld County School District RE-8 Ballot Issue 5C | multi-county | Broomfield; Weld | No/Against | 261 | 0.1% | 3 | 0 | 0 | 0 | 0 | compared | 189 | 88.5% |
| West Grand School District 1-JT. Ballot Issue 5A | multi-county | Eagle; Grand; Summit | YES/FOR | 520 | 0.7% | 15 | 0 | 0 | 0 | 0 | compared | 133 | 63.9% |
| West Metro Fire Protection District Ballot Issue 7C | multi-county | Douglas; Jefferson | Yes/For | 32,242 | 3.8% | 61 | 0 | 0 | 0 | 0 | compared | 354 | 0.15% |
| Windsor-Severance Fire Protection District Ballot Issue 7F | multi-county | Larimer; Weld | No/Against | 4,921 | 0.9% | 27 | 0 | 0 | 0 | 0 | compared | 229 | 37.1% |
| Yampa Valley Regional Transportation Authority Ballot Iss…<sup><a href="#opp-31">31</a></sup> | multi-county | Moffat; Routt | Yes/For | 2,375 | 12.0% | 180 | 0 | 0 | 0 | 0 | compared | 186 | <0.01% |
| 5-H LLC R-2 Zoning | single county | Chaffee | NO/AGAINST | 892 | 6.8% | 18 | 0 | 0 | 0 | 0 | compared | 48 | 20.4% |
| Adams County Assessor | single county | Adams | Thomas Swingle | 66,375 | 15.9% | 88 | 0 | 0 | 0 | 0 | compared | 201 | <0.01% |
| Adams County Clerk and Recorder | single county | Adams | Josh Zygielbaum | 53,653 | 12.9% | 88 | 0 | 0 | 0 | 0 | compared | 201 | <0.01% |
| Adams County Commissioner - District 3 | single county | Adams | Emma Pinter | 0 |  | 88 | 0 | 0 | 0 | 0 | compared |  |  |
| Adams County Commissioner - District 4 | single county | Adams | Karen DeAguero | 52,711 | 12.6% | 88 | 0 | 0 | 0 | 0 | compared | 201 | <0.01% |
| Adams County Coroner | single county | Adams | Monica Broncucia-Jordan | 0 |  | 88 | 0 | 0 | 0 | 0 | compared |  |  |
| Adams County Court Judge - Jimenez | single county | Adams | Yes | 58,579 | 14.1% | 88 | 0 | 0 | 0 | 0 | compared | 201 | <0.01% |
| Adams County Court Judge - Vielma | single county | Adams | Yes | 56,051 | 13.5% | 88 | 0 | 0 | 0 | 0 | compared | 201 | <0.01% |
| Adams County Fire Protection District Ballot Issue 6E | single county | Adams | Yes/For | 3,100 | 0.7% | 10 | 0 | 0 | 0 | 0 | compared | 201 | 48.6% |
| Adams County Sheriff | single county | Adams | Gene R. Claps | 49,940 | 12.0% | 88 | 0 | 0 | 0 | 0 | compared | 201 | <0.01% |
| Adams County Treasurer | single county | Adams | Jason Anaya-Ledeboer | 0 |  | 88 | 0 | 0 | 0 | 0 | compared |  |  |
| Akron Rural Fire Protection District Referred Ballot Issu…<sup><a href="#opp-32">32</a></sup> | single county | Washington | YES/FOR | 189 | 7.7% | 13 | 0 | 0 | 0 | 0 | compared | 66 | 8.2% |
| Alamosa County Assessor | single county | Alamosa | Jason Duncan | 0 |  | 103 | 0 | 0 | 0 | 0 | compared |  |  |
| Alamosa County Clerk and Recorder | single county | Alamosa | Tina Espinoza | 0 |  | 103 | 0 | 0 | 0 | 0 | compared |  |  |
| Alamosa County Commissioner - District 2 | single county | Alamosa | Arlan Van Ry | 196 | 3.1% | 103 | 0 | 0 | 0 | 0 | compared | 104 | 20.6% |
| Alamosa County Coroner | single county | Alamosa | Joseph Dzuris | 0 |  | 103 | 0 | 0 | 0 | 0 | compared |  |  |
| Alamosa County Court Judge - Walzl | single county | Alamosa | Yes | 2,415 | 38.6% | 103 | 0 | 0 | 0 | 0 | compared | 104 | <0.01% |
| Alamosa County Sheriff | single county | Alamosa | Robert Jackson | 0 |  | 103 | 0 | 0 | 0 | 0 | compared |  |  |
| Alamosa County Surveyor | single county | Alamosa | Anthony James Martin | 0 |  | 103 | 0 | 0 | 0 | 0 | compared |  |  |
| Alamosa County Treasurer | single county | Alamosa | Amy McKinley | 0 |  | 103 | 0 | 0 | 0 | 0 | compared |  |  |
| Arapahoe County Assessor | single county | Arapahoe | PK Kaiser | 80,099 | 14.8% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| Arapahoe County Clerk and Recorder | single county | Arapahoe | Joan Lopez | 93,752 | 17.4% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| Arapahoe County Commissioner - District 4 | single county | Arapahoe | Leslie Summey | 19,599 | 3.6% | 24 | 0 | 0 | 0 | 0 | compared | 281 | 0.70% |
| Arapahoe County Coroner | single county | Arapahoe | Casey Bitting | 0 |  | 152 | 0 | 0 | 0 | 0 | compared |  |  |
| Arapahoe County Court Judge - Apostoli | single county | Arapahoe | Yes | 93,967 | 17.4% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| Arapahoe County Court Judge - Clark | single county | Arapahoe | Yes | 67,410 | 12.5% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| Arapahoe County Court Judge - Rowles-Stokes | single county | Arapahoe | Yes | 88,104 | 16.3% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| Arapahoe County School District #6 Littleton Public Schoo…<sup><a href="#opp-33">33</a></sup> | single county | Arapahoe | Yes/For | 5,491 | 1.0% | 29 | 0 | 0 | 0 | 0 | compared | 281 | 25.2% |
| Arapahoe County Sheriff | single county | Arapahoe | Tyler Scott Brown | 80,815 | 15.0% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| Arapahoe County Treasurer | single county | Arapahoe | Michael Westerberg | 111,835 | 20.7% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| Archuleta County Assessor | single county | Archuleta | Johanna Tully-Elliott | 0 |  | 23 | 0 | 0 | 0 | 0 | compared |  |  |
| Archuleta County Clerk and Recorder | single county | Archuleta | Kristy Archuleta | 0 |  | 23 | 0 | 0 | 0 | 0 | compared |  |  |
| Archuleta County Commissioner - District 3 | single county | Archuleta | Randy Betts | 0 |  | 23 | 0 | 0 | 0 | 0 | compared |  |  |
| Archuleta County Coroner | single county | Archuleta | Brad Hunt | 0 |  | 23 | 0 | 0 | 0 | 0 | compared |  |  |
| Archuleta County Sheriff | single county | Archuleta | Mike Le Roux | 0 |  | 23 | 0 | 0 | 0 | 0 | compared |  |  |
| Archuleta County Surveyor | single county | Archuleta | Ron Sutcliffe | 0 |  | 23 | 0 | 0 | 0 | 0 | compared |  |  |
| Archuleta County Treasurer | single county | Archuleta | Elsa P. White | 0 |  | 23 | 0 | 0 | 0 | 0 | compared |  |  |
| Arickaree School District R-2 Referred Ballot Question 4A | single county | Washington | YES/FOR | 78 | 3.2% | 4 | 0 | 0 | 0 | 0 | compared | 66 | 36.0% |
| Arvada Fire Protection District Ballot Issue 6C | single county | Jefferson | No/Against | 1,175 | 0.2% | 35 | 0 | 0 | 0 | 0 | compared | 263 | 79.0% |
| Avon Station Metropolitan District Ballot Issue 6A | single county | Eagle | No/Against | 7 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 86 | 99.4%<sup><a href="#opp-29">29</a></sup> |
| BALLOT QUESTION NO. 2A - IMPOSITION OF ONE-QUARTER PERCEN…<sup><a href="#opp-34">34</a></sup> | single county | Pueblo | No/Against | 10,639 | 7.6% | 52 | 0 | 0 | 0 | 0 | compared | 173 | 0.15% |
| BALLOT QUESTION NO. 2B - ADDITIONAL ONE-SIXTH OF ONE PERC…<sup><a href="#opp-35">35</a></sup> | single county | Pueblo | Yes/For | 8,279 | 5.9% | 52 | 0 | 0 | 0 | 0 | compared | 173 | 0.66% |
| Baca County Assessor | single county | Baca | Crista D. Figgins | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Baca County Clerk and Recorder | single county | Baca | Sharon Dubois | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Baca County Commissioner - District 2 | single county | Baca | Tyson Chick | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Baca County Coroner | single county | Baca | Everett Brisendine | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Baca County Sheriff | single county | Baca | Aaron Mack Shiplett | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Baca County Treasurer | single county | Baca | Jozy Stegman | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Bent County Assessor | single county | Bent | Amanda Baker | 0 |  | 45 | 0 | 0 | 0 | 0 | compared |  |  |
| Bent County Clerk and Recorder | single county | Bent | Lynda G Moss | 0 |  | 45 | 0 | 0 | 0 | 0 | compared |  |  |
| Bent County Commissioner - District 2 | single county | Bent | C J Gallegos | 0 |  | 45 | 0 | 0 | 0 | 0 | compared |  |  |
| Bent County Coroner | single county | Bent | Jason E Nichols | 0 |  | 45 | 0 | 0 | 0 | 0 | compared |  |  |
| Bent County Sheriff | single county | Bent | Jake R Six | 0 |  | 45 | 0 | 0 | 0 | 0 | compared |  |  |
| Bent County Treasurer | single county | Bent | Jennifer M Godfrey | 0 |  | 45 | 0 | 0 | 0 | 0 | compared |  |  |
| Blue Mountain Water District Ballot Issue 6A | single county | Jefferson | Yes/For | 149 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 97.1%<sup><a href="#opp-29">29</a></sup> |
| Boulder County Assessor | single county | Boulder | Cynthia Braddock | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Boulder County Ballot Question 200 | single county | Boulder | Yes/For | 52,023 | 14.7% | 53 | 0 | 0 | 0 | 0 | compared | 96 | 0.09% |
| Boulder County Ballot Question 201 | single county | Boulder | Three commissioners resident in distr…<sup><a href="#opp-36">36</a></sup> | 6,112 | 1.7% | 53 | 0 | 0 | 0 | 0 | compared | 96 | 44.9% |
| Boulder County Clerk and Recorder | single county | Boulder | Molly Fitzpatrick | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Boulder County Commissioner - District 3 | single county | Boulder | Ashley Stolzmann | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Boulder County Coroner | single county | Boulder | Jeff Martin | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Boulder County Court Judge - Brodsky | single county | Boulder | Yes | 74,877 | 21.1% | 43 | 0 | 0 | 0 | 0 | compared | 96 | <0.01% |
| Boulder County Court Judge - Haenselman | single county | Boulder | Yes | 62,179 | 17.5% | 43 | 0 | 0 | 0 | 0 | compared | 96 | 0.02% |
| Boulder County Court Judge - Malkinson | single county | Boulder | Yes | 63,745 | 18.0% | 43 | 1 | 0 | 0 | 0 | compared | 96 | 0.45% |
| Boulder County Sheriff | single county | Boulder | Curtis Johnson | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Boulder County Surveyor | single county | Boulder | Kayce D. W. Keane | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Boulder County Treasurer | single county | Boulder | Rachel Friend | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Broomfield Ballot Question No. 1A (Increasing Lodging Tax) | single county | Broomfield | Yes/For | 533 | 1.3% | 91 | 0 | 0 | 0 | 0 | compared | 92 | 56.1% |
| Broomfield Ballot Question No. 1B | single county | Broomfield | Yes/For | 18,276 | 44.6% | 91 | 0 | 0 | 0 | 0 | compared | 92 | <0.01% |
| Buena Vista Inclusion | single county | Chaffee | For inclusion | 1,246 | 9.4% | 6 | 0 | 0 | 0 | 0 | compared | 48 | 10.7% |
| CANON CITY SCHOOL DISTRICT RE-1 ISSUE 4A: MILL LEVY OVERR…<sup><a href="#opp-37">37</a></sup> | single county | Fremont | Yes/For | 2,663 | 12.7% | 71 | 0 | 0 | 0 | 0 | compared | 106 | 0.13% |
| CITY OF CÃNON CITY ISSUE 2A | single county | Fremont | Yes/For | 2,052 | 9.8% | 40 | 0 | 0 | 0 | 0 | compared | 106 | 0.61% |
| CITY OF IDAHO SPRINGS BALLOT ISSUE 2A | single county | ClearCreek | Yes/For | 10 | 0.2% | 23 | 0 | 0 | 0 | 0 | compared | 150 | 87.2% |
| CLEAR CREEK SCHOOL DISTRICT NO. RE-1 BALLOT ISSUE 4A | single county | ClearCreek | No/Against | 404 | 7.7% | 145 | 0 | 0 | 0 | 0 | compared | 150 | 0.36% |
| COSTILLA COUNTY AMBULANCE DISTRICT BALLOT ISSUE 6A | single county | Costilla | No/Against | 10 | 0.4% | 50 | 0 | 0 | 0 | 0 | compared | 51 | 90.9% |
| Chaffee County Assessor | single county | Chaffee | Janie Williams | 0 |  | 48 | 0 | 0 | 0 | 0 | compared |  |  |
| Chaffee County Clerk and Recorder | single county | Chaffee | Sophia Gibb | 0 |  | 48 | 0 | 0 | 0 | 0 | compared |  |  |
| Chaffee County Coroner | single county | Chaffee | Jeff Graf | 0 |  | 48 | 0 | 0 | 0 | 0 | compared |  |  |
| Chaffee County Sheriff | single county | Chaffee | Andy Rohrich | 0 |  | 48 | 0 | 0 | 0 | 0 | compared |  |  |
| Chaffee County Treasurer | single county | Chaffee | Jolene Ellis | 0 |  | 48 | 0 | 0 | 0 | 0 | compared |  |  |
| Cheyenne County Assessor | single county | Cheyenne | Lacey Welsh | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Cheyenne County Clerk and Recorder | single county | Cheyenne | Allison Brown | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Cheyenne County Commissioner - District 2 | single county | Cheyenne | Ronald R Smith | 417 | 46.8% | 58 | 0 | 0 | 0 | 0 | compared | 64 | <0.01% |
| Cheyenne County Coroner | single county | Cheyenne | Donna March | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Cheyenne County Sheriff | single county | Cheyenne | Joseph Conner | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Cheyenne County Treasurer | single county | Cheyenne | Gaila Mitchek | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| City and County of Broomfield Councilmember Ward 1 (1 Year) | single county | Broomfield | Katie Peterson | 0 |  | 10 | 0 | 0 | 0 | 0 | compared |  |  |
| City of Aspen Ballot Issue 2A: Debt for Water Treatment F…<sup><a href="#opp-38">38</a></sup> | single county | Pitkin | Yes/For | 2,177 | 11.6% | 22 | 0 | 0 | 0 | 0 | compared | 90 | 0.58% |
| City of Boulder Ballot Issue 2J | single county | Boulder | Yes/For | 8,740 | 2.5% | 17 | 0 | 0 | 0 | 0 | compared | 96 | 31.8% |
| City of Boulder Ballot Issue 2K | single county | Boulder | No/Against | 4,341 | 1.2% | 17 | 0 | 0 | 0 | 0 | compared | 96 | 56.7% |
| City of Boulder Ballot Question 2L | single county | Boulder | For the Measure | 29,140 | 8.2% | 17 | 0 | 0 | 0 | 0 | compared | 96 | 2.1% |
| City of Boulder Ballot Question 2M | single county | Boulder | For the Measure | 4,518 | 1.3% | 17 | 0 | 0 | 0 | 0 | compared | 96 | 55.4% |
| City of Boulder Council Candidates | single county | Boulder | Tina Marquis; Jill Adler Grano; Ryan …<sup><a href="#opp-39">39</a></sup> | 2,434 | 0.7% | 15 | 0 | 0 | 0 | 0 | compared | 96 | 72.8% |
| City of Boulder Mayoral Candidates | single county | Boulder | Aaron Brockett | 10,396 | 2.9% | 15 | 0 | 0 | 0 | 0 | compared | 96 | 25.5%<sup><a href="#opp-40">40</a></sup> |
| City of Castle Pines Ballot Question 300 | single county | Douglas | YES | 3,548 | 1.6% | 9 | 0 | 0 | 0 | 0 | compared | 207 | 19.7% |
| City of Castle Pines Ballot Question 301 | single county | Douglas | YES | 2,357 | 1.1% | 9 | 0 | 0 | 0 | 0 | compared | 207 | 34.0% |
| City of Centennial Ballot Issue 2A | single county | Arapahoe | No/Against | 11,495 | 2.1% | 29 | 0 | 0 | 0 | 0 | compared | 281 | 5.5% |
| City of Central Alderman | single county | Gilpin | Kathy Walker; Eric Langan | 12 | 0.3% | 5 | 0 | 0 | 0 | 0 | compared | 54 | 92.4% |
| City of Central Mayor | single county | Gilpin | Chuck Spencer | 0 |  | 5 | 0 | 0 | 0 | 0 | compared |  |  |
| City of Cherry Hills Village Ballot Question 2C | single county | Arapahoe | Yes/For | 2,391 | 0.4% | 0 | 0 | 0 | 0 | 0 | no card examined | 281 | 54.9%<sup><a href="#opp-29">29</a></sup> |
| City of Cherry Hills Village Councilmember District 2 | single county | Arapahoe | Bill Lucas | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| City of Cherry Hills Village Councilmember District 4 | single county | Arapahoe | Doug Kelsall | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| City of Cherry Hills Village Councilmember District 6 | single county | Arapahoe | Robert Eber | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| City of Cherry Hills Village Mayor | single county | Arapahoe | Susan Maguire | 1,602 | 0.3% | 1 | 0 | 0 | 0 | 0 | compared | 281 | 66.9% |
| City of Cortez Ballot Question 2A | single county | Montezuma | No/Against | 153 | 1.2% | 17 | 0 | 0 | 0 | 0 | compared | 70 | 66.8% |
| City of Cripple Creek Ballot Question 2A | single county | Teller | Yes/For | 68 | 0.5% | 2 | 0 | 0 | 0 | 0 | compared | 74 | 84.5% |
| City of Edgewater Ballot Issue 2K | single county | Jefferson | Yes/For | 224 | 0.0% | 2 | 0 | 0 | 0 | 0 | compared | 263 | 95.6% |
| City of Evans Ballot Issue 2C | single county | Weld | Yes/For | 1,288 | 0.8% | 5 | 0 | 0 | 0 | 0 | compared | 149 | 54.6% |
| City of Evans Mayor | single county | Weld | Alicia Johnson | 2,357 | 1.5% | 5 | 0 | 0 | 0 | 0 | compared | 149 | 32.9% |
| City of Evans Ward 1 Council Member 2Yr | single county | Weld | Derek S. Ward | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| City of Evans Ward 1 Council Member 4Yr | single county | Weld | Consuelo G. Lopez | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| City of Evans Ward 3 Council Member | single county | Weld | Ryan C. Schuiling | 184 | 0.1% | 2 | 0 | 0 | 0 | 0 | compared | 149 | 91.7% |
| City of Glendale Ballot Question 2B | single county | Arapahoe | Yes/For | 252 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 281 | 93.9%<sup><a href="#opp-29">29</a></sup> |
| City of Greeley Ballot Issue 2F | single county | Weld | No/Against | 14,176 | 9.3% | 43 | 0 | 0 | 0 | 0 | compared | 149 | 0.11% |
| City of Lafayette Ballot Issue 2A | single county | Boulder | Yes/For | 5,391 | 1.5% | 5 | 0 | 0 | 0 | 0 | compared | 96 | 49.4% |
| City of Lakewood Ballot Issue 2G | single county | Jefferson | No/Against | 14,328 | 2.3% | 32 | 0 | 0 | 0 | 0 | compared | 263 | 5.6% |
| City of Lakewood Ballot Question 2H | single county | Jefferson | Yes/For | 31,802 | 5.0% | 32 | 0 | 0 | 0 | 0 | compared | 263 | 0.16% |
| City of Lakewood Ballot Question 2I | single county | Jefferson | Yes/For | 23,434 | 3.7% | 32 | 0 | 0 | 0 | 0 | compared | 263 | 0.88% |
| City of Lakewood Ballot Question 2J | single county | Jefferson | Yes/For | 10,987 | 1.7% | 32 | 0 | 0 | 0 | 0 | compared | 263 | 11.0% |
| City of Louisville Ballot Issue 2B | single county | Boulder | No/Against | 837 | 0.2% | 3 | 0 | 0 | 0 | 0 | compared | 96 | 89.7% |
| City of Louisville Ballot Question 2C | single county | Boulder | No/Against | 1,479 | 0.4% | 3 | 0 | 0 | 0 | 0 | compared | 96 | 82.4% |
| City of Louisville Ballot Question 2D | single county | Boulder | Yes/For | 5,261 | 1.5% | 3 | 0 | 0 | 0 | 0 | compared | 96 | 50.2% |
| City of Louisville Ballot Question 2E | single county | Boulder | No/Against | 3,074 | 0.9% | 3 | 0 | 0 | 0 | 0 | compared | 96 | 66.9% |
| City of Louisville Ballot Question 2F | single county | Boulder | Yes/For | 1,252 | 0.4% | 3 | 0 | 0 | 0 | 0 | compared | 96 | 84.9% |
| City of Louisville Ballot Question 2G | single county | Boulder | Yes/For | 900 | 0.2% | 3 | 0 | 0 | 0 | 0 | compared | 96 | 88.9% |
| City of Louisville Ballot Question 2H | single county | Boulder | Yes/For | 2,875 | 0.8% | 3 | 0 | 0 | 0 | 0 | compared | 96 | 68.7% |
| City of Manitou Springs Ballot Issue 2A | single county | ElPaso | Yes/For | 522 | 0.2% | 1 | 0 | 0 | 0 | 0 | compared | 155 | 88.6% |
| City of Montrose City Clerk Ballot Question 2D | single county | Montrose | No/Against | 359 | 1.7% | 25 | 0 | 0 | 0 | 0 | compared | 62 | 60.9% |
| City of Montrose Elections Ballot Question 2A | single county | Montrose | Yes/For | 336 | 1.6% | 25 | 0 | 0 | 0 | 0 | compared | 62 | 62.9% |
| City of Montrose Police Chief Ballot Question 2C | single county | Montrose | No/Against | 275 | 1.3% | 25 | 0 | 0 | 0 | 0 | compared | 62 | 68.4% |
| City of Rocky Ford Ballot Question 2A | single county | Otero | NO/AGAINST | 163 | 2.2% | 10 | 0 | 0 | 0 | 0 | compared | 51 | 57.4% |
| City of Sheridan Ballot Issue 2D | single county | Arapahoe | No/Against | 558 | 0.1% | 2 | 0 | 0 | 0 | 0 | compared | 281 | 86.9% |
| City of Thornton Ballot Question No. 2A | single county | Adams | Yes/For | 16,184 | 3.9% | 32 | 0 | 0 | 0 | 0 | compared | 201 | 2.3% |
| City of Walsenburg Ballot Issue 300 | single county | Huerfano | No/Against | 714 | 18.6% | 19 | 0 | 0 | 0 | 0 | compared | 52 | 0.77% |
| City of Walsenburg Ballot Question 2A | single county | Huerfano | No/Against | 100 | 2.6% | 19 | 0 | 0 | 0 | 0 | compared | 52 | 51.9% |
| City of Wheat Ridge Ballot Issue 2A | single county | Jefferson | Yes/For | 354 | 0.1% | 2 | 0 | 0 | 0 | 0 | compared | 263 | 93.2% |
| City of Wray Ballot Question 2A | single county | Yuma | No/Against | 99 | 2.6% | 13 | 0 | 0 | 0 | 0 | compared | 58 | 48.3% |
| Clear Creek County Assessor | single county | ClearCreek | Donna Gee | 0 |  | 145 | 0 | 0 | 0 | 0 | compared |  |  |
| Clear Creek County Clerk and Recorder | single county | ClearCreek | Ursula Uchi" Cruzalegui" | 16 | 0.3% | 145 | 0 | 0 | 0 | 0 | compared | 150 | 80.3% |
| Clear Creek County Commissioner - District 1 | single county | ClearCreek | Chris Gould | 1,769 | 33.5% | 145 | 0 | 0 | 0 | 0 | compared | 150 | <0.01% |
| Clear Creek County Coroner | single county | ClearCreek | Chris Hegmann | 0 |  | 145 | 0 | 0 | 0 | 0 | compared |  |  |
| Clear Creek County Sheriff | single county | ClearCreek | Ron Thornton | 0 |  | 145 | 0 | 0 | 0 | 0 | compared |  |  |
| Clear Creek County Treasurer | single county | ClearCreek | Keith Vieweg Jr | 0 |  | 145 | 0 | 0 | 0 | 0 | compared |  |  |
| Colorado Springs School District 11 Ballot Issue 4A | single county | ElPaso | Yes/For | 3,368 | 1.1% | 43 | 0 | 0 | 0 | 0 | compared | 155 | 45.7% |
| Columbine Knolls Grove Metropolitan Recreation District B…<sup><a href="#opp-41">41</a></sup> | single county | Jefferson | No/Against | 249 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 95.1%<sup><a href="#opp-29">29</a></sup> |
| Columbine Knolls Grove Metropolitan Recreation District B…<sup><a href="#opp-42">42</a></sup> | single county | Jefferson | No/Against | 321 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 93.8%<sup><a href="#opp-29">29</a></sup> |
| Conejos County Assessor | single county | Conejos | Naomi Martinez-Keys  | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Conejos County Clerk and Recorder | single county | Conejos | Nathan Ruybal  | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Conejos County Commissioner District 2 | single county | Conejos | Randy Perea | 310 | 8.7% | 33 | 0 | 0 | 0 | 0 | compared | 33 | 24.4% |
| Conejos County Coroner | single county | Conejos | Ashley Crowther  | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Conejos County Surveyor | single county | Conejos | Toby Crowther  | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Conejos County Treasurer | single county | Conejos | Donald E. Valdez | 280 | 7.9% | 33 | 0 | 0 | 0 | 0 | compared | 33 | 28.0% |
| Costilla County Assessor | single county | Costilla | Pamela Vigil | 678 | 26.2% | 42 | 0 | 0 | 0 | 0 | compared | 51 | 0.10% |
| Costilla County Clerk and Recorder | single county | Costilla | Adelia Romero | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Costilla County Commissioner District 2 | single county | Costilla | Patrick Roybal | 1,013 | 39.1% | 42 | 0 | 0 | 0 | 0 | compared | 51 | <0.01% |
| Costilla County Coroner | single county | Costilla | Sherri Vigil | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Costilla County Treasurer | single county | Costilla | Michael Ray Vigil | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| County Court Judge - Costilla | single county | Costilla | Yes | 466 | 18.0% | 42 | 0 | 0 | 0 | 0 | compared | 51 | 0.98% |
| County Court Judge - Denver Eddy | single county | Denver | YES | 126,472 | 20.2% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| County Court Judge - Denver Fay | single county | Denver | YES | 125,752 | 20.1% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| County Court Judge - Denver Lombardi | single county | Denver | YES | 122,801 | 19.6% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| County Court Judge - Denver Malone | single county | Denver | YES | 125,340 | 20.0% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| County Court Judge - Denver Martinez-Thomas | single county | Denver | YES | 128,267 | 20.5% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| County Court Judge - Denver Shamsid-Deen | single county | Denver | YES | 112,583 | 18.0% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| County Court Judge - Denver Smith | single county | Denver | YES | 122,606 | 19.6% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| Crowley County Assessor | single county | Crowley | Douglas K England | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Crowley County Clerk and Recorder | single county | Crowley | Melinda Mindy" Carter" | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Crowley County Commissioner - District 1 | single county | Crowley | Roy Elliott | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Crowley County Coroner | single county | Crowley | Kelli Jo Brubaker | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Crowley County Sheriff | single county | Crowley | Jonathan Mazzella | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Crowley County Treasurer | single county | Crowley | Holly McCuistion | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Custer County Assessor | single county | Custer | J.D. Henrich | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Custer County Board of County Commissioners - District 1 | single county | Custer | Taylor LoPresti | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Custer County Clerk and Recorder | single county | Custer | Kelley S. Camper | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Custer County Coroner | single county | Custer | Bradford L. Baltzly | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Custer County Court Judge - Halpin | single county | Custer | Yes | 933 | 27.6% | 67 | 0 | 0 | 0 | 0 | compared | 67 | <0.01% |
| Custer County Sheriff | single county | Custer | Lloyd Rich Smith | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Custer County Treasurer | single county | Custer | Virginia Trujillo | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| DEER MOUNTAIN FIRE PROTECTION DISTRICT ISSUE 6A: TAX INCR…<sup><a href="#opp-43">43</a></sup> | single county | Fremont | No/Against | 12 | 0.1% | 8 | 0 | 0 | 0 | 0 | compared | 106 | 97.1% |
| Delta County Assessor | single county | Delta | Jolene George | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Delta County Clerk and Recorder | single county | Delta | Rene D. Warner | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Delta County Commissioner - District 1 | single county | Delta | Matt Soper | 4,859 | 21.7% | 50 | 0 | 0 | 0 | 0 | compared | 62 | 0.11% |
| Delta County Coroner | single county | Delta | Lance B. Boren | 5,310 | 23.8% | 50 | 0 | 0 | 0 | 0 | compared | 62 | 0.05% |
| Delta County Sheriff | single county | Delta | Quinn Archibeque | 5,216 | 23.3% | 50 | 0 | 0 | 0 | 0 | compared | 62 | 0.06% |
| Delta County Treasurer | single county | Delta | Brittany Kuhn | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Denver Public Schools Ballot Issue 4A | single county | Denver | YES/FOR | 112,398 | 17.9% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 10th Judicial District - Alexander | single county | Pueblo | No | 10,407 | 7.5% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 0.18% |
| District Court Judge - 10th Judicial District - Chostner | single county | Pueblo | Yes | 11,560 | 8.3% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 0.09% |
| District Court Judge - 10th Judicial District - Ernst | single county | Pueblo | Yes | 5,552 | 4.0% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 3.5% |
| District Court Judge - 10th Judicial District - Thomas | single county | Pueblo | Yes | 4,007 | 2.9% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 9.0% |
| District Court Judge - 18th Judicial District - Amico | single county | Arapahoe | Yes | 94,537 | 17.5% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 18th Judicial District - Baker-McKay | single county | Arapahoe | Yes | 88,261 | 16.4% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 18th Judicial District - Edson | single county | Arapahoe | Yes | 84,239 | 15.6% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 18th Judicial District - Henderson | single county | Arapahoe | Yes | 85,400 | 15.8% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 18th Judicial District - Jones | single county | Arapahoe | Yes | 89,390 | 16.6% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 18th Judicial District - Karpel | single county | Arapahoe | Yes | 84,626 | 15.7% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 18th Judicial District - Stricklin | single county | Arapahoe | Yes | 90,448 | 16.8% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 18th Judicial District - Vahle | single county | Arapahoe | Yes | 76,180 | 14.1% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 18th Judicial District - Washburn | single county | Arapahoe | Yes | 81,133 | 15.0% | 152 | 0 | 0 | 0 | 0 | compared | 281 | <0.01% |
| District Court Judge - 19th Judicial District - Galloway | single county | Weld | Yes | 25,225 | 16.5% | 148 | 0 | 0 | 0 | 0 | compared | 149 | <0.01% |
| District Court Judge - 19th Judicial District - Kerns | single county | Weld | Yes | 27,703 | 18.1% | 148 | 0 | 0 | 0 | 0 | compared | 149 | <0.01% |
| District Court Judge - 20th Judicial District - Kotlarczyk | single county | Boulder | Yes | 72,462 | 20.4% | 43 | 0 | 0 | 0 | 0 | compared | 96 | <0.01% |
| District Court Judge - 20th Judicial District - Larson | single county | Boulder | Yes | 69,486 | 19.6% | 43 | 0 | 0 | 0 | 0 | compared | 96 | <0.01% |
| District Court Judge - 20th Judicial District - Salomone | single county | Boulder | Yes | 69,687 | 19.7% | 43 | 0 | 0 | 0 | 0 | compared | 96 | <0.01% |
| District Court Judge - 21st Judicial District - Chaffin | single county | Mesa | Yes | 16,145 | 20.8% | 156 | 0 | 0 | 0 | 0 | compared | 158 | <0.01% |
| District Court Judge - 21st Judicial District - Henderson | single county | Mesa | Yes | 18,135 | 23.4% | 156 | 0 | 1 | 0 | 0 | compared | 158 | <0.01% |
| District Court Judge - 21st Judicial District - Larson | single county | Mesa | Yes | 18,836 | 24.3% | 156 | 0 | 0 | 0 | 0 | compared | 158 | <0.01% |
| District Court Judge - 21st Judicial District - Lawrence | single county | Mesa | No | 1,732 | 2.2% | 156 | 0 | 0 | 0 | 0 | compared | 158 | 18.2% |
| District Court Judge - 2nd Judicial District (Juvenile) G…<sup><a href="#opp-44">44</a></sup> | single county | Denver | YES | 128,261 | 20.5% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 2nd Judicial District (Juvenile) M…<sup><a href="#opp-45">45</a></sup> | single county | Denver | YES | 121,695 | 19.4% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 2nd Judicial District (Probate) Leith | single county | Denver | YES | 115,412 | 18.4% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 2nd Judicial District Angel | single county | Denver | YES | 113,040 | 18.0% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 2nd Judicial District Baumann | single county | Denver | YES | 115,912 | 18.5% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 2nd Judicial District Elliff | single county | Denver | YES | 113,895 | 18.2% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 2nd Judicial District Luxen | single county | Denver | YES | 114,758 | 18.3% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 2nd Judicial District Olafson | single county | Denver | YES | 114,890 | 18.3% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| District Court Judge - 2nd Judicial District Wallace | single county | Denver | YES | 107,327 | 17.1% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| Dolores County Assessor | single county | Dolores | Amber Blackmore | 0 |  | 40 | 0 | 0 | 0 | 0 | compared |  |  |
| Dolores County Clerk and Recorder | single county | Dolores | Shilo Schultz | 0 |  | 40 | 0 | 0 | 0 | 0 | compared |  |  |
| Dolores County Commissioner District 1 | single county | Dolores | Jerry Baxter | 310 | 24.5% | 40 | 0 | 0 | 0 | 0 | compared | 40 | 0.67% |
| Dolores County Coroner | single county | Dolores | Aaron Hankins | 0 |  | 40 | 0 | 0 | 0 | 0 | compared |  |  |
| Dolores County Treasurer | single county | Dolores | Taylor L Funk | 0 |  | 40 | 0 | 0 | 0 | 0 | compared |  |  |
| Douglas County Assessor | single county | Douglas | Toby Damisch | 13,616 | 6.2% | 199 | 0 | 0 | 0 | 0 | compared | 207 | 0.18% |
| Douglas County Ballot Question 1A | single county | Douglas | YES | 90,131 | 41.2% | 199 | 0 | 0 | 0 | 1 | compared | 207 | <0.01% |
| Douglas County Ballot Question 201 | single county | Douglas | Five | 30,497 | 14.0% | 199 | 0 | 0 | 0 | 0 | compared | 207 | <0.01% |
| Douglas County Clerk and Recorder | single county | Douglas | Sheri Davis | 22,857 | 10.5% | 199 | 0 | 0 | 0 | 0 | compared | 207 | <0.01% |
| Douglas County Commissioner - District 1 | single county | Douglas | Jake Bockenfeld | 4,102 | 1.9% | 199 | 0 | 0 | 0 | 0 | compared | 207 | 15.3% |
| Douglas County Coroner | single county | Douglas | Raeann Brown | 0 |  | 199 | 0 | 0 | 0 | 0 | compared |  |  |
| Douglas County Court Judge - Bowling | single county | Douglas | YES | 82,068 | 37.6% | 199 | 0 | 0 | 0 | 0 | compared | 207 | <0.01% |
| Douglas County Court Judge - Fields | single county | Douglas | YES | 76,240 | 34.9% | 199 | 0 | 0 | 1 | 0 | compared | 207 | <0.01% |
| Douglas County Sheriff | single county | Douglas | Darren M. Weekly | 0 |  | 199 | 0 | 0 | 0 | 0 | compared |  |  |
| Douglas County Surveyor | single county | Douglas | Darrell E. Roberts | 0 |  | 199 | 0 | 0 | 0 | 0 | compared |  |  |
| Douglas County Treasurer | single county | Douglas | Tim Dietz | 10,527 | 4.8% | 199 | 0 | 0 | 0 | 0 | compared | 207 | 0.78% |
| Durango West Metropolitan District No. 1 Ballot Issue No. 6A | single county | LaPlata | No/Against | 60 | 0.2% | 1 | 0 | 0 | 0 | 0 | compared | 71 | 93.5% |
| Eagle County Assessor | single county | Eagle | Andie Noakes | 6,459 | 13.5% | 51 | 0 | 0 | 0 | 0 | compared | 86 | 0.32% |
| Eagle County Clerk and Recorder | single county | Eagle | Becky Close | 0 |  | 51 | 0 | 0 | 0 | 0 | compared |  |  |
| Eagle County Commissioner - District 3 | single county | Eagle | Kathleen Brendza | 6,108 | 12.7% | 51 | 0 | 0 | 0 | 0 | compared | 86 | 0.44% |
| Eagle County Coroner | single county | Eagle | Claire Noble | 6,354 | 13.2% | 51 | 0 | 0 | 0 | 0 | compared | 86 | 0.35% |
| Eagle County Court Judge - Causey | single county | Eagle | Yes | 9,965 | 20.8% | 51 | 0 | 0 | 0 | 0 | compared | 86 | 0.01% |
| Eagle County Treasurer | single county | Eagle | Teak Simonton | 0 |  | 51 | 0 | 0 | 0 | 0 | compared |  |  |
| East Grand Fire Protection District No. 4 Ballot Issue 6D | single county | Grand | YES/FOR | 1,362 | 11.9% | 59 | 0 | 0 | 0 | 0 | compared | 140 | 0.03% |
| East Grand Fire Protection District No. 4 Ballot Issue 6E | single county | Grand | NO/AGAINST | 988 | 8.7% | 59 | 0 | 0 | 0 | 0 | compared | 140 | 0.26% |
| Edison Fire Protection District Ballot Question 6D | single county | Pueblo | For Inclusion | 57 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 173 | 96.7%<sup><a href="#opp-29">29</a></sup> |
| El Paso County Assessor | single county | ElPaso | Becky Fuller | 17,933 | 5.6% | 154 | 0 | 0 | 0 | 0 | compared | 155 | 1.5% |
| El Paso County Ballot Issue 1A | single county | ElPaso | Yes/For | 148,541 | 46.2% | 154 | 0 | 0 | 0 | 0 | compared | 155 | <0.01% |
| El Paso County Clerk and Recorder | single county | ElPaso | Steve Schleiker | 36,054 | 11.2% | 154 | 0 | 0 | 0 | 0 | compared | 155 | 0.02% |
| El Paso County Commissioner - District 1 | single county | ElPaso | Ryan Graham | 14,421 | 4.5% | 35 | 0 | 0 | 0 | 0 | compared | 155 | 3.4% |
| El Paso County Commissioner - District 5 | single county | ElPaso | Yolanda L. Avila | 8,062 | 2.5% | 28 | 0 | 0 | 0 | 0 | compared | 155 | 15.3% |
| El Paso County Coroner | single county | ElPaso | Emily Russell-Kinsley | 0 |  | 154 | 0 | 0 | 0 | 0 | compared |  |  |
| El Paso County Court Judge - Burney | single county | ElPaso | Yes | 51,353 | 16.0% | 154 | 0 | 0 | 0 | 0 | compared | 155 | <0.01% |
| El Paso County Court Judge - Cord | single county | ElPaso | Yes | 79,716 | 24.8% | 154 | 0 | 0 | 0 | 0 | compared | 155 | <0.01% |
| El Paso County Court Judge - Frady | single county | ElPaso | Yes | 74,624 | 23.2% | 154 | 0 | 0 | 0 | 0 | compared | 155 | <0.01% |
| El Paso County Court Judge - Rotolo | single county | ElPaso | Yes | 71,204 | 22.1% | 154 | 0 | 0 | 0 | 0 | compared | 155 | <0.01% |
| El Paso County School District No. 12 (Cheyenne Mountain)…<sup><a href="#opp-46">46</a></sup> | single county | ElPaso | Yes/For | 2,713 | 0.8% | 7 | 0 | 0 | 0 | 0 | compared | 155 | 53.2% |
| El Paso County Sheriff | single county | ElPaso | Joe Roybal | 27,650 | 8.6% | 154 | 0 | 0 | 0 | 0 | compared | 155 | 0.14% |
| El Paso County Treasurer | single county | ElPaso | Chuck Broerman | 0 |  | 154 | 0 | 0 | 0 | 0 | compared |  |  |
| Elbert County Assessor | single county | Elbert | Susan Murphy | 0 |  | 69 | 0 | 0 | 0 | 0 | compared |  |  |
| Elbert County Clerk and Recorder | single county | Elbert | Rhonda Braun | 0 |  | 69 | 0 | 0 | 0 | 0 | compared |  |  |
| Elbert County Commissioner - District 2 | single county | Elbert | Ken Madsen | 9,621 | 54.7% | 69 | 0 | 0 | 0 | 0 | compared | 69 | <0.01% |
| Elbert County Coroner | single county | Elbert | Todd Pederson | 8,898 | 50.6% | 69 | 0 | 0 | 0 | 0 | compared | 69 | <0.01% |
| Elbert County Sheriff | single county | Elbert | Timothy D. Norton | 0 |  | 69 | 0 | 0 | 0 | 0 | compared |  |  |
| Elbert County Surveyor | single county | Elbert | Karl Szyszkoski | 0 |  | 69 | 0 | 0 | 0 | 0 | compared |  |  |
| Elbert County Treasurer | single county | Elbert | Sheryl (Sherry) Hewlett | 0 |  | 69 | 0 | 0 | 0 | 0 | compared |  |  |
| Eldorado Springs Public Improvement District of Boulder C…<sup><a href="#opp-47">47</a></sup> | single county | Boulder | Yes/For | 84 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 98.9%<sup><a href="#opp-29">29</a></sup> |
| Elizabeth Trustee | single county | Elbert | Tracy J. Hutchins; Ryan McKenna; Paul…<sup><a href="#opp-48">48</a></sup> | 4 | 0.0% | 3 | 0 | 0 | 0 | 0 | compared | 69 | 99.2% |
| Estes Valley Fire Protection District Ballot Issue 6D | single county | Larimer | Yes/For | 2,229 | 0.6% | 2 | 0 | 0 | 0 | 0 | compared | 165 | 63.9% |
| Florissant Fire Protection District Ballot Issue 6C | single county | Teller | No/Against | 214 | 1.5% | 10 | 0 | 0 | 0 | 0 | compared | 74 | 58.8% |
| Fremont County Assessor | single county | Fremont | Stacey Seifert | 0 |  | 104 | 0 | 0 | 0 | 0 | compared |  |  |
| Fremont County Board of County Commissioners - District 2 | single county | Fremont | Gregory Carlson | 14,715 | 70.1% | 104 | 0 | 0 | 0 | 0 | compared | 106 | <0.01% |
| Fremont County Clerk and Recorder | single county | Fremont | Justin D Grantham | 0 |  | 104 | 0 | 0 | 0 | 0 | compared |  |  |
| Fremont County Coroner | single county | Fremont | Randy V. Keller | 0 |  | 104 | 0 | 0 | 0 | 0 | compared |  |  |
| Fremont County Sheriff | single county | Fremont | Greg Owen | 9,790 | 46.6% | 104 | 0 | 0 | 0 | 0 | compared | 106 | <0.01% |
| Fremont County Surveyor | single county | Fremont | Miles Small | 0 |  | 104 | 0 | 0 | 0 | 0 | compared |  |  |
| Fremont County Treasurer | single county | Fremont | Kathy Elliott | 0 |  | 104 | 0 | 0 | 0 | 0 | compared |  |  |
| Garfield County Assessor | single county | Garfield | Jim Yellico | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Garfield County Clerk and Recorder | single county | Garfield | Jacklyn K. Harmon | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Garfield County Commissioner - District 1 | single county | Garfield | Jonathan Godes | 1,596 | 3.1% | 33 | 0 | 0 | 0 | 0 | compared | 69 | 35.8% |
| Garfield County Coroner | single county | Garfield | Robert Glassmire | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Garfield County Court Judge - Pototsky | single county | Garfield | YES | 10,433 | 20.1% | 33 | 0 | 0 | 0 | 0 | compared | 69 | 0.09% |
| Garfield County Public Library District Ballot Issue 6B | single county | Garfield | YES | 8,704 | 16.7% | 36 | 0 | 0 | 0 | 0 | compared | 69 | 0.30% |
| Garfield County Sheriff | single county | Garfield | Brent Baker | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Garfield County Surveyor | single county | Garfield | Jason R. Neil | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Garfield County Treasurer | single county | Garfield | Carrie Couey | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Garfield School District RE-2 4A: Mill Levy | single county | Garfield | NO | 624 | 1.2% | 12 | 0 | 0 | 0 | 0 | compared | 69 | 67.1% |
| Garfield School District RE-2 Issue 4B: Bond | single county | Garfield | YES | 911 | 1.8% | 12 | 0 | 0 | 0 | 0 | compared | 69 | 55.8% |
| Gilpin County Assessor | single county | Gilpin | April Nielsen | 762 | 19.3% | 50 | 0 | 0 | 0 | 0 | compared | 54 | 0.52% |
| Gilpin County Ballot Issue 1A | single county | Gilpin | NO/AGAINST | 983 | 24.9% | 50 | 0 | 0 | 0 | 0 | compared | 54 | 0.10% |
| Gilpin County Commissioner - District 2 | single county | Gilpin | Susan Berumen | 300 | 7.6% | 50 | 0 | 0 | 0 | 0 | compared | 54 | 13.4% |
| Gilpin County Coroner | single county | Gilpin | Zane Laubhan | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Gilpin County County Court Judge - Lane | single county | Gilpin | YES | 896 | 22.7% | 50 | 0 | 0 | 0 | 0 | compared | 54 | 0.20% |
| Gilpin County Sheriff | single county | Gilpin | Greg Demo | 429 | 10.8% | 50 | 0 | 0 | 0 | 0 | compared | 54 | 5.5% |
| Gilpin County Surveyor | single county | Gilpin | Corey Diekman | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Gilpin County Treasurer | single county | Gilpin | Mary Lorenz | 1,020 | 25.8% | 50 | 0 | 0 | 0 | 0 | compared | 54 | 0.08% |
| Glenwood Springs Ballot Issue 2B - Tax Increase | single county | Garfield | NO | 510 | 1.0% | 8 | 0 | 0 | 0 | 0 | compared | 69 | 72.2% |
| Glenwood Springs Rural Fire Protection Ballot Issue 6A | single county | Garfield | YES | 308 | 0.6% | 4 | 0 | 0 | 0 | 0 | compared | 69 | 82.1% |
| Golden Gate Fire Protection District Ballot Issue 6B | single county | Jefferson | No/Against | 7 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 99.9%<sup><a href="#opp-29">29</a></sup> |
| Granada School District RE-1 Ballot Issue 4A | single county | Prowers | Yes/For | 27 | 0.7% | 3 | 0 | 0 | 0 | 0 | compared | 83 | 76.8% |
| Grand County Assessor | single county | Grand | Christine Murphy | 0 |  | 114 | 0 | 0 | 0 | 0 | compared |  |  |
| Grand County Commissioner - District 3 | single county | Grand | Randy George | 261 | 2.3% | 114 | 0 | 0 | 0 | 0 | compared | 140 | 21.2% |
| Grand County Coroner | single county | Grand | Tawnya Bailey | 0 |  | 114 | 0 | 0 | 0 | 0 | compared |  |  |
| Grand County Court Judge - Catanzarite | single county | Grand | YES | 3,118 | 27.4% | 114 | 0 | 0 | 0 | 0 | compared | 140 | <0.01% |
| Grand County Library District Ballot Issue 6B | single county | Grand | YES/FOR | 2,561 | 22.5% | 114 | 0 | 0 | 0 | 0 | compared | 140 | <0.01% |
| Grand County Library District Ballot Issue 6C | single county | Grand | YES/FOR | 833 | 7.3% | 114 | 0 | 0 | 0 | 0 | compared | 140 | 0.66% |
| Grand County Sheriff | single county | Grand | Brett D. Schroetlin | 0 |  | 114 | 0 | 0 | 0 | 0 | compared |  |  |
| Grand County Surveyor | single county | Grand | Warren Ward | 0 |  | 114 | 0 | 0 | 0 | 0 | compared |  |  |
| Grand County Treasurer | single county | Grand | Marcy Wheatley | 0 |  | 114 | 0 | 0 | 0 | 0 | compared |  |  |
| Gunnison County Assessor | single county | Gunnison | Alexandra Cohen | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| Gunnison County Ballot Question 1A - Dedicated Road & Bri…<sup><a href="#opp-49">49</a></sup> | single county | Gunnison | Yes/For | 379 | 3.9% | 72 | 0 | 0 | 0 | 0 | compared | 72 | 25.4% |
| Gunnison County Clerk and Recorder | single county | Gunnison | Kathy Simillion | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| Gunnison County Commissioner District 3 | single county | Gunnison | Laura Puckett Daniels | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| Gunnison County Coroner | single county | Gunnison | Michael Barnes | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| Gunnison County Sheriff | single county | Gunnison | Adam Murdie | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| Gunnison County Treasurer | single county | Gunnison | Teresa Brown | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| HUGO FIRE PROTECTION DISTRICT BALLOT ISSUE 6A | single county | Lincoln | Yes/For | 93 | 4.6% | 15 | 0 | 0 | 0 | 0 | compared | 58 | 27.3% |
| Hanover School District No 28 Ballot Issue 4C | single county | ElPaso | No/Against | 294 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 155 | 93.4%<sup><a href="#opp-29">29</a></sup> |
| Hayden School District NO. RE-1 Ballot Issue 4A | single county | Routt | No/Against | 285 | 2.0% | 11 | 0 | 0 | 0 | 0 | compared | 135 | 27.5% |
| Hayden School District NO. RE-1 Ballot Issue 4B | single county | Routt | No/Against | 122 | 0.9% | 11 | 0 | 0 | 0 | 0 | compared | 135 | 57.6% |
| Hills at Cherry Creek Metropolitan District Ballot Issue 6A | single county | Arapahoe | Yes/For | 214 | 0.0% | 2 | 0 | 0 | 0 | 0 | compared | 281 | 94.8% |
| Hinsdale County Assessor | single county | Hinsdale | Allison Waddington | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Hinsdale County Clerk and Recorder | single county | Hinsdale | Joan Roberts | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Hinsdale County Commissioner District 2 | single county | Hinsdale | Kristine Borchers | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Hinsdale County Court Judge- McDonald | single county | Hinsdale | Yes | 309 | 60.2% | 42 | 0 | 0 | 0 | 0 | compared | 45 | <0.01% |
| Hinsdale County Sheriff | single county | Hinsdale | Jordan Kaminski | 200 | 39.0% | 42 | 0 | 0 | 7 | 0 | compared | 45 | <0.01% |
| Hinsdale County Treasurer | single county | Hinsdale | Lori Hanko | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Home Rule Charter Commission | single county | Boulder | Carrie Wise; Kathy M. Koehler; Ari Ad…<sup><a href="#opp-50">50</a></sup> | 39 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 99.5%<sup><a href="#opp-29">29</a></sup> |
| Hot Sulphur Springs-Parshall Fire Protection 6A | single county | Grand | NO/AGAINST | 156 | 1.4% | 5 | 0 | 0 | 0 | 0 | compared | 140 | 39.6% |
| Hotchkiss Fire District Ballot Issue 6A | single county | Delta | Yes/For | 425 | 1.9% | 4 | 0 | 0 | 0 | 0 | compared | 62 | 56.6% |
| Huerfano County Assessor | single county | Huerfano | Elisha Meadows | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Huerfano County Ballot Issue 1A | single county | Huerfano | No/Against | 1,327 | 34.5% | 50 | 0 | 0 | 0 | 0 | compared | 52 | <0.01% |
| Huerfano County Clerk and Recorder | single county | Huerfano | Erica Vigil | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Huerfano County Commissioner - District 3 | single county | Huerfano | Karl Sporleder | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Huerfano County Coroner | single county | Huerfano | Vonnie Valdez | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Huerfano County Court Judge - Mann | single county | Huerfano | Yes | 1,225 | 31.9% | 50 | 0 | 0 | 0 | 0 | compared | 52 | 0.02% |
| Huerfano County Sheriff | single county | Huerfano | Bruce Newman | 200 | 5.2% | 50 | 0 | 0 | 0 | 0 | compared | 52 | 26.8% |
| Huerfano County Treasurer | single county | Huerfano | Debra J Debbie" Reynolds" | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Inclusion of East Custer County/Wetmore Area | single county | Custer | Against inclusion | 52 | 1.5% | 3 | 0 | 0 | 0 | 0 | compared | 67 | 60.8% |
| Initiated Ordinance 311 | single county | Denver | YES/FOR | 101,698 | 16.2% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| Jackson County Clerk and Recorder | single county | Jackson | Jo McQueary | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Jackson County Commissioner 1 | single county | Jackson | John Lathrop | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Jackson County Coroner | single county | Jackson | George E Crocket | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Jackson County Court Judge- Ryan | single county | Jackson | Yes | 314 | 46.7% | 37 | 0 | 0 | 0 | 0 | compared | 39 | <0.01% |
| Jackson County Sheriff | single county | Jackson | Andy Collins | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Jackson County Surveyor | single county | Jackson | Randall R. Miller | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Jackson County Treasurer | single county | Jackson | Ekho Wyatt | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Jefferson County Assessor | single county | Jefferson | Andy Kerr | 78,876 | 12.5% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Jefferson County Clerk and Recorder | single county | Jefferson | Nicole Hensel | 81,976 | 13.0% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Jefferson County Commissioner - District 3 | single county | Jefferson | Lisa A. Cutter | 73,945 | 11.7% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Jefferson County Coroner | single county | Jefferson | Nick Lobello | 78,823 | 12.5% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Jefferson County Court - Magid | single county | Jefferson | Yes | 84,562 | 13.4% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Jefferson County Court - Melton | single county | Jefferson | Yes | 75,848 | 12.0% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Jefferson County Court- Garrido | single county | Jefferson | Yes | 81,847 | 12.9% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Jefferson County Sheriff | single county | Jefferson | Regina Reggie" Marinelli" | 80,731 | 12.8% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Jefferson County Surveyor | single county | Jefferson | Robert Hennessy | 0 |  | 134 | 0 | 0 | 0 | 0 | compared |  |  |
| Jefferson County Treasurer | single county | Jefferson | Eric Proctor | 99,521 | 15.7% | 134 | 0 | 0 | 0 | 0 | compared | 263 | <0.01% |
| Kiowa County Assessor | single county | Kiowa | Marci Miller | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Kiowa County Ballot Issue 1A | single county | Kiowa | Yes/For | 56 | 7.7% | 33 | 0 | 0 | 0 | 0 | compared | 34 | 27.6% |
| Kiowa County Clerk and Recorder | single county | Kiowa | Adrienne Yates | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Kiowa County Commissioner - District 2 | single county | Kiowa | Howard Robertson | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Kiowa County Coroner | single county | Kiowa | Jimmy Brown | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Kiowa County School District RE-1 Issue 4A | single county | Kiowa | Yes/For | 2 | 0.3% | 26 | 0 | 0 | 0 | 0 | compared | 34 | 95.6% |
| Kiowa County Sheriff | single county | Kiowa | Bryan Williams | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Kiowa County Treasurer | single county | Kiowa | Diana Flory | 0 |  | 33 | 0 | 0 | 0 | 0 | compared |  |  |
| Kit Carson County Clerk and Recorder | single county | KitCarson | Susan Corliss | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| Kit Carson County Commissioner - District 2 | single county | KitCarson | Cory Wall | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| Kit Carson County Coroner | single county | KitCarson | Randy B. Gorton | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| Kit Carson County Sheriff | single county | KitCarson | Travis Belden | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| Kit Carson County Treasurer | single county | KitCarson | Pamela J. Mills | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| La Plata County Assessor | single county | LaPlata | Carrie Woodson | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| La Plata County Clerk and Recorder | single county | LaPlata | Tiffany Lee | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| La Plata County Commissioner District 1 | single county | LaPlata | Elizabeth Philbrick | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| La Plata County Coroner | single county | LaPlata | Trever Nyx | 5,597 | 18.3% | 70 | 0 | 0 | 0 | 0 | compared | 71 | 0.14% |
| La Plata County Sheriff | single county | LaPlata | Sean Smith | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| La Plata County Surveyor | single county | LaPlata | Daryl Z Crites | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| Lake County Assessor | single county | Lake | Peleg Mark Wadsworth | 0 |  | 46 | 0 | 0 | 0 | 0 | compared |  |  |
| Lake County Clerk and Recorder | single county | Lake | Andy Higby | 958 | 27.8% | 46 | 0 | 0 | 0 | 0 | compared | 46 | 0.14% |
| Lake County Coroner | single county | Lake | Jeffery Edmonds | 0 |  | 46 | 0 | 0 | 0 | 0 | compared |  |  |
| Lake County Sheriff | single county | Lake | Heath Speckman | 0 |  | 46 | 0 | 0 | 0 | 0 | compared |  |  |
| Lake County Treasurer | single county | Lake | Padraic D. Smith | 0 |  | 46 | 0 | 0 | 0 | 0 | compared |  |  |
| Larimer County Assessor | single county | Larimer | Bob Overbeck | 45,574 | 11.5% | 72 | 0 | 0 | 0 | 0 | compared | 165 | <0.01% |
| Larimer County Ballot Issue 1A | single county | Larimer | Yes/For | 362 | 0.1% | 91 | 0 | 0 | 0 | 0 | compared | 165 | 93.0% |
| Larimer County Clerk and Recorder | single county | Larimer | Kenneth Forsythe | 5,075 | 1.3% | 72 | 0 | 0 | 0 | 0 | compared | 165 | 36.0% |
| Larimer County Colland Center Public Improvement District…<sup><a href="#opp-51">51</a></sup> | single county | Larimer | No/Against | 25 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 165 | 99.5%<sup><a href="#opp-29">29</a></sup> |
| Larimer County Commissioner - District 1 | single county | Larimer | Shane Atkinson | 46,041 | 11.6% | 72 | 0 | 0 | 0 | 0 | compared | 165 | <0.01% |
| Larimer County Coroner | single county | Larimer | Stephen Hanks | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| Larimer County Court Judge - Ellison | single county | Larimer | Yes | 62,960 | 15.9% | 72 | 0 | 0 | 0 | 0 | compared | 165 | <0.01% |
| Larimer County Court Judge - Lynch | single county | Larimer | Yes | 55,434 | 14.0% | 72 | 0 | 0 | 0 | 0 | compared | 165 | <0.01% |
| Larimer County Court Judge - Zehe | single county | Larimer | Yes | 55,138 | 13.9% | 72 | 0 | 0 | 0 | 0 | compared | 165 | <0.01% |
| Larimer County Sheriff | single county | Larimer | John J. Feyen | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| Larimer County Stanley Heights Public Improvement Distric…<sup><a href="#opp-52">52</a></sup> | single county | Larimer | Yes/For | 13 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 165 | 99.7%<sup><a href="#opp-29">29</a></sup> |
| Larimer County Surveyor | single county | Larimer | Tom Donnelly | 0 |  | 72 | 0 | 0 | 0 | 0 | compared |  |  |
| Larimer County Terry Point Estates Public Improvement Dis…<sup><a href="#opp-53">53</a></sup> | single county | Larimer | Yes/For | 35 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 165 | 99.3%<sup><a href="#opp-29">29</a></sup> |
| Larimer County Treasurer | single county | Larimer | Joann Ginal | 41,181 | 10.4% | 72 | 0 | 0 | 0 | 0 | compared | 165 | 0.02% |
| Larkspur Fire Protection District Ballot Issue 6A | single county | Douglas | YES/FOR | 216 | 0.1% | 3 | 0 | 0 | 0 | 0 | compared | 207 | 90.6% |
| Larkspur Fire Protection District Ballot Issue 6B | single county | Douglas | YES/FOR | 93 | 0.0% | 3 | 0 | 0 | 0 | 0 | compared | 207 | 95.8% |
| Las Animas County Assessor | single county | LasAnimas | Jodi M. Amato | 0 |  | 78 | 0 | 0 | 0 | 0 | compared |  |  |
| Las Animas County Clerk and Recorder | single county | LasAnimas | Karrie L. Apple | 1,339 | 20.0% | 78 | 0 | 0 | 0 | 0 | compared | 80 | 0.03% |
| Las Animas County Commissioner District 3 | single county | LasAnimas | Brad Doherty | 325 | 4.8% | 78 | 0 | 0 | 0 | 0 | compared | 80 | 15.2% |
| Las Animas County Coroner | single county | LasAnimas | Dominic Junie" Verquer" | 479 | 7.1% | 78 | 0 | 0 | 0 | 0 | compared | 80 | 6.1% |
| Las Animas County Sheriff | single county | LasAnimas | Derek J. Navarette | 913 | 13.6% | 78 | 0 | 0 | 0 | 0 | compared | 80 | 0.45% |
| Lincoln County Assessor | single county | Lincoln | Jeremiah Higgins | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Lincoln County Clerk and Recorder | single county | Lincoln | Corinne M. Lengel | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Lincoln County Commissioner - District 1 | single county | Lincoln | Wayne E. Ewing | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Lincoln County Coroner | single county | Lincoln | Andrew S. Lorensen | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Lincoln County Sheriff | single county | Lincoln | Michael L. Yowell | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Lincoln County Treasurer | single county | Lincoln | Ashley D. Erwin | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Logan County Assessor | single county | Logan | Peggy Michaels | 0 |  | 157 | 0 | 0 | 0 | 0 | compared |  |  |
| Logan County Clerk and Recorder | single county | Logan | Pam Bacon | 0 |  | 157 | 0 | 0 | 0 | 0 | compared |  |  |
| Logan County Commissioner - District 3 | single county | Logan | Jim Santomaso | 0 |  | 157 | 0 | 0 | 0 | 0 | compared |  |  |
| Logan County Coroner | single county | Logan | Jeff Brekel | 0 |  | 157 | 0 | 0 | 0 | 0 | compared |  |  |
| Logan County Sheriff | single county | Logan | Jeremy Leisure | 0 |  | 157 | 0 | 0 | 0 | 0 | compared |  |  |
| Logan County Treasurer | single county | Logan | Patty Bartlett | 0 |  | 157 | 0 | 0 | 0 | 0 | compared |  |  |
| MOUNTAIN VIEW VILLAGES WATER AND SANITATION DISTRICT BALL…<sup><a href="#opp-54">54</a></sup> | single county | Lake | No/Against | 4 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 46 | 97.5%<sup><a href="#opp-29">29</a></sup> |
| MOUNTAIN VIEW VILLAGES WATER AND SANITATION DISTRICT BALL…<sup><a href="#opp-55">55</a></sup> | single county | Lake | No/Against | 4 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 46 | 97.5%<sup><a href="#opp-29">29</a></sup> |
| Mayor | single county | Mesa | Shanelle Hansen | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| Mesa County Assessor | single county | Mesa | Brent Goff | 0 |  | 156 | 0 | 0 | 0 | 0 | compared |  |  |
| Mesa County Clerk and Recorder | single county | Mesa | Bobbie Gross | 0 |  | 156 | 0 | 0 | 0 | 0 | compared |  |  |
| Mesa County Commissioner - District 2 | single county | Mesa | Bobbie Daniel | 0 |  | 156 | 0 | 0 | 0 | 0 | compared |  |  |
| Mesa County Coroner | single county | Mesa | Dean Havlik | 0 |  | 156 | 0 | 0 | 0 | 0 | compared |  |  |
| Mesa County Court Judge - Burrill | single county | Mesa | Yes | 12,729 | 16.4% | 156 | 0 | 0 | 0 | 0 | compared | 158 | <0.01% |
| Mesa County Court Judge - Raaum | single county | Mesa | Yes | 23,927 | 30.8% | 156 | 0 | 0 | 0 | 0 | compared | 158 | <0.01% |
| Mesa County Sheriff | single county | Mesa | Ross Young | 0 |  | 156 | 0 | 0 | 0 | 0 | compared |  |  |
| Mesa County Surveyor | single county | Mesa | Jon Kobylarz | 0 |  | 156 | 0 | 0 | 0 | 0 | compared |  |  |
| Mesa County Treasurer | single county | Mesa | Greg Haitz | 14,987 | 19.3% | 156 | 0 | 0 | 0 | 0 | compared | 158 | <0.01% |
| Mesa County Valley School District 51 Ballot Issue 4A | single county | Mesa | No/Against | 19,681 | 25.4% | 151 | 0 | 0 | 0 | 0 | compared | 158 | <0.01% |
| Mineral County Assessor | single county | Mineral | Hendrik Shullts | 0 |  | 25 | 0 | 0 | 0 | 0 | compared |  |  |
| Mineral County Clerk and Recorder | single county | Mineral | Eryn K Wintz | 0 |  | 25 | 0 | 0 | 0 | 0 | compared |  |  |
| Mineral County Commissioner - District 1 | single county | Mineral | R. Scott Lamb | 0 |  | 25 | 0 | 0 | 0 | 0 | compared |  |  |
| Mineral County Court Judge - Wheelwright | single county | Mineral | Yes | 443 | 67.6% | 25 | 0 | 0 | 0 | 0 | compared | 25 | <0.01% |
| Mineral County Sheriff | single county | Mineral | Terry Wetherill | 0 |  | 25 | 0 | 0 | 0 | 0 | compared |  |  |
| Mineral County Treasurer | single county | Mineral | Amy Wetherill | 0 |  | 25 | 0 | 0 | 0 | 0 | compared |  |  |
| Moffat County Assessor | single county | Moffat | Camie Herod | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Moffat County Ballot Question 1A | single county | Moffat | NO/AGAINST | 212 | 3.9% | 67 | 0 | 0 | 0 | 0 | compared | 68 | 27.4% |
| Moffat County Ballot Question 1B | single county | Moffat | NO/AGAINST | 441 | 8.1% | 67 | 0 | 0 | 0 | 0 | compared | 68 | 6.6% |
| Moffat County Ballot Question 1C | single county | Moffat | NO/AGAINST | 428 | 7.9% | 67 | 0 | 0 | 0 | 0 | compared | 68 | 7.2% |
| Moffat County Clerk and Recorder | single county | Moffat | Stacy Morgan | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Moffat County Commissioner District 3 | single county | Moffat | Steve Maneotis | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Moffat County Coroner | single county | Moffat | Jesse Arthurs | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Moffat County School District RE-1 Ballot Issue 4A | single county | Moffat | NO/AGAINST | 1,341 | 24.8% | 67 | 0 | 1 | 0 | 0 | compared | 68 | 0.03% |
| Moffat County Sheriff | single county | Moffat | Chip Dio McIntyre | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Moffat County Surveyor | single county | Moffat | Michael Fraher | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Moffat County Treasurer | single county | Moffat | Amy Wilson | 0 |  | 67 | 0 | 0 | 0 | 0 | compared |  |  |
| Montezuma County Assessor | single county | Montezuma | Leslie Kennedy-Bugg | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| Montezuma County Ballot Question 1A | single county | Montezuma | No/Against | 5,942 | 46.4% | 70 | 0 | 0 | 0 | 0 | compared | 70 | <0.01% |
| Montezuma County Clerk and Recorder | single county | Montezuma | Jerri Frizzell | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| Montezuma County Coroner | single county | Montezuma | George Deavers | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| Montezuma County Lodging Tax Question 1B | single county | Montezuma | No/Against | 1,713 | 13.4% | 53 | 0 | 0 | 0 | 0 | compared | 70 | 0.95% |
| Montezuma County Sheriff | single county | Montezuma | Tyson Cox | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| Montezuma County Surveyor | single county | Montezuma | Rita Caffey | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| Montezuma County Treasurer | single county | Montezuma | Ellen Black | 0 |  | 70 | 0 | 0 | 0 | 0 | compared |  |  |
| Montrose County Assessor | single county | Montrose | Brad Hughes | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Montrose County Clerk and Recorder | single county | Montrose | Tressa Guynes | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Montrose County Commissioner - District 2 | single county | Montrose | Caryn Webb Gibson | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Montrose County Commissioner - District 3 | single county | Montrose | Ed Lafferty | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Montrose County Coroner | single county | Montrose | Shaye Schottel | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Montrose County Sheriff | single county | Montrose | Gene R Lillard | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Montrose County Surveyor | single county | Montrose | James Pierce Jr. | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Montrose County Treasurer | single county | Montrose | Rosemary Murphy | 0 |  | 62 | 0 | 0 | 0 | 0 | compared |  |  |
| Morgan County Assessor | single county | Morgan | Tim Amen | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Morgan County Ballot Question 1A | single county | Morgan | No/Against | 661 | 3.2% | 61 | 0 | 0 | 0 | 0 | compared | 98 | 22.2% |
| Morgan County Clerk and Recorder | single county | Morgan | Kevin Strauch | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Morgan County Commissioner District 2 | single county | Morgan | Robert W Pennington | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Morgan County Coroner | single county | Morgan | Mike Dahl | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Morgan County Sheriff | single county | Morgan | Dave (David) D. Martin | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Morgan County Surveyor | single county | Morgan | Nicole F. Hay | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Morgan County Treasurer | single county | Morgan | Kirstin M Watson | 0 |  | 37 | 0 | 0 | 0 | 0 | compared |  |  |
| Morrison Creek Metropolitan Water & Sanitation District B…<sup><a href="#opp-56">56</a></sup> | single county | Routt | No/Against | 282 | 2.0% | 5 | 0 | 0 | 0 | 0 | compared | 135 | 27.9% |
| Mt. Crested Butte Town Council | single county | Gunnison | R. Alec Lindeman; Steve Morris; Roman…<sup><a href="#opp-57">57</a></sup> | 8 | 0.1% | 3 | 0 | 0 | 0 | 0 | compared | 72 | 97.2% |
| North Range Metropolitan District No. 3 Ballot Issue 6A | single county | Adams | Yes/For | 605 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 201 | 86.9%<sup><a href="#opp-29">29</a></sup> |
| North Range Metropolitan District No. 3 Ballot Issue 6B | single county | Adams | Yes/For | 625 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 201 | 86.5%<sup><a href="#opp-29">29</a></sup> |
| North Range Metropolitan District No. 3 Ballot Issue 6C | single county | Adams | Yes/For | 580 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 201 | 87.4%<sup><a href="#opp-29">29</a></sup> |
| North Range Metropolitan District No. 3 Ballot Issue 6D | single county | Adams | Yes/For | 612 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 201 | 86.8%<sup><a href="#opp-29">29</a></sup> |
| Nunn Fire Protection District Ballot Issue 6A | single county | Weld | Yes/For | 26 | 0.0% | 1 | 0 | 0 | 0 | 0 | compared | 149 | 98.8% |
| Ordinance Publication Referendum 2A | single county | Mineral | No/Against | 105 | 16.0% | 7 | 0 | 0 | 0 | 0 | compared | 25 | 13.4% |
| Otero County Assessor | single county | Otero | Ken R Hood | 0 |  | 51 | 0 | 0 | 0 | 0 | compared |  |  |
| Otero County Clerk & Recorder | single county | Otero | Lynda Lyn" Scott" | 0 |  | 51 | 0 | 0 | 0 | 0 | compared |  |  |
| Otero County Commissioner District 2 | single county | Otero | Timothy Knabenshue | 0 |  | 51 | 0 | 0 | 0 | 0 | compared |  |  |
| Otero County Coroner | single county | Otero | Robert M Fowler | 0 |  | 51 | 0 | 0 | 0 | 0 | compared |  |  |
| Otero County Court Judge - Culver | single county | Otero | YES | 2,996 | 41.3% | 51 | 0 | 0 | 0 | 0 | compared | 51 | <0.01% |
| Otero County Treasurer | single county | Otero | Shawna Frankmore | 0 |  | 51 | 0 | 0 | 0 | 0 | compared |  |  |
| Ouray County Assessor | single county | Ouray | Susie Mayfield | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Ouray County Clerk and Recorder | single county | Ouray | Damon Todd | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Ouray County Commissioner - District 2 | single county | Ouray | Michelle Nauer | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Ouray County Coroner | single county | Ouray | R. Glenn Boyd | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Ouray County Sheriff | single county | Ouray | Justin Perry | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Ouray County Surveyor | single county | Ouray | Tim Pasek | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Ouray County Treasurer | single county | Ouray | Trisha Oakland | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| PUEBLO CITY-COUNTY LIBRARY DISTRICT BALLOT ISSUE 6A | single county | Pueblo | Yes/For | 12,519 | 9.0% | 82 | 0 | 0 | 0 | 0 | compared | 173 | 0.05% |
| PUEBLO WEST METROPOLITAN BALLOT ISSUE  6B | single county | Pueblo | No/Against | 3,639 | 2.6% | 18 | 0 | 0 | 0 | 0 | compared | 173 | 11.2% |
| PUEBLO WEST METROPOLITAN BALLOT ISSUE  6C | single county | Pueblo | No/Against | 4,732 | 3.4% | 18 | 0 | 0 | 0 | 0 | compared | 173 | 5.8% |
| Palisade Rural Fire Protection District Ballot Issue 6A | single county | Mesa | No/Against | 132 | 0.2% | 0 | 0 | 0 | 0 | 0 | no card examined | 158 | 87.9%<sup><a href="#opp-29">29</a></sup> |
| Park County Assessor | single county | Park | Monica Jones | 1,981 | 20.0% | 60 | 0 | 0 | 0 | 1 | compared | 61 | 0.11% |
| Park County Clerk and Recorder | single county | Park | Milena Mel" Kassel" | 2,162 | 21.8% | 60 | 0 | 0 | 0 | 1 | compared | 61 | 0.06% |
| Park County Coroner | single county | Park | David E. Kintz JR | 2,396 | 24.1% | 60 | 0 | 0 | 0 | 1 | compared | 61 | 0.03% |
| Park County Court Judge - Green | single county | Park | Yes | 2,891 | 29.1% | 60 | 0 | 0 | 0 | 0 | compared | 61 | 0.01% |
| Park County Sheriff | single county | Park | Steve Spodyak | 2,027 | 20.4% | 60 | 0 | 0 | 0 | 1 | compared | 61 | 0.09% |
| Park County Surveyor | single county | Park | Jack Kirby | 0 |  | 60 | 0 | 0 | 0 | 0 | compared |  |  |
| Park County Treasurer | single county | Park | Amy Flint | 1,833 | 18.5% | 60 | 0 | 0 | 0 | 1 | compared | 61 | 0.18% |
| Peyton Fire Protection District Ballot Issue 6A | single county | ElPaso | Yes/For | 21 | 0.0% | 3 | 0 | 0 | 0 | 0 | compared | 155 | 99.5% |
| Phillips County Assessor | single county | Phillips | Douglas D Kamery | 0 |  | 32 | 0 | 0 | 0 | 0 | compared |  |  |
| Phillips County Clerk and Recorder | single county | Phillips | Madene Beth" Zilla" | 0 |  | 32 | 0 | 0 | 0 | 0 | compared |  |  |
| Phillips County Commissioner - District 1 | single county | Phillips | Terry L. Hofmeister | 904 | 45.8% | 32 | 0 | 0 | 0 | 0 | compared | 32 | 0.03% |
| Phillips County Coroner | single county | Phillips | Dennis James Jelden | 0 |  | 32 | 0 | 0 | 0 | 0 | compared |  |  |
| Phillips County Sheriff | single county | Phillips | David Romero Jr. | 0 |  | 32 | 0 | 0 | 0 | 0 | compared |  |  |
| Phillips County Treasurer | single county | Phillips | Steve D. Young | 0 |  | 32 | 0 | 0 | 0 | 0 | compared |  |  |
| Pitkin County Assessor | single county | Pitkin | Deborah J Bamesberger | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Pitkin County Ballot Issue 1A: Healthy Community Fund Mil…<sup><a href="#opp-58">58</a></sup> | single county | Pitkin | Yes/For | 2,406 | 12.8% | 48 | 0 | 0 | 0 | 0 | compared | 90 | 0.33% |
| Pitkin County Clerk and Recorder | single county | Pitkin | Ingrid K Grueter | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Pitkin County Commissioner - District 2 | single county | Pitkin | Ted Mahon | 2,327 | 12.4% | 42 | 0 | 0 | 0 | 0 | compared | 90 | 0.40% |
| Pitkin County Sheriff | single county | Pitkin | Michael Buglione | 0 |  | 42 | 0 | 0 | 0 | 0 | compared |  |  |
| Prairie School District RE-11J Ballot Issue 5B | single county | Weld | Yes/For | 41 | 0.0% | 1 | 0 | 0 | 0 | 0 | compared | 149 | 98.1% |
| Pritchett School District RE-3 Ballot Issue 4A | single county | Baca | Yes/For | 18 | 1.1% | 7 | 0 | 0 | 0 | 0 | compared | 83 | 64.0% |
| Proposed Charter Amendment No. 1C (4 year term of office…<sup><a href="#opp-59">59</a></sup> | single county | Broomfield | Yes/For | 61 | 0.1% | 91 | 0 | 0 | 0 | 0 | compared | 92 | 93.6% |
| Proposed Municipality of Niwot Ballot Issue 302 | single county | Boulder | No/Against | 1,302 | 0.4% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 84.4%<sup><a href="#opp-29">29</a></sup> |
| Proposed Municipality of Niwot Ballot Issue 303 | single county | Boulder | No/Against | 1,365 | 0.4% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 83.7%<sup><a href="#opp-29">29</a></sup> |
| Proposed Municipality of Niwot Ballot Issue 304 | single county | Boulder | No/Against | 714 | 0.2% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 91.1%<sup><a href="#opp-29">29</a></sup> |
| Proposed Municipality of Niwot Ballot Issue 305 | single county | Boulder | No/Against | 950 | 0.3% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 88.3%<sup><a href="#opp-29">29</a></sup> |
| Proposed Municipality of Niwot Ballot Issue 306 | single county | Boulder | No/Against | 1,153 | 0.3% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 86.0%<sup><a href="#opp-29">29</a></sup> |
| Proposed Municipality of Niwot Ballot Question 300 | single county | Boulder | Against Incorporation | 1,383 | 0.4% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 83.5%<sup><a href="#opp-29">29</a></sup> |
| Proposed Municipality of Niwot Ballot Question 301 | single county | Boulder | No/Against | 897 | 0.2% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 89.0%<sup><a href="#opp-29">29</a></sup> |
| Prowers County Assessor | single county | Prowers | Wylee Wollert | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Prowers County Clerk and Recorder | single county | Prowers | Jana Coen | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Prowers County Commissioner - District 2 | single county | Prowers | Ron Cook | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Prowers County Coroner | single county | Prowers | Anthony Letteer | 216 | 5.3% | 83 | 0 | 0 | 0 | 0 | compared | 83 | 11.8% |
| Prowers County Court Judge - Porter | single county | Prowers | Yes | 2,014 | 49.2% | 83 | 0 | 0 | 0 | 0 | compared | 83 | <0.01% |
| Prowers County Sheriff | single county | Prowers | Samuel C. Zordel | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Prowers County Treasurer | single county | Prowers | Abbie Campbell | 0 |  | 83 | 0 | 0 | 0 | 0 | compared |  |  |
| Publication Relating to Payment Bills and Statements Refe…<sup><a href="#opp-60">60</a></sup> | single county | Mineral | No/Against | 40 | 6.1% | 7 | 0 | 0 | 0 | 0 | compared | 25 | 47.4% |
| Publishing Ordinances by Title | single county | Chaffee | NO/AGAINST | 1,415 | 10.7% | 18 | 0 | 0 | 0 | 0 | compared | 48 | 7.8% |
| Pueblo County Assessor | single county | Pueblo | Tammi Pando | 854 | 0.6% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 60.0% |
| Pueblo County Clerk and Recorder | single county | Pueblo | Candace Rivera | 12,968 | 9.3% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 0.04% |
| Pueblo County Commissioner - District 3 | single county | Pueblo | Angela Giron | 914 | 0.7% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 57.9% |
| Pueblo County Coroner | single county | Pueblo | Zolanye McCulley-Bachicha | 5,211 | 3.7% | 90 | 1 | 0 | 0 | 0 | compared | 173 | 100% |
| Pueblo County Sheriff | single county | Pueblo | Allen Medina | 345 | 0.2% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 81.4% |
| Pueblo County Surveyor | single county | Pueblo | Randy Reeves | 0 |  | 90 | 0 | 0 | 0 | 0 | compared |  |  |
| Pueblo County Treasurer | single county | Pueblo | Kim Archuletta | 9,479 | 6.8% | 90 | 0 | 0 | 0 | 0 | compared | 173 | 0.32% |
| Rainbow Valley Water District Ballot Issue 6A | single county | Teller | No/Against | 93 | 0.7% | 2 | 0 | 0 | 0 | 0 | compared | 74 | 79.4% |
| Rainbow Valley Water District Ballot Question 6B | single county | Teller | No/Against | 75 | 0.5% | 2 | 0 | 0 | 0 | 0 | compared | 74 | 83.1% |
| Referred Question 2H | single county | Denver | YES/FOR | 207,874 | 33.2% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| Referred Question 2I | single county | Denver | YES/FOR | 86,753 | 13.8% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| Referred Question 2J | single county | Denver | YES/FOR | 162,774 | 26.0% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| Referred Question 2K | single county | Denver | YES/FOR | 92,930 | 14.8% | 75 | 0 | 0 | 0 | 0 | compared | 151 | <0.01% |
| Regional Transportation District Director - District C | single county | Denver | Joe Meyer | 0 |  | 19 | 0 | 0 | 0 | 0 | compared |  |  |
| Regional Transportation District Director - District O | single county | Boulder | Jack Rosenthal | 11,102 | 3.1% | 25 | 0 | 0 | 0 | 0 | compared | 96 | 23.3% |
| Rifle 2A: Notice Election to Increase Taxes | single county | Garfield | NO | 377 | 0.7% | 6 | 0 | 0 | 0 | 0 | compared | 69 | 78.6% |
| Rio Blanco County Assessor | single county | RioBlanco | Stacey Gould | 867 | 28.7% | 50 | 0 | 0 | 0 | 0 | compared | 50 | 0.06% |
| Rio Blanco County Associate County Court - Edwards | single county | RioBlanco | Yes | 801 | 26.5% | 50 | 0 | 0 | 0 | 0 | compared | 50 | 0.11% |
| Rio Blanco County Ballot Question 1A | single county | RioBlanco | No/Against | 481 | 15.9% | 50 | 0 | 0 | 0 | 0 | compared | 50 | 1.8% |
| Rio Blanco County Ballot Question 1B | single county | RioBlanco | No/Against | 536 | 17.8% | 50 | 0 | 0 | 0 | 0 | compared | 50 | 1.1% |
| Rio Blanco County Ballot Question 1D | single county | RioBlanco | No/Against | 1,621 | 53.7% | 50 | 0 | 0 | 0 | 0 | compared | 50 | <0.01% |
| Rio Blanco County Clerk and Recorder | single county | RioBlanco | Shawn Luce | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Blanco County Commissioner District 1 | single county | RioBlanco | Travis Day | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Blanco County Coroner | single county | RioBlanco | Laura Smith | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Blanco County Court Judge - Edwards | single county | RioBlanco | Yes | 839 | 27.8% | 50 | 0 | 0 | 0 | 0 | compared | 50 | 0.08% |
| Rio Blanco County Sheriff | single county | RioBlanco | Travis Mobley | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Blanco County Surveyor | single county | RioBlanco | Jonathan Joy | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Blanco County Treasurer | single county | RioBlanco | Rebecca Balboa | 0 |  | 50 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Grande County Assessor | single county | RioGrande | J.J. Mondragon | 0 |  | 30 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Grande County Clerk and Recorder | single county | RioGrande | Cindy Hill | 0 |  | 30 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Grande County Commissioner District 2 | single county | RioGrande | Tyler Ratzlaff | 0 |  | 30 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Grande County Coroner | single county | RioGrande | Stephen Hunzeker | 0 |  | 30 | 0 | 0 | 0 | 0 | compared |  |  |
| Rio Grande County Treasurer | single county | RioGrande | Caricia Johnston | 0 |  | 30 | 0 | 0 | 0 | 0 | compared |  |  |
| Routt County Assessor | single county | Routt | Gary Peterson | 0 |  | 135 | 0 | 0 | 0 | 0 | compared |  |  |
| Routt County Clerk and Recorder | single county | Routt | Jenny Thomas | 0 |  | 135 | 0 | 0 | 0 | 0 | compared |  |  |
| Routt County Commissioner - District 3 | single county | Routt | Sonja Macys | 0 |  | 135 | 0 | 0 | 0 | 0 | compared |  |  |
| Routt County Coroner | single county | Routt | Mitch Locke | 0 |  | 135 | 0 | 0 | 0 | 0 | compared |  |  |
| Routt County Sheriff | single county | Routt | Doug Scherar | 0 |  | 135 | 0 | 0 | 0 | 0 | compared |  |  |
| Routt County Surveyor | single county | Routt | Tom Effinger | 0 |  | 135 | 0 | 0 | 0 | 0 | compared |  |  |
| Routt County Treasurer | single county | Routt | Lane Iacovetto | 0 |  | 135 | 0 | 0 | 0 | 0 | compared |  |  |
| Saguache County Assessor | single county | Saguache | Peter Peterson | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| Saguache County Clerk and Recorder | single county | Saguache | Trish Gilbert | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| Saguache County Coroner | single county | Saguache | Tania Sanchez | 161 | 5.6% | 47 | 0 | 0 | 0 | 0 | compared | 47 | 27.6% |
| Saguache County Sheriff | single county | Saguache | Dan Warwick | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| Saguache County Treasurer | single county | Saguache | Regina Swartz | 0 |  | 47 | 0 | 0 | 0 | 0 | compared |  |  |
| San Miguel County Assessor | single county | SanMiguel | Sarah Enders | 0 |  | 88 | 0 | 0 | 0 | 0 | compared |  |  |
| San Miguel County Clerk and Recorder | single county | SanMiguel | Michael Wyszynski | 0 |  | 88 | 0 | 0 | 0 | 0 | compared |  |  |
| San Miguel County Commissioner-District 2 | single county | SanMiguel | Dylan D. Brooks | 240 | 5.7% | 88 | 1 | 0 | 0 | 0 | compared | 88 | 100% |
| San Miguel County Coroner | single county | SanMiguel | Emil Sante | 0 |  | 88 | 0 | 0 | 0 | 0 | compared |  |  |
| San Miguel County Surveyor | single county | SanMiguel | J. David Foley | 0 |  | 88 | 0 | 0 | 0 | 0 | compared |  |  |
| San Miguel County Treasurer | single county | SanMiguel | Brandi R. Hatfield | 0 |  | 88 | 0 | 0 | 0 | 0 | compared |  |  |
| Sedgwick County Assessor | single county | Sedgwick | Elmer Ruder | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Sedgwick County Clerk and Recorder | single county | Sedgwick | Kurt M Dilsaver | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Sedgwick County Commissioner - District 1 | single county | Sedgwick | Ben Holt | 39 | 3.5% | 43 | 0 | 0 | 0 | 0 | compared | 43 | 48.2% |
| Sedgwick County Coroner | single county | Sedgwick | Tasha L Harris | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Sedgwick County Sheriff | single county | Sedgwick | Koby Quayle | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Sedgwick County Treasurer | single county | Sedgwick | Lori L Ehmke | 0 |  | 43 | 0 | 0 | 0 | 0 | compared |  |  |
| Snowmass Water and Sanitation District Ballot Issue 6A: Z…<sup><a href="#opp-61">61</a></sup> | single county | Pitkin | Yes/For | 691 | 3.7% | 3 | 0 | 0 | 0 | 0 | compared | 90 | 20.1% |
| Snowmass-Wildcat Fire Protection District Ballot Issue 6B | single county | Pitkin | Yes/For | 624 | 3.3% | 4 | 0 | 0 | 0 | 0 | compared | 90 | 23.5% |
| Sombrero Ranch Public Improvement District of Boulder Cou…<sup><a href="#opp-62">62</a></sup> | single county | Boulder | Yes/For | 67 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 99.1%<sup><a href="#opp-29">29</a></sup> |
| State Representative - District 10 | single county | Boulder | Junie Joseph | 0 |  | 11 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 11 | single county | Boulder | Karen McCormick | 0 |  | 8 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 12 | single county | Boulder | Kyle Brown | 30,459 | 8.6% | 15 | 0 | 0 | 0 | 0 | compared | 96 | 1.7% |
| State Representative - District 14 | single county | ElPaso | Ava Flanell | 3,403 | 1.1% | 21 | 0 | 0 | 0 | 0 | compared | 155 | 45.3% |
| State Representative - District 15 | single county | ElPaso | Jeff K. Livingston | 550 | 0.2% | 16 | 0 | 0 | 0 | 0 | compared | 155 | 88.0% |
| State Representative - District 16 | single county | ElPaso | Steph Vigil | 5,383 | 1.7% | 18 | 0 | 0 | 0 | 0 | compared | 155 | 28.6% |
| State Representative - District 17 | single county | ElPaso | Regina English | 7,013 | 2.2% | 15 | 0 | 0 | 0 | 0 | compared | 155 | 19.5% |
| State Representative - District 2 | single county | Denver | Scott Baldermann | 25,453 | 4.1% | 10 | 0 | 0 | 0 | 0 | compared | 151 | 5.1% |
| State Representative - District 20 | single county | ElPaso | Jarvis Caldwell | 0 |  | 14 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 21 | single county | ElPaso | Michelle Tweed | 536 | 0.2% | 15 | 0 | 0 | 0 | 0 | compared | 155 | 88.3% |
| State Representative - District 22 | single county | ElPaso | Ken deGraaf | 872 | 0.3% | 19 | 0 | 0 | 0 | 0 | compared | 155 | 81.7% |
| State Representative - District 23 | single county | Jefferson | Alexis Hoffkling | 18,377 | 2.9% | 12 | 0 | 0 | 0 | 0 | compared | 263 | 2.5% |
| State Representative - District 25 | single county | Jefferson | Tammy Story | 7,221 | 1.1% | 32 | 0 | 0 | 0 | 0 | compared | 263 | 23.5% |
| State Representative - District 27 | single county | Jefferson | Danielle Varda | 13,032 | 2.1% | 15 | 0 | 0 | 0 | 0 | compared | 263 | 7.3% |
| State Representative - District 28 | single county | Jefferson | David Rein | 0 |  | 17 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 30 | single county | Jefferson | Rebekah Stewart | 14,974 | 2.4% | 18 | 0 | 0 | 0 | 0 | compared | 263 | 4.9% |
| State Representative - District 31 | single county | Adams | Gabriel Cervantes | 9,652 | 2.3% | 13 | 0 | 0 | 0 | 0 | compared | 201 | 10.5% |
| State Representative - District 32 | single county | Adams | Chris VanDijk | 10,132 | 2.4% | 12 | 0 | 0 | 0 | 0 | compared | 201 | 9.4% |
| State Representative - District 34 | single county | Adams | Jenny Willford | 8,608 | 2.1% | 21 | 0 | 0 | 0 | 0 | compared | 201 | 13.4% |
| State Representative - District 37 | single county | Arapahoe | Chad Clifford | 9,507 | 1.8% | 21 | 0 | 0 | 0 | 0 | compared | 281 | 9.1% |
| State Representative - District 39 | single county | Douglas | Brandi Bradley | 4,284 | 2.0% | 44 | 0 | 0 | 0 | 0 | compared | 207 | 14.1% |
| State Representative - District 4 | single county | Denver | Cecelia Espenoza | 25,977 | 4.2% | 11 | 0 | 0 | 0 | 0 | compared | 151 | 4.8% |
| State Representative - District 40 | single county | Arapahoe | Naquetta Ricks | 12,238 | 2.3% | 24 | 0 | 0 | 0 | 0 | compared | 281 | 4.6% |
| State Representative - District 41 | single county | Arapahoe | Jamie Jackson | 0 |  | 18 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 42 | single county | Arapahoe | Sarah Amelia Woodson | 0 |  | 14 | 0 | 0 | 0 | 0 | compared |  |  |
| State Representative - District 43 | single county | Douglas | Robert Bob" Marshall" | 6,430 | 2.9% | 46 | 0 | 0 | 0 | 0 | compared | 207 | 5.2% |
| State Representative - District 44 | single county | Douglas | Anthony Hartsook | 2,328 | 1.1% | 46 | 0 | 0 | 0 | 0 | compared | 207 | 34.5% |
| State Representative - District 45 | single county | Douglas | Max Brooks | 6,520 | 3.0% | 57 | 0 | 0 | 0 | 0 | compared | 207 | 5.0% |
| State Representative - District 46 | single county | Pueblo | Tisha Mauro | 5,038 | 3.6% | 47 | 0 | 0 | 0 | 0 | compared | 173 | 4.8% |
| State Representative - District 5 | single county | Denver | Justine Sandoval | 27,778 | 4.4% | 9 | 0 | 0 | 0 | 0 | compared | 151 | 3.9% |
| State Representative - District 50 | single county | Weld | Tommy Butler | 4,439 | 2.9% | 26 | 0 | 0 | 0 | 0 | compared | 149 | 12.3% |
| State Representative - District 51 | single county | Larimer | Jacki Marsh | 1,344 | 0.3% | 15 | 0 | 0 | 0 | 0 | compared | 165 | 76.4% |
| State Representative - District 53 | single county | Larimer | Andy Boesenecker | 24,180 | 6.1% | 19 | 0 | 0 | 0 | 0 | compared | 165 | 0.73% |
| State Representative - District 55 | single county | Mesa | Rick Taggart | 7,424 | 9.6% | 102 | 0 | 0 | 0 | 0 | compared | 158 | 0.06% |
| State Representative - District 6 | single county | Denver | Iris Halpern | 30,746 | 4.9% | 10 | 0 | 0 | 0 | 0 | compared | 151 | 2.7% |
| State Representative - District 7 | single county | Denver | Jennifer Bacon | 19,368 | 3.1% | 9 | 0 | 0 | 0 | 0 | compared | 151 | 10.4% |
| State Representative - District 8 | single county | Denver | Lindsay Gilchrist | 34,967 | 5.6% | 11 | 0 | 0 | 0 | 0 | compared | 151 | 1.6% |
| State Senator - District 11 | single county | ElPaso | Tony Exum Sr | 11,956 | 3.7% | 35 | 0 | 0 | 0 | 0 | compared | 155 | 6.1% |
| State Senator - District 22 | single county | Jefferson | Monica Irasema Duran | 32,178 | 5.1% | 25 | 0 | 0 | 0 | 0 | compared | 263 | 0.15% |
| State Senator - District 29 | single county | Arapahoe | Iman M. Jodeh | 22,624 | 4.2% | 33 | 0 | 0 | 0 | 0 | compared | 281 | 0.33% |
| State Senator - District 30 | single county | Douglas | Kevin Leung | 4,705 | 2.1% | 90 | 0 | 0 | 0 | 0 | compared | 207 | 11.6% |
| State Senator - District 31 | single county | Denver | Matt Ball | 0 |  | 16 | 0 | 0 | 0 | 0 | compared |  |  |
| State Senator - District 34 | single county | Denver | Chela Garcia Irlando | 49,018 | 7.8% | 17 | 0 | 0 | 0 | 0 | compared | 151 | 0.30% |
| State Senator - District 9 | single county | ElPaso | Terri Carver | 12,580 | 3.9% | 38 | 0 | 0 | 0 | 0 | compared | 155 | 5.3% |
| Stone Creek Metropolitan District Ballot Question 6C | single county | Douglas | YES | 409 | 0.2% | 1 | 0 | 0 | 0 | 0 | compared | 207 | 83.0% |
| Stone Creek Metropolitan District Ballot Question 6D | single county | Douglas | YES | 370 | 0.2% | 1 | 0 | 0 | 0 | 0 | compared | 207 | 84.5% |
| Stone Creek Metropolitan District Ballot Question 6E | single county | Douglas | YES | 373 | 0.2% | 1 | 0 | 0 | 0 | 0 | compared | 207 | 84.4% |
| Stone Creek Metropolitan District Ballot Question 6F | single county | Douglas | YES | 381 | 0.2% | 1 | 0 | 0 | 0 | 0 | compared | 207 | 84.0% |
| Stone Creek Metropolitan District Ballot Question 6G | single county | Douglas | YES | 383 | 0.2% | 1 | 0 | 0 | 0 | 0 | compared | 207 | 84.0% |
| Summerlin Public Improvement District of Boulder County B…<sup><a href="#opp-63">63</a></sup> | single county | Boulder | Yes/For | 47 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 99.4%<sup><a href="#opp-29">29</a></sup> |
| Summit County Assessor | single county | Summit | Lisa M. Eurich | 0 |  | 143 | 0 | 0 | 0 | 0 | compared |  |  |
| Summit County Clerk and Recorder | single county | Summit | Taryn Power | 0 |  | 143 | 0 | 0 | 0 | 0 | compared |  |  |
| Summit County Commissioner - District 1 | single county | Summit | Eric Mamula | 6,249 | 41.9% | 143 | 0 | 0 | 0 | 0 | compared | 144 | <0.01% |
| Summit County Coroner | single county | Summit | Amber Flenniken | 0 |  | 143 | 0 | 0 | 0 | 0 | compared |  |  |
| Summit County Referred Measure 1A | single county | Summit | Yes/For | 7,231 | 48.5% | 143 | 0 | 0 | 0 | 0 | compared | 144 | <0.01% |
| Summit County Sheriff | single county | Summit | Jaime FitzSimons | 0 |  | 143 | 0 | 0 | 0 | 0 | compared |  |  |
| Summit County Surveyor | single county | Summit | Matthew Wentz | 0 |  | 143 | 0 | 0 | 0 | 0 | compared |  |  |
| Summit County Treasurer | single county | Summit | Jacqueline Kosel | 0 |  | 143 | 0 | 0 | 0 | 0 | compared |  |  |
| Swink School District No. 33 Ballot Issue 4A | single county | Otero | YES/FOR | 139 | 1.9% | 8 | 0 | 0 | 0 | 0 | compared | 51 | 62.3% |
| Teller County Assessor | single county | Teller | Kurt Schoenberger | 0 |  | 71 | 0 | 0 | 0 | 0 | compared |  |  |
| Teller County Clerk and Recorder | single county | Teller | Stephanie Kees | 0 |  | 71 | 0 | 0 | 0 | 0 | compared |  |  |
| Teller County Commissioner District 2 | single county | Teller | Carl E Andersen | 4,219 | 29.3% | 71 | 0 | 0 | 0 | 0 | compared | 74 | <0.01% |
| Teller County Coroner | single county | Teller | Stephen Tomsky | 0 |  | 71 | 0 | 0 | 0 | 0 | compared |  |  |
| Teller County Sheriff | single county | Teller | Kevin Tedesco | 0 |  | 71 | 0 | 0 | 0 | 0 | compared |  |  |
| Teller County Treasurer | single county | Teller | Krystal Brown | 0 |  | 71 | 0 | 0 | 0 | 0 | compared |  |  |
| Thompson Crossing Metropolitan District No. 2 Ballot Issu…<sup><a href="#opp-64">64</a></sup> | single county | Larimer | Yes/For | 38 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 165 | 99.2%<sup><a href="#opp-29">29</a></sup> |
| Town Of Palisade Ballot Issue 2A | single county | Mesa | Yes/For | 40 | 0.1% | 1 | 0 | 0 | 0 | 0 | compared | 158 | 96.2% |
| Town Of Sugar City Ballot Issue 2A | single county | Crowley | Yes/For | 28 | 2.1% | 6 | 0 | 0 | 0 | 0 | compared | 64 | 52.8% |
| Town of Akron Referred Ballot Question 2B | single county | Washington | YES/FOR | 193 | 7.9% | 24 | 0 | 0 | 0 | 0 | compared | 66 | 7.7% |
| Town of Avon - Council Member | single county | Eagle | Jennie Fancher; Ruth Stanley; Rich Ca…<sup><a href="#opp-65">65</a></sup> | 24 | 0.1% | 3 | 0 | 0 | 0 | 0 | compared | 86 | 98.0% |
| Town of Branson Ballot Question 2A | single county | LasAnimas | No/Against | 0 |  | 0 | 0 | 0 | 0 | 0 | no card examined | 80 | 100%<sup><a href="#opp-29">29</a></sup> |
| Town of Buena Vista Mayor | single county | Chaffee | Carlin Walsh | 425 | 3.2% | 6 | 0 | 0 | 0 | 0 | compared | 48 | 47.2% |
| Town of Buena Vista Trustee | single county | Chaffee | Alexia McCarty; Chris Sturm; Anthony …<sup><a href="#opp-66">66</a></sup> | 145 | 1.1% | 6 | 0 | 0 | 0 | 0 | compared | 48 | 77.5% |
| Town of Castle Rock Councilmember - District 3 | single county | Douglas | Matt Smith | 178 | 0.1% | 7 | 0 | 0 | 0 | 0 | compared | 207 | 92.2% |
| Town of Castle Rock Councilmember - District 5 | single county | Douglas | Mitchell Sawin | 1,214 | 0.6% | 12 | 0 | 0 | 0 | 0 | compared | 207 | 57.5% |
| Town of Castle Rock Mayor | single county | Douglas | Laura Cavey | 7,709 | 3.5% | 47 | 0 | 0 | 0 | 0 | compared | 207 | 2.9% |
| Town of Cedaredge Ballot Issue 2C | single county | Delta | Yes/For | 76 | 0.3% | 4 | 0 | 0 | 0 | 0 | compared | 62 | 90.3% |
| Town of Crested Butte Ballot Question 2B | single county | Gunnison | No/Against | 253 | 2.6% | 6 | 0 | 0 | 0 | 0 | compared | 72 | 40.2% |
| Town of De Beque Ballot Issue 2C | single county | Mesa | No/Against | 61 | 0.1% | 1 | 0 | 0 | 0 | 0 | compared | 158 | 94.2% |
| Town of Eaton Ballot Issue 2A | single county | Weld | Yes/For | 182 | 0.1% | 2 | 0 | 0 | 0 | 0 | compared | 149 | 91.8% |
| Town of Erie - Council Member District 2 | single county | Weld | Ben Hemphill | 547 | 0.4% | 8 | 0 | 0 | 0 | 0 | compared | 149 | 77.3% |
| Town of Erie - Council Member District 3 | single county | Weld | Amy Becker | 1,055 | 0.7% | 5 | 0 | 0 | 0 | 0 | compared | 149 | 60.9% |
| Town of Erie Town Council District 1 | single county | Boulder | Bob Braudes | 831 | 0.2% | 3 | 0 | 0 | 0 | 0 | compared | 96 | 89.7% |
| Town of Erie Town Council District 2 | single county | Boulder | Ben Hemphill | 257 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 96 | 96.7%<sup><a href="#opp-29">29</a></sup> |
| Town of Firestone Mayor | single county | Weld | Scott Nahman | 727 | 0.5% | 7 | 0 | 0 | 0 | 0 | compared | 149 | 71.1% |
| Town of Firestone Trustees | single county | Weld | John Damsma; Matt Holcomb; Kevin Botk…<sup><a href="#opp-67">67</a></sup> | 221 | 0.1% | 7 | 0 | 0 | 0 | 0 | compared | 149 | 90.1% |
| Town of Fleming Mayor | single county | Logan | Stefan P. Betley | 20 | 0.2% | 5 | 0 | 0 | 0 | 0 | compared | 160 | 82.4% |
| Town of Fleming Town Council | single county | Logan | William R. Langridge; Jenae Lorenzo L…<sup><a href="#opp-68">68</a></sup> | 0 |  | 5 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Fraser Board of Trustees | single county | Grand | Katie Soles; Adam Cwiklin; Brian Roma…<sup><a href="#opp-69">69</a></sup> | 40 | 0.4% | 5 | 0 | 0 | 0 | 0 | compared | 140 | 78.9% |
| Town of Frederick Ballot Issue 2D | single county | Weld | No/Against | 1,036 | 0.7% | 6 | 0 | 0 | 0 | 0 | compared | 149 | 61.4% |
| Town of Frederick Ballot Issue 2E | single county | Weld | No/Against | 2,443 | 1.6% | 6 | 0 | 0 | 0 | 0 | compared | 149 | 31.6% |
| Town of Gilcrest Board of Trustees | single county | Weld | John Baker; Laura Meisner; Teresa Kah…<sup><a href="#opp-70">70</a></sup> | 6 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 149 | 99.7%<sup><a href="#opp-29">29</a></sup> |
| Town of Granby Board of Trustees | single county | Grand | Jimmy Strickland; Rachel Regenold; Ka…<sup><a href="#opp-71">71</a></sup> | 36 | 0.3% | 20 | 0 | 0 | 0 | 0 | compared | 140 | 80.8% |
| Town of Gypsum Ballot Issue 2A | single county | Eagle | Yes/For | 1,006 | 2.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 86 | 41.8%<sup><a href="#opp-29">29</a></sup> |
| Town of Haxtun - Board of Trustees | single county | Phillips | Lori Lundgren; David Green | 0 |  | 5 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Haxtun - Mayor | single county | Phillips | Mike Ensminger | 0 |  | 5 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Haxtun Ballot Measure 2A | single county | Phillips | Yes/For | 305 | 15.5% | 5 | 0 | 0 | 0 | 0 | compared | 32 | 8.4% |
| Town of Hayden Councilmember | single county | Routt | Trevor Gann; Glen Frentress; Dana Has…<sup><a href="#opp-72">72</a></sup> | 0 |  | 8 | 0 | 0 | 0 | 0 | compared | 135 | 100% |
| Town of Hayden Mayor | single county | Routt | Ryan Banks | 0 |  | 8 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Hot Sulphur Springs - Mayor | single county | Grand | Raymond R Tinkum | 0 |  | 4 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Hot Sulphur Springs Ballot Question 2A | single county | Grand | NO/AGAINST | 156 | 1.4% | 4 | 0 | 0 | 0 | 0 | compared | 140 | 39.6% |
| Town of Hot Sulphur Springs Board of Trustees | single county | Grand | Rosemary Opatril; James Johnson; Eric…<sup><a href="#opp-73">73</a></sup> | 11 | 0.1% | 4 | 0 | 0 | 0 | 0 | compared | 140 | 93.7% |
| Town of Hudson Councilmembers | single county | Weld | Zachary Reyes; Matthew Cole; Lisa Mar…<sup><a href="#opp-74">74</a></sup> | 63 | 0.0% | 1 | 0 | 0 | 0 | 0 | compared | 149 | 97.1% |
| Town of Hudson Mayor | single county | Weld | Joe Hammock | 60 | 0.0% | 1 | 0 | 0 | 0 | 0 | compared | 149 | 97.2% |
| Town of Keenesburg Board of Trustees | single county | Weld | Grant Walker; Christopher Carl Miller…<sup><a href="#opp-75">75</a></sup> | 10 | 0.0% | 1 | 0 | 0 | 0 | 0 | compared | 149 | 99.5% |
| Town of Keenesburg Mayor | single county | Weld | Bruce Sparrow | 47 | 0.0% | 1 | 0 | 0 | 0 | 0 | compared | 149 | 97.8% |
| Town of Kersey Ballot Issue 2B | single county | Weld | No/Against | 86 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 149 | 96.0%<sup><a href="#opp-29">29</a></sup> |
| Town of Kersey Mayor | single county | Weld | Nathan Roth | 0 |  | 0 | 0 | 0 | 0 | 0 | no card examined |  |  |
| Town of Kersey Trustee | single county | Weld | Gary Lagrimanta; Karen Dusin | 0 |  | 0 | 0 | 0 | 0 | 0 | no card examined |  |  |
| Town of LaSalle Trustee | single county | Weld | Holly Bruce; Tyler Workman; Jason Graber | 32 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 149 | 98.5%<sup><a href="#opp-29">29</a></sup> |
| Town of Lake City Ballot Question 2A- | single county | Hinsdale | Yes/For | 191 | 37.2% | 27 | 0 | 0 | 0 | 0 | compared | 45 | 0.01% |
| Town of Lake City Ballot Question 2B- | single county | Hinsdale | No/Against | 12 | 2.3% | 27 | 0 | 0 | 0 | 0 | compared | 45 | 60.1% |
| Town of Mancos Ballot Question 2B | single county | Montezuma | Yes/For | 78 | 0.6% | 3 | 0 | 0 | 0 | 0 | compared | 70 | 81.4% |
| Town of Mead Mayor | single county | Weld | Stephan K. Hucal | 1,578 | 1.0% | 4 | 0 | 0 | 0 | 0 | compared | 149 | 47.6% |
| Town of Mead Trustee | single county | Weld | Kim Heard; Ryan Hathorn; Jeff Morgan;…<sup><a href="#opp-76">76</a></sup> | 938 | 0.6% | 4 | 0 | 0 | 0 | 0 | compared | 149 | 64.3% |
| Town of Monument - Councilmember - At-Large | single county | ElPaso | Alex Valderrama; Scott Gilson | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Monument - Councilmember - Residential District 1 | single county | ElPaso | Dan DeBoo | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Monument - Councilmember - Residential District 2 | single county | ElPaso | Marco P. Fiorito | 0 |  | 0 | 0 | 0 | 0 | 0 | no card examined |  |  |
| Town of Monument - Mayor | single county | ElPaso | Kenneth Kimple | 1,360 | 0.4% | 1 | 0 | 0 | 0 | 0 | compared | 155 | 72.9% |
| Town of Monument Ballot Issue 2B | single county | ElPaso | No/Against | 709 | 0.2% | 1 | 0 | 0 | 0 | 0 | compared | 155 | 84.8% |
| Town of Morrison Ballot Issue 2D | single county | Jefferson | Yes/For | 91 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 98.2%<sup><a href="#opp-29">29</a></sup> |
| Town of Morrison Ballot Issue 2E | single county | Jefferson | Yes/For | 84 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 98.3%<sup><a href="#opp-29">29</a></sup> |
| Town of Morrison Ballot Question 2F | single county | Jefferson | Yes/For | 15 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 99.7%<sup><a href="#opp-29">29</a></sup> |
| Town of Morrison Mayor | single county | Jefferson | Katharine Gill | 152 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 97.0%<sup><a href="#opp-29">29</a></sup> |
| Town of Morrison Trustees | single county | Jefferson | Shea Thomas; Stacy Feehery; David Wirtz | 36 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 99.3%<sup><a href="#opp-29">29</a></sup> |
| Town of Mountain View Ballot Question 2B | single county | Jefferson | No/Against | 78 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 98.5%<sup><a href="#opp-29">29</a></sup> |
| Town of Mountain View Ballot Question 2C | single county | Jefferson | No/Against | 158 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 263 | 96.9%<sup><a href="#opp-29">29</a></sup> |
| Town of Mt. Crested Butte Ballot Question 2A | single county | Gunnison | Yes/For | 41 | 0.4% | 3 | 0 | 0 | 0 | 0 | compared | 72 | 86.3% |
| Town of Oak Creek Ballot Issue 2A | single county | Routt | Yes/For | 77 | 0.5% | 5 | 0 | 0 | 0 | 0 | compared | 135 | 70.6% |
| Town of Oak Creek Mayor | single county | Routt | Melissa Dobbins | 142 | 1.0% | 5 | 0 | 0 | 0 | 0 | compared | 135 | 52.6% |
| Town of Oak Creek Trustee | single county | Routt | Erika Pastor | 20 | 0.1% | 5 | 0 | 0 | 0 | 0 | compared | 135 | 91.4% |
| Town of Orchard City Ballot Issue 2B | single county | Delta | No/Against | 760 | 3.4% | 2 | 0 | 0 | 0 | 0 | compared | 62 | 36.0% |
| Town of Palmer Lake - Mayor | single county | ElPaso | Kent Hutson | 203 | 0.1% | 0 | 0 | 0 | 0 | 0 | no card examined | 155 | 95.4%<sup><a href="#opp-29">29</a></sup> |
| Town of Palmer Lake - Trustee | single county | ElPaso | Rebecca Becky" Albright"; Eric Alan B…<sup><a href="#opp-77">77</a></sup> | 33 | 0.0% | 0 | 0 | 0 | 0 | 0 | no card examined | 155 | 99.2%<sup><a href="#opp-29">29</a></sup> |
| Town of Paonia Ballot Issue 2A | single county | Delta | Yes/For | 331 | 1.5% | 2 | 0 | 0 | 0 | 0 | compared | 62 | 64.2% |
| Town of Parker Councilmember | single county | Douglas | Brandi Wilks; Anne Barrington; Erik F…<sup><a href="#opp-78">78</a></sup> | 323 | 0.1% | 24 | 0 | 0 | 0 | 0 | compared | 207 | 86.3% |
| Town of Pierce Mayor | single county | Weld | Larry R. VanWhy | 149 | 0.1% | 1 | 0 | 0 | 0 | 0 | compared | 149 | 93.2% |
| Town of Pierce Trustee | single county | Weld | Richard Wuehler; Chris VanWhy; Charle…<sup><a href="#opp-79">79</a></sup> | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Rockvale - Board of Trustees | single county | Fremont | Lane Woodrich; James L. Cox; Gary W. …<sup><a href="#opp-80">80</a></sup> | 0 |  | 0 | 0 | 0 | 0 | 0 | no card examined |  |  |
| Town of Snowmass Village - Mayor | single county | Pitkin | Alyssa Shenk | 0 |  | 4 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Snowmass Village - Town Council | single county | Pitkin | Susan Marolt; Britta Gustafson | 288 | 1.5% | 4 | 0 | 0 | 0 | 0 | compared | 90 | 51.4% |
| Town of Superior Council Member | single county | Boulder | Kelly Watt; Adam Vonnahme; John Heckm…<sup><a href="#opp-81">81</a></sup> | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Superior Mayor | single county | Boulder | Neal S. Shah | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Wellington Ballot Issue 2A | single county | Larimer | No/Against | 2,155 | 0.5% | 1 | 0 | 0 | 0 | 0 | compared | 165 | 64.9% |
| Town of Wiggins Mayor | single county | Morgan | Chris Franzen | 298 | 1.4% | 3 | 0 | 0 | 0 | 0 | compared | 98 | 50.9% |
| Town of Wiggins Trustee | single county | Morgan | Lance Fleming; Robert McKeighan; Chri…<sup><a href="#opp-82">82</a></sup> | 0 |  | 3 | 0 | 0 | 0 | 0 | compared |  |  |
| Town of Williamsburg - Board of Trustees | single county | Fremont | Brian Dreitz; Stephen (Steve) Harriso…<sup><a href="#opp-83">83</a></sup> | 4 | 0.0% | 1 | 0 | 0 | 0 | 0 | compared | 106 | 99.0% |
| Town of Williamsburg - Mayor | single county | Fremont | Joelina Espinoza | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| Trustee | single county | Mesa | Vernon E. Bruse; Wyatt A. Ransom; N. …<sup><a href="#opp-84">84</a></sup> | 0 |  | 1 | 0 | 0 | 0 | 0 | compared |  |  |
| Washington County Assessor | single county | Washington | Hali Thompson | 0 |  | 60 | 0 | 0 | 0 | 0 | compared |  |  |
| Washington County Clerk and Recorder | single county | Washington | Annie Kuntz | 0 |  | 60 | 0 | 0 | 0 | 0 | compared |  |  |
| Washington County Commissioner - District 1 | single county | Washington | Richard Alonso Holtorf | 0 |  | 60 | 0 | 0 | 0 | 0 | compared |  |  |
| Washington County Coroner | single county | Washington | Dallas Bowin | 0 |  | 60 | 0 | 0 | 0 | 0 | compared |  |  |
| Washington County Court Judge - Hansen | single county | Washington | YES | 1,082 | 44.3% | 60 | 0 | 0 | 0 | 0 | compared | 66 | <0.01% |
| Washington County Sheriff | single county | Washington | Robbie Furrow | 0 |  | 60 | 0 | 0 | 0 | 0 | compared |  |  |
| Washington County Treasurer | single county | Washington | Michelle Swan | 0 |  | 60 | 0 | 0 | 0 | 0 | compared |  |  |
| Weld County Assessor | single county | Weld | Jason A Marini | 0 |  | 148 | 0 | 0 | 0 | 0 | compared |  |  |
| Weld County Clerk and Recorder | single county | Weld | Rudy Santos | 0 |  | 148 | 0 | 0 | 0 | 0 | compared |  |  |
| Weld County Commissioner - At-Large | single county | Weld | Steve Reams | 20,166 | 13.2% | 148 | 0 | 0 | 0 | 0 | compared | 149 | <0.01% |
| Weld County Commissioner - District 2 | single county | Weld | Scott James | 0 |  | 58 | 0 | 0 | 0 | 0 | compared |  |  |
| Weld County Council - District 3 | single county | Weld | Elijah Hatch | 0 |  | 38 | 0 | 0 | 0 | 0 | compared |  |  |
| Weld County Court Judge - Briggs | single county | Weld | Yes | 33,314 | 21.8% | 148 | 0 | 0 | 0 | 0 | compared | 149 | <0.01% |
| Weld County Court Judge - Meyer | single county | Weld | Yes | 32,844 | 21.5% | 148 | 0 | 0 | 0 | 0 | compared | 149 | <0.01% |
| Weld County Court Judge - Nichols | single county | Weld | Yes | 26,443 | 17.3% | 148 | 0 | 0 | 0 | 0 | compared | 149 | <0.01% |
| Weld County School District RE-1 Ballot Issue 4B | single county | Weld | No/Against | 451 | 0.3% | 4 | 0 | 0 | 0 | 0 | compared | 149 | 80.9% |
| Weld County School District RE-2 Ballot Issue 4A | single county | Weld | No/Against | 1,115 | 0.7% | 6 | 0 | 0 | 0 | 0 | compared | 149 | 59.2% |
| Weld County Sheriff | single county | Weld | Matt Turner | 25,586 | 16.8% | 148 | 0 | 0 | 0 | 0 | compared | 149 | <0.01% |
| West End Health Service District Ballot Issue 6B | single county | Montrose | No/Against | 535 | 2.5% | 3 | 0 | 0 | 0 | 0 | compared | 62 | 47.7% |
| West End Health Service District Ballot Question 6A | single county | Montrose | Yes/For | 3 | 0.0% | 3 | 0 | 0 | 0 | 0 | compared | 62 | 99.6% |
| West End Health Service District Directors 1 | single county | Montrose | Lorraine Garvey; Ruth A. Reams | 419 | 1.9% | 3 | 0 | 0 | 0 | 0 | compared | 62 | 56.0% |
| West End Health Service District Directors 2 | single county | Montrose | Troy Masters; Randi Latham; Christine…<sup><a href="#opp-85">85</a></sup> | 0 |  | 3 | 0 | 0 | 0 | 0 | compared |  |  |
| West Routt Fire Protection District Ballot Issue 6A | single county | Routt | Yes/For | 224 | 1.6% | 11 | 0 | 0 | 0 | 0 | compared | 135 | 36.3% |
| Westminster Public Schools Ballot Issue 4A | single county | Adams | Yes/For | 10,353 | 2.5% | 13 | 0 | 0 | 0 | 0 | compared | 201 | 8.9% |
| Yuma County Assessor | single county | Yuma | Kaci Scholes | 0 |  | 56 | 0 | 0 | 0 | 0 | compared |  |  |
| Yuma County Clerk and Recorder | single county | Yuma | Haleigh Studer | 0 |  | 56 | 0 | 0 | 0 | 0 | compared |  |  |
| Yuma County Commissioner - District 1 | single county | Yuma | Cliff Leonhardt | 0 |  | 56 | 0 | 0 | 0 | 0 | compared |  |  |
| Yuma County Coroner | single county | Yuma | Javan Jones  | 0 |  | 56 | 0 | 0 | 0 | 0 | compared |  |  |
| Yuma County Sheriff | single county | Yuma | Larry Gilliland  | 0 |  | 56 | 0 | 0 | 0 | 0 | compared |  |  |
| Yuma County Treasurer | single county | Yuma | Chrystal Hammond | 0 |  | 56 | 0 | 0 | 0 | 0 | compared |  |  |

</div>

<div class="table-notes">
<p id="opp-1"><sup>1</sup> county portions targeted: Cheyenne - Colorado Court of Appeals Judge - Harris</p>
<p id="opp-2"><sup>2</sup> county portions targeted: Prowers - Colorado Court of Appeals Judge - Lum</p>
<p id="opp-3"><sup>3</sup> county portions targeted: Delta - Colorado Court of Appeals Judge - Moultrie</p>
<p id="opp-4"><sup>4</sup> county portions targeted: Garfield - Colorado Court of Appeals Judge - Sullivan</p>
<p id="opp-5"><sup>5</sup> county portions targeted: Baca - Colorado Supreme Court Justice - Hood</p>
<p id="opp-6"><sup>6</sup> county portions targeted: Broomfield - Proposition 132 (STATUTORY)</p>
<p id="opp-7"><sup>7</sup> county portions targeted: Gunnison - Proposition 135 (STATUTORY); Routt - Proposition 135 (STATUTORY)</p>
<p id="opp-8"><sup>8</sup> county portions targeted: Huerfano - Proposition 136 (STATUTORY)</p>
<p id="opp-9"><sup>9</sup> county portions targeted: Bent - Proposition 137 (STATUTORY); Custer - Proposition 137 (STATUTORY); Morgan - Proposition 137 (STATUTORY)</p>
<p id="opp-10"><sup>10</sup> county portions targeted: Washington - District Court Judge - 13th Judicial District - Christiansen; Yuma - District Court Judge - 13th Judicial District - Christiansen</p>
<p id="opp-11"><sup>11</sup> county portions targeted: Elbert - District Court Judge - 23rd Judicial District - Slade</p>
<p id="opp-12"><sup>12</sup> county portions targeted: Hinsdale - District Court Judge - 7th Judicial District - Jackson</p>
<p id="opp-13"><sup>13</sup> county portions targeted: Boulder - Front Range Passenger Rail District Ballot Issue 7A; Denver - Front Range Passenger Rail District Ballot Issue 7A; Larimer - Front Range Passenger Rail District Ballot Issue 7A</p>
<p id="opp-14"><sup>14</sup> Some voters outside the district received ballots carrying this measure; whether the CVR totals used here exclude their votes is not checked, so this margin may differ from the certified one</p>
<p id="opp-15"><sup>15</sup> Groundwater Management Subdistrict of the Central Colorado Water Conservancy District Ballot Issue 7C</p>
<p id="opp-16"><sup>16</sup> Regent of the University of Colorado - Congressional District 2</p>
<p id="opp-17"><sup>17</sup> Regent of the University of Colorado - Congressional District 6</p>
<p id="opp-18"><sup>18</sup> Regent of the University of Colorado - Congressional District 7</p>
<p id="opp-19"><sup>19</sup> Representative to the 120th United States Congress - District 1</p>
<p id="opp-20"><sup>20</sup> Representative to the 120th United States Congress - District 2</p>
<p id="opp-21"><sup>21</sup> Representative to the 120th United States Congress - District 3</p>
<p id="opp-22"><sup>22</sup> Representative to the 120th United States Congress - District 4</p>
<p id="opp-23"><sup>23</sup> Representative to the 120th United States Congress - District 6</p>
<p id="opp-24"><sup>24</sup> Representative to the 120th United States Congress - District 7</p>
<p id="opp-25"><sup>25</sup> Representative to the 120th United States Congress - District 8</p>
<p id="opp-26"><sup>26</sup> Roaring Fork School District RE-1 Ballot Issue 5C: Mill Levy Override</p>
<p id="opp-27"><sup>27</sup> Telluride School District R-1 Ballot Issue 5A: Save our Schools</p>
<p id="opp-28"><sup>28</sup> Town of Basalt Ballot Issue 3A: Increase Sales Tax for Public Services Facilities</p>
<p id="opp-29"><sup>29</sup> no examined card carried it; risk from the drawn cards in its counties, which show no misreported card</p>
<p id="opp-30"><sup>30</sup> Shannon Donnelly; Catherine Moya; Kathryn Hunt; David Ott; Mary Lou Withrow</p>
<p id="opp-31"><sup>31</sup> Yampa Valley Regional Transportation Authority Ballot Issue 7A</p>
<p id="opp-32"><sup>32</sup> Akron Rural Fire Protection District Referred Ballot Issue 6A</p>
<p id="opp-33"><sup>33</sup> Arapahoe County School District #6 Littleton Public Schools Ballot Issue 4A</p>
<p id="opp-34"><sup>34</sup> BALLOT QUESTION NO. 2A - IMPOSITION OF ONE-QUARTER PERCENT SALES AND USE TAX FOR DEPARTMENT OF FIRE AND TECHNOLOGY RELATED TO...</p>
<p id="opp-35"><sup>35</sup> BALLOT QUESTION NO. 2B - ADDITIONAL ONE-SIXTH OF ONE PERCENT (0.167%) SALES TAX FOR THE OPERATIONS AND CAPITAL IMPROVEMENT OF...</p>
<p id="opp-36"><sup>36</sup> Three commissioners resident in districts to be elected only by voters resident in the district; plus two commissioners resident in any district to be elected by voters of the whole county.</p>
<p id="opp-37"><sup>37</sup> CANON CITY SCHOOL DISTRICT RE-1 ISSUE 4A: MILL LEVY OVERRIDE EXTENSION</p>
<p id="opp-38"><sup>38</sup> City of Aspen Ballot Issue 2A: Debt for Water Treatment Facility Project</p>
<p id="opp-39"><sup>39</sup> Tina Marquis; Jill Adler Grano; Ryan Schuchard; Tara Winer; Sam Fuqua</p>
<p id="opp-40"><sup>40</sup> IRV: risk for the smallest assertion margin, valid only while every compared ranking matches</p>
<p id="opp-41"><sup>41</sup> Columbine Knolls Grove Metropolitan Recreation District Ballot Issue 6D</p>
<p id="opp-42"><sup>42</sup> Columbine Knolls Grove Metropolitan Recreation District Ballot Issue 6E</p>
<p id="opp-43"><sup>43</sup> DEER MOUNTAIN FIRE PROTECTION DISTRICT ISSUE 6A: TAX INCREASE FOR FIRE PROTECTION AND RELATED SERVICES</p>
<p id="opp-44"><sup>44</sup> District Court Judge - 2nd Judicial District (Juvenile) Gomez</p>
<p id="opp-45"><sup>45</sup> District Court Judge - 2nd Judicial District (Juvenile) McCarthy</p>
<p id="opp-46"><sup>46</sup> El Paso County School District No. 12 (Cheyenne Mountain) Ballot Issue 4B</p>
<p id="opp-47"><sup>47</sup> Eldorado Springs Public Improvement District of Boulder County Ballot Issue 6A</p>
<p id="opp-48"><sup>48</sup> Tracy J. Hutchins; Ryan McKenna; Paul Schwarzkopf; Ramon Anthony Atencio</p>
<p id="opp-49"><sup>49</sup> Gunnison County Ballot Question 1A - Dedicated Road &amp; Bridge Funding</p>
<p id="opp-50"><sup>50</sup> Carrie Wise; Kathy M. Koehler; Ari Adler; Rodney Archer; Sean Donovan; Alison Steele; Patrick Mayne; Michael DeLalla; Mary Plese</p>
<p id="opp-51"><sup>51</sup> Larimer County Colland Center Public Improvement District No. 82 Ballot Issue 6B</p>
<p id="opp-52"><sup>52</sup> Larimer County Stanley Heights Public Improvement District No. 81 Ballot Issue 6A</p>
<p id="opp-53"><sup>53</sup> Larimer County Terry Point Estates Public Improvement District No. 85 Ballot Issue 6C</p>
<p id="opp-54"><sup>54</sup> MOUNTAIN VIEW VILLAGES WATER AND SANITATION DISTRICT BALLOT ISSUE 6A</p>
<p id="opp-55"><sup>55</sup> MOUNTAIN VIEW VILLAGES WATER AND SANITATION DISTRICT BALLOT ISSUE 6B</p>
<p id="opp-56"><sup>56</sup> Morrison Creek Metropolitan Water &amp; Sanitation District Ballot Issue 6B</p>
<p id="opp-57"><sup>57</sup> R. Alec Lindeman; Steve Morris; Roman Kolodziej</p>
<p id="opp-58"><sup>58</sup> Pitkin County Ballot Issue 1A: Healthy Community Fund Mill Levy</p>
<p id="opp-59"><sup>59</sup> Proposed Charter Amendment No. 1C (4 year term of office with two term limits for Future Mayors)</p>
<p id="opp-60"><sup>60</sup> Publication Relating to Payment Bills and Statements Referendum 2B</p>
<p id="opp-61"><sup>61</sup> Snowmass Water and Sanitation District Ballot Issue 6A: Ziegler Reservoir Enhancement Bond</p>
<p id="opp-62"><sup>62</sup> Sombrero Ranch Public Improvement District of Boulder County Ballot Issue 6B</p>
<p id="opp-63"><sup>63</sup> Summerlin Public Improvement District of Boulder County Ballot Issue 6C</p>
<p id="opp-64"><sup>64</sup> Thompson Crossing Metropolitan District No. 2 Ballot Issue 6E</p>
<p id="opp-65"><sup>65</sup> Jennie Fancher; Ruth Stanley; Rich Carroll; Alan Sandberg</p>
<p id="opp-66"><sup>66</sup> Alexia McCarty; Chris Sturm; Anthony LaGreca</p>
<p id="opp-67"><sup>67</sup> John Damsma; Matt Holcomb; Kevin Botka; Troy Athmann; Michael W Ayres</p>
<p id="opp-68"><sup>68</sup> William R. Langridge; Jenae Lorenzo Lock; Scott Richard Walker; Bonnie L. Jackson</p>
<p id="opp-69"><sup>69</sup> Katie Soles; Adam Cwiklin; Brian Roman; Ken Jensen</p>
<p id="opp-70"><sup>70</sup> John Baker; Laura Meisner; Teresa Kahler; Norman Martinez; Melissa Agripino; Linda Shutt</p>
<p id="opp-71"><sup>71</sup> Jimmy Strickland; Rachel Regenold; Kait Chase</p>
<p id="opp-72"><sup>72</sup> Trevor Gann; Glen Frentress; Dana Haskins</p>
<p id="opp-73"><sup>73</sup> Rosemary Opatril; James Johnson; Eric Groswold</p>
<p id="opp-74"><sup>74</sup> Zachary Reyes; Matthew Cole; Lisa Marie Buesgens</p>
<p id="opp-75"><sup>75</sup> Grant Walker; Christopher Carl Miller; Marcia L. Aden</p>
<p id="opp-76"><sup>76</sup> Kim Heard; Ryan Hathorn; Jeff Morgan; Christine Smith</p>
<p id="opp-77"><sup>77</sup> Rebecca Becky" Albright"; Eric Alan Burton; William Bass; Tony Beltran; Dennis Stern</p>
<p id="opp-78"><sup>78</sup> Brandi Wilks; Anne Barrington; Erik Frandsen</p>
<p id="opp-79"><sup>79</sup> Richard Wuehler; Chris VanWhy; Charles Dixon; Glen Lester</p>
<p id="opp-80"><sup>80</sup> Lane Woodrich; James L. Cox; Gary W. Reed; Alvin C. Jackson</p>
<p id="opp-81"><sup>81</sup> Kelly Watt; Adam Vonnahme; John Heckman; Debra K. Bowes; Stephanie Miller</p>
<p id="opp-82"><sup>82</sup> Lance Fleming; Robert McKeighan; Chris Sandoval</p>
<p id="opp-83"><sup>83</sup> Brian Dreitz; Stephen (Steve) Harrison; Kristina Graham-Webb; David Hankins; Misty Smith; Skylar Miller</p>
<p id="opp-84"><sup>84</sup> Vernon E. Bruse; Wyatt A. Ransom; N. J. Fulmer</p>
<p id="opp-85"><sup>85</sup> Troy Masters; Randi Latham; Christine Daniels</p>
</div>

## Data and sources

The data and documents behind this page, in the site's public repository:

- The table: [`data/co-2026-opportunistic-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/co-2026-opportunistic-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/co-2026-opportunistic-contests.csv)), from ColoradoRLA's round-2 exports
