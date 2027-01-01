---
layout: default
title: Audited contests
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

# Audited contests

Every contest we know was audited after the November 3, 2026 general election, with its reported margin and the size of the audit's sample, from the states' own audit reports. The **diluted margin** is the margin divided by the ballots in the audit's universe; the smaller it is, the larger the sample a risk-limiting audit (RLA) needs. Contests and states are added as their reports appear. The data are in [audited-contests.csv](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv), built by `scripts/audited_contests.py`. One sampled ballot or batch often counts toward several contests, so a state's per-contest samples don't add up to the number of ballots or batches it drew. For an RLA, the **measured risk** is an upper bound on the chance that the audit would have confirmed the reported outcome if it were wrong, as of the audit's end; the audit stops once it is at or below the risk limit. It comes from Arlo's reports, and for Colorado is computed from ColoradoRLA's sample and discrepancy counts with the same Kaplan-Markov formula ColoradoRLA uses. In the state tables, short entries carry a numbered note, under the table, with the full wording; "EV" is early voting. An outcome of "not found" means we haven't found the audit's results published.

**What these tables don't show.** A confirmed outcome here means the audit's own check passed; it is not yet a public demonstration that the outcome is right. In particular:

- **The data audited, fixed before the draw.** Except where a state's page says otherwise, we did not find the data being audited (ballot manifests, batch tallies or cast vote records) published, or committed to with hashes, before the random draw. (Georgia posted hashes of its manifests and batch totals about 1 hour 50 minutes after its dice roll began: before the hand counts, but after the seed was known.) Without that, the public can't confirm that the sample was checked against the results as they stood before anyone knew which ballots would be drawn.
- **Voter-verified paper.** An audit can only confirm what the paper records. In Georgia nearly all voters use ballot-marking devices, whose printed summaries many voters don't check, so a hand count of them confirms the count of what was printed, not that the printouts match what voters chose. The same holds wherever ballot-marking devices are used for all voters, as in some counties of other states here.
- **The rest of the evidence.** We haven't checked whether each audit followed the other principles and practices it depends on: ballot accounting and reconciliation, chain of custody of the paper, a public and verifiable random seed, correct sampling and risk calculations, independent and public observation, and full publication of the results. Hand counts of a fixed percentage, rather than risk-limiting audits, also give no measure of how strongly they support the outcome.

These are the elements of [evidence-based elections](https://www.stat.berkeley.edu/~stark/Preprints/evidenceVote12.pdf); the state pages note what we have found for each.

<div class="table-scroll summary" markdown="1">

| State | Contests | Method | Risk limit | Highest measured risk | Sample per contest |
|---|---|---|---|---|---|
| <a href="#arizona">Arizona</a> | 66 | hand count; hand count (A.R.S. 16-663(B)) |  |  | 2–11 polling places and early-ballot batches; vote centers (of 211); vote centers and early-ballot batches |
| <a href="#california">California</a> | every contest | hand count (1% manual tally) |  |  |  precincts and batches |
| <a href="#colorado">Colorado</a> | 52 targeted, plus [863 compared](../colorado-opportunistic/) on the same ballot cards | ballot comparison | 3% | 2.9% | 23–273 ballot cards |
| <a href="#delaware">Delaware</a> | 3 | hand count (15 Del. C. 5015, Phase 3) |  |  | 1–2 election districts |
| <a href="#district-of-columbia">District of Columbia</a> | 3 | hand count (manual audit) |  |  | 1–8 precincts |
| <a href="#florida">Florida</a> | every contest | automated independent audit (Clear Ballot); manual audit (Fla. Stat. 101.591) |  |  | 1–16 precincts |
| <a href="#georgia">Georgia</a> | 20 | batch comparison | 5% | 4.8% | 7–67 batches |
| <a href="#idaho">Idaho</a> | 8 | hand count (Idaho Code 34-1203A) |  |  |  precincts |
| <a href="#indiana">Indiana</a> | 4 | ballot-level risk-limiting audit (VSTOP) | 1% |  | 46–61 ballots |
| <a href="#iowa">Iowa</a> | 2 | hand count (Iowa Code 50.51) |  |  | 99 precincts |
| <a href="#kansas">Kansas</a> | 7 | hand count (close-race audit); hand count (post-election audit) |  |  |  precincts |
| <a href="#kentucky">Kentucky</a> | 1 | hand-to-eye audit (KRS 117.383(8)) |  |  | 1 scanner |
| <a href="#maryland">Maryland</a> | 1 | batch comparison (Arlo) | 10% | 5.8% | 9 batches |
| <a href="#michigan">Michigan</a> | 1 | hand count of random batches (statewide audit) |  |  |   |
| <a href="#minnesota">Minnesota</a> | 10 | hand count |  |  | 6–223 precincts |
| <a href="#montana">Montana</a> | 6 | hand count (MCA 13-17-503) |  |  |  precincts |
| <a href="#nebraska">Nebraska</a> | 3 | hand count (Mandatory Manual Audit) |  |  |  precincts |
| <a href="#new-hampshire">New Hampshire</a> | 9 | device audit |  |  | 1 device |
| <a href="#new-jersey">New Jersey</a> | 13 | hand count of at least 2% of election districts (county audits) |  |  |  election districts and batches |
| <a href="#new-mexico">New Mexico</a> | 1 | hand count (voting system check, NMSA 1-14-13.2) |  |  |  precincts |
| <a href="#north-carolina">North Carolina</a> | 1 | hand count |  |  | 200 precincts, early-voting sites and absentee groups |
| <a href="#ohio">Ohio</a> | 3 | hand count (sample of 5% of ballots) |  |  |   |
| <a href="#pennsylvania">Pennsylvania</a> | 1 | batch comparison | 10% | 6.9% | 14 batches |
| <a href="#rhode-island">Rhode Island</a> | 2 | ballot polling; batch comparison | 9% | 8.7% | 14–900 batches; draws |
| <a href="#south-carolina">South Carolina</a> | 170 | hand count |  |  | 1–2 early-voting centers; precincts; precincts and early-voting centers; wards |
| <a href="#tennessee">Tennessee</a> | 1 | re-tabulation on separate equipment (Tenn. Code 2-20-103) |  |  |   |
| <a href="#texas">Texas</a> | 50 | ballot polling; hand count (sample) | 10% | 0.48% | 7–1,200 ballots; voting sites and mail precincts |
| <a href="#vermont">Vermont</a> | every contest | re-count of all ballots on the Secretary of State's auditing machines (17 V.S.A. 2493) |  |  | 7 towns |
| <a href="#virginia">Virginia</a> | 1 | batch comparison | 10% |  |   |
| <a href="#washington">Washington</a> | 6 | ballot comparison (Arlo) | 5% |  |   |
| <a href="#wisconsin">Wisconsin</a> | 7 | full hand count; voting equipment audit; voting equipment audit (hand count of the selected reporting units) |  |  | 3–71,166 ballots; reporting units; wards |
| <a href="#wyoming">Wyoming</a> | 8 | hand count (SF 113, about 5% of Election Day ballots) |  |  | 2 polling places; precincts |

</div>

## Arizona

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Corporation Commissioner | Apache County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (800 ballots) | no discrepancies |
| Proposition 144 | Apache County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (800 ballots) | no discrepancies |
| U.S. Representative in Congress District 2 | Apache County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (800 ballots) | no discrepancies |
| State Representative District 6 | Apache County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (800 ballots) | no discrepancies |
| Attorney General | Apache County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (800 ballots) | no discrepancies |
| U.S. Representative in Congress District 7 | Cochise County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (2,210 ballots) | no differences |
| Governor and Lieutenant Governor | Cochise County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (2,210 ballots) | no differences |
| State Senator District 19 | Cochise County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (2,210 ballots) | no differences |
| Proposition 144 | Cochise County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (2,210 ballots) | no differences |
| Attorney General | Coconino County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> (834 ballots) | no discrepancies |
| Superintendent of Public Instruction | Coconino County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> (834 ballots) | no discrepancies |
| Proposition 320 | Coconino County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> (834 ballots) | no discrepancies |
| U.S. Representative in Congress District 2 | Coconino County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> (834 ballots) | no discrepancies |
| State Representative District 7 | Coconino County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> (834 ballots) | no discrepancies |
| U.S. Representative in Congress District 2 | Gila County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | matched |
| Secretary of State | Gila County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | matched |
| Superintendent of Public Instruction | Gila County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | matched |
| State Representative District 7 | Gila County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | matched |
| Proposition 142 | Gila County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | within margin<sup><a href="#az-4">4</a></sup> |
| U.S. Representative in Congress District 2 | Graham County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (309 ballots) | no discrepancies |
| State Treasurer | Graham County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (309 ballots) | no discrepancies |
| Proposition 320 | Graham County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (309 ballots) | no discrepancies |
| State Senator District 6 | Graham County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (309 ballots) | no discrepancies |
| U.S. Representative in Congress District 6 | Greenlee County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| State Representative District 19 | Greenlee County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| Governor and Lieutenant Governor | Greenlee County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| Proposition 319 | Greenlee County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| Secretary of State | La Paz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| Proposition 142 | La Paz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| State Representative District 30 | La Paz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| U.S. Representative in Congress District 9 | La Paz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| U.S. Representative in Congress<sup><a href="#az-5">5</a></sup> | Maricopa County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 6 sites<sup><a href="#az-1">1</a></sup> (11,938 ballots) | within margin<sup><a href="#az-6">6</a></sup> |
| Corporation Commissioner | Maricopa County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 6 sites<sup><a href="#az-1">1</a></sup> (11,938 ballots) | within margin<sup><a href="#az-7">7</a></sup> |
| State Senator (all districts in county) | Maricopa County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 6 sites<sup><a href="#az-1">1</a></sup> (11,938 ballots) | within margin<sup><a href="#az-8">8</a></sup> |
| Proposition 316 | Maricopa County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 6 sites<sup><a href="#az-1">1</a></sup> (11,938 ballots) | within margin<sup><a href="#az-9">9</a></sup> |
| State Representative District 27 (recount hand count) | Maricopa County | automatic recount (margin within 0.5%); vote centers drawn by lot by the party county chairs, Nov 20 | 312 | 0.4% | 11 vote centers (of 211) (2,725 ballots) | no differences (2,725 votes) |
| Superintendent of Public Instruction | Mohave County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> | no difference |
| Proposition 316 | Mohave County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> | no difference |
| State Representative District 30 | Mohave County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> | within margin<sup><a href="#az-10">10</a></sup> |
| U.S. Representative in Congress District 9 | Mohave County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-3">3</a></sup> | within margin<sup><a href="#az-11">11</a></sup> |
| U.S. Representative in Congress District 2 | Navajo County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (748 ballots) | matched<sup><a href="#az-12">12</a></sup> |
| State Senator District 7 | Navajo County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (748 ballots) | matched<sup><a href="#az-12">12</a></sup> |
| State Representative District 6 | Navajo County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (748 ballots) | matched<sup><a href="#az-12">12</a></sup> |
| State Treasurer | Navajo County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (748 ballots) | matched<sup><a href="#az-12">12</a></sup> |
| Proposition 144 | Navajo County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> (748 ballots) | matched<sup><a href="#az-12">12</a></sup> |
| Governor and Lieutenant Governor | Pima County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 3 sites<sup><a href="#az-1">1</a></sup> | within margin<sup><a href="#az-13">13</a></sup> |
| Proposition 318 | Pima County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 3 sites<sup><a href="#az-1">1</a></sup> | within margin<sup><a href="#az-13">13</a></sup> |
| U.S. Representative in Congress (Districts 6 and 7) | Pima County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 3 sites<sup><a href="#az-1">1</a></sup> | within margin<sup><a href="#az-13">13</a></sup> |
| State Representative (Districts 16-23 as on ballot) | Pima County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 3 sites<sup><a href="#az-1">1</a></sup> | no differences |
| U.S. Representative in Congress (Districts 2, 5, 6, 7) | Pinal County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 3 sites<sup><a href="#az-3">3</a></sup> | no discrepancies |
| Proposition 319 | Pinal County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 3 sites<sup><a href="#az-3">3</a></sup> | no discrepancies |
| Superintendent of Public Instruction | Pinal County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 3 sites<sup><a href="#az-3">3</a></sup> | no discrepancies |
| State Representative (Districts 7, 10, 15, 16, 17) | Pinal County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 3 sites<sup><a href="#az-3">3</a></sup> | no discrepancies |
| State Mine Inspector | Santa Cruz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | within margin<sup><a href="#az-14">14</a></sup> |
| Proposition 144 | Santa Cruz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no difference |
| State Senator District 19 | Santa Cruz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no difference |
| State Senator District 21 | Santa Cruz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | within margin<sup><a href="#az-15">15</a></sup> |
| U.S. Representative in Congress District 7 | Santa Cruz County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | within margin<sup><a href="#az-16">16</a></sup> |
| U.S. Representative in Congress District 2 | Yavapai County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| Governor and Lieutenant Governor | Yavapai County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| State Representative District 30 | Yavapai County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| Proposition 142 | Yavapai County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no discrepancies |
| U.S. Representative in Congress District 7 | Yuma County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no difference |
| State Representative District 23 | Yuma County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no difference |
| Superintendent of Public Instruction | Yuma County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | 1-vote difference<sup><a href="#az-17">17</a></sup> |
| Proposition 319 | Yuma County | random draw<sup><a href="#az-2">2</a></sup> |  |  | 2 sites<sup><a href="#az-1">1</a></sup> | no difference |

</div>

<div class="table-notes">
<p id="az-1"><sup>1</sup> vote centers and early-ballot batches</p>
<p id="az-2"><sup>2</sup> random draw (by lot, party county chairs or designees)</p>
<p id="az-3"><sup>3</sup> polling places and early-ballot batches</p>
<p id="az-4"><sup>4</sup> early ballots: 2-vote difference (No 105 hand vs 103 machine; margin 1.1%), within the designated margin of 3 votes or 1%</p>
<p id="az-5"><sup>5</sup> U.S. Representative in Congress (all districts in county)</p>
<p id="az-6"><sup>6</sup> vote centers: 3-vote difference (0.045%); early: none; within 1% designated margin</p>
<p id="az-7"><sup>7</sup> vote centers: 7-vote difference (0.059%); early: 1 (0.011%, batch 1); within 1% designated margin</p>
<p id="az-8"><sup>8</sup> vote centers: 3-vote difference (0.046%); early: none; within 1% designated margin</p>
<p id="az-9"><sup>9</sup> vote centers: 4-vote absolute difference (0.063%), net 0; early: none; within 1% designated margin</p>
<p id="az-10"><sup>10</sup> 1-vote difference at precinct 219 (0.09%), within the margin of less than 1%</p>
<p id="az-11"><sup>11</sup> 1-vote difference at precinct 219 (0.13%), within the margin of less than 1%</p>
<p id="az-12"><sup>12</sup> vote centers matched after justification of one electronically adjudicated ballot; early ballots no discrepancies</p>
<p id="az-13"><sup>13</sup> early: 1-vote difference (0.03%); vote centers: none; within variance</p>
<p id="az-14"><sup>14</sup> 1-vote difference at VC 8 (0.541%), under the 3-vote designated margin</p>
<p id="az-15"><sup>15</sup> 1-vote difference at VC 9 (0.461%), under the 3-vote designated margin</p>
<p id="az-16"><sup>16</sup> 1-vote difference at VC 9 (0.446%), under the 3-vote designated margin</p>
<p id="az-17"><sup>17</sup> 1-vote difference at Main Library (0.07%); board did not investigate further</p>
</div>

Sources: <https://apps.azsos.gov/election/2026/canvass/4-LD27-RECOUNT-HC-Audit-Report-NOV2026-FINAL.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Apache.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Cochise.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Gila.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Graham.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Greenlee.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_LaPaz.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Maricopa.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Mohave.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Navajo.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Pima.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Pinal.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Santa_Cruz.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Yavapai.pdf>, <https://apps.azsos.gov/election/2026/handcount/2026_General_HandCount_Yuma.pdf>, <https://apps.azsos.gov/election/2026/handcount/Santa-Cruz-CountyAZ-Final-Hand-Count-Report-11062026-amended-11232026.pdf>, <https://apps.azsos.gov/election/2026/handcount/coconino-ge/Hand-Count-Audit-Report-Secretary-State-November-3-General-Election.pdf>

## California

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| every contest on the ballot<sup><a href="#ca-1">1</a></sup> | statewide (52 of 58 counties reporting) | random draw of 1% of precincts<sup><a href="#ca-2">2</a></sup> |  |  | precincts and batches (325,945 ballots) | 28 counties reported no discrepancies<sup><a href="#ca-3">3</a></sup> |

</div>

<div class="table-notes">
<p id="ca-1"><sup>1</sup> every contest on the ballot (178 state and federal contests in 1,692 county pieces, plus local contests)</p>
<p id="ca-2"><sup>2</sup> random draw of 1% of precincts (and of vote-by-mail batches, in the two-part method), plus a precinct or batch for each contest not yet covered (Elections Code 15360)</p>
<p id="ca-3"><sup>3</sup> 28 counties reported no discrepancies; 22 reported some (about 58 votes in all, mostly marking and adjudication); 2 unclear</p>
</div>

Sources: <https://www.sos.ca.gov/elections/post-election-audits/1percent-manual-tally/2026-november-general-election>

## Colorado

<div class="callout" markdown="1">

**This table is only a small part of the evidence from Colorado's audit.** It lists the contests
ColoradoRLA targeted as wholes: the five statewide contests and 47 contests within single
counties. But Colorado's audit boards compared every contest on every ballot card drawn, so
hundreds more contests were checked too, opportunistically, on cards drawn for these targets. See
**[Colorado's opportunistic contests](../colorado-opportunistic/)** for all 929 other contests,
with the cards examined and the discrepancies found in each. Measured the way ColoradoRLA measures
its targets, the cards that happened to be drawn bring **288 of those contests to or
below Colorado's 3% risk limit**, out of 595 contested ones with a figure. That is
opportunistic evidence, not a risk-limiting audit of them: no sample was sized for those contests.

</div>

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Risk limit | Measured risk | Outcome |
|---|---|---|---|---|---|---|---|---|
| Attorney General | statewide | statewide target | 477,667 | 10.9% | 68 ballot cards | 3% | 2.6% | risk limit met |
| Governor / Lieutenant Governor | statewide | statewide target | 748,386 | 17.1% | 44 ballot cards | 3% | 2.3% | risk limit met |
| Secretary of State | statewide | statewide target | 624,522 | 14.2% | 53 ballot cards | 3% | 2.3% | risk limit met |
| State Treasurer | statewide | statewide target | 536,415 | 12.2% | 61 ballot cards | 3% | 2.5% | risk limit met |
| U.S. Senator | statewide | statewide target | 687,174 | 15.7% | 48 ballot cards | 3% | 2.3% | risk limit met |
| Arapahoe County Commissioner - District 2 | Arapahoe | targeted | 14,504 | 2.7% | 273 ballot cards | 3% | 2.9% | risk limit met |
| Archuleta County Ballot Issue 1A | Archuleta | targeted | 2,594 | 33.3% | 23 ballot cards | 3% | 1.8% | risk limit met |
| Boulder County Ballot Issue 1A | Boulder | targeted | 29,605 | 8.3% | 89 ballot cards | 3% | 2.6% | risk limit met |
| Chaffee County Commissioner - District 3 | Chaffee | targeted | 2,127 | 16.1% | 47 ballot cards | 3% | 2.2% | risk limit met |
| City of Alamosa Ballot Issue 2A - Extension of Streets Trust Fund Sales Tax | Alamosa | targeted | 443 | 7.1% | 104 ballot cards | 3% | 2.7% | risk limit met |
| City of Grand Junction Referred Measure 2B | Mesa | targeted | 3,663 | 4.7% | 156 ballot cards | 3% | 2.8% | risk limit met |
| City of Holyoke Ballot Measure 2B Tax Reallocation | Phillips | targeted | 487 | 24.7% | 31 ballot cards | 3% | 2.0% | risk limit met |
| City of Montrose Term Limits Ballot Question 2B | Montrose | targeted | 2,598 | 12.0% | 62 ballot cards | 3% | 2.5% | risk limit met |
| City of Sterling Referred Ballot Issue 2A | Logan | targeted | 369 | 4.6% | 159 ballot cards | 3% | 2.8% | risk limit met |
| City of Woodland Park Ballot Issue 2B | Teller | targeted | 1,461 | 10.1% | 73 ballot cards | 3% | 2.6% | risk limit met |
| CLEAR CREEK COUNTY BALLOT ISSUE 1A | Clear Creek | targeted | 258 | 4.9% | 150 ballot cards | 3% | 2.8% | risk limit met |
| Conejos County Sheriff | Conejos | targeted | 834 | 23.4% | 33 ballot cards | 3% | 1.9% | risk limit met |
| Costilla County Sheriff | Costilla | targeted | 378 | 14.6% | 51 ballot cards | 3% | 2.4% | risk limit met |
| Councilmember At-Large - Seat B | Denver | targeted | 32,729 | 5.2% | 141 ballot cards | 3% | 2.8% | risk limit met |
| Crowley County Court Judge - Boyce | Crowley | targeted | 158 | 11.6% | 64 ballot cards | 3% | 2.5% | risk limit met |
| Dolores County Sheriff | Dolores | targeted | 239 | 18.9% | 40 ballot cards | 3% | 2.2% | risk limit met |
| Douglas County Ballot Question 200 | Douglas | targeted | 7,872 | 3.6% | 204 ballot cards | 3% | 2.8% | risk limit met |
| Eagle County Sheriff | Eagle | targeted | 4,116 | 8.6% | 86 ballot cards | 3% | 2.7% | risk limit met |
| Fremont County Court Judge - Robak | Fremont | targeted | 1,462 | 7.0% | 106 ballot cards | 3% | 2.7% | risk limit met |
| Gilpin County Clerk and Recorder | Gilpin | targeted | 548 | 13.9% | 54 ballot cards | 3% | 2.4% | risk limit met |
| Grand County Clerk and Recorder | Grand | targeted | 601 | 5.3% | 140 ballot cards | 3% | 2.7% | risk limit met |
| Jackson County Assessor | Jackson | targeted | 155 | 23.1% | 39 ballot cards | 3% | 2.0% | risk limit met in round 2 |
| Kiowa County Ballot Issue 1B | Kiowa | targeted | 162 | 22.3% | 34 ballot cards | 3% | 2.1% | risk limit met |
| Kit Carson County Assessor | Kit Carson | targeted | 479 | 16.0% | 47 ballot cards | 3% | 2.4% | risk limit met |
| Lake County Commissioner District 1 | Lake | targeted | 562 | 16.3% | 46 ballot cards | 3% | 2.3% | risk limit met |
| La Plata County Treasurer | La Plata | targeted | 3,190 | 10.4% | 71 ballot cards | 3% | 2.6% | risk limit met |
| Las Animas County Treasurer | Las Animas | targeted | 625 | 9.3% | 80 ballot cards | 3% | 2.5% | risk limit met |
| LINCOLN COUNTY BALLOT ISSUE 1A: LODGING TAX | Lincoln | targeted | 259 | 12.8% | 58 ballot cards | 3% | 2.5% | risk limit met |
| Mineral County Coroner | Mineral | targeted | 203 | 31.0% | 25 ballot cards | 3% | 1.8% | risk limit met |
| Moffat County Court Judge - Hesson | Moffat | targeted | 594 | 11.0% | 68 ballot cards | 3% | 2.5% | risk limit met |
| Montezuma County Commissioner District 1 | Montezuma | targeted | 1,617 | 12.6% | 70 ballot cards | 3% | 2.4% | risk limit met in round 2 |
| Otero County Sheriff | Otero | targeted | 1,059 | 14.6% | 51 ballot cards | 3% | 2.4% | risk limit met |
| Ouray County Ballot Issue 1A | Ouray | targeted | 467 | 12.9% | 58 ballot cards | 3% | 2.4% | risk limit met |
| Park County Commissioner District 3 | Park | targeted | 1,214 | 12.2% | 61 ballot cards | 3% | 1.3% | risk limit met |
| Pitkin County Commissioner - District 1 | Pitkin | targeted | 1,544 | 8.2% | 90 ballot cards | 3% | 2.7% | risk limit met |
| Representative to the 120th U.S. Congress - District 5 | El Paso | targeted | 15,815 | 4.9% | 150 ballot cards | 3% | 2.8% | risk limit met |
| Rio Blanco County Ballot Question 1C | Rio Blanco | targeted | 450 | 14.9% | 50 ballot cards | 3% | 2.4% | risk limit met |
| Rio Grande County Sheriff | Rio Grande | targeted | 1,254 | 25.4% | 30 ballot cards | 3% | 2.0% | risk limit met |
| Saguache County Commissioner District 3 | Saguache | targeted | 461 | 16.1% | 47 ballot cards | 3% | 2.3% | risk limit met |
| San Miguel County Sheriff | San Miguel | targeted | 354 | 8.4% | 88 ballot cards | 3% | 2.7% | risk limit met |
| Sedgwick County Ballot Issue 1A | Sedgwick | targeted | 194 | 17.4% | 43 ballot cards | 3% | 2.3% | risk limit met |
| State Representative - District 52 | Larimer | targeted | 18,279 | 4.6% | 159 ballot cards | 3% | 2.8% | risk limit met |
| State Senator - District 20 | Jefferson | targeted | 18,044 | 2.9% | 257 ballot cards | 3% | 2.9% | risk limit met |
| State Senator - District 24 | Adams | targeted | 15,803 | 3.8% | 194 ballot cards | 3% | 2.8% | risk limit met |
| State Senator - District 3 | Pueblo | targeted | 5,985 | 4.3% | 171 ballot cards | 3% | 2.8% | risk limit met |
| Summit School District RE-1 Ballot Issue 4A | Summit | targeted | 768 | 5.1% | 143 ballot cards | 3% | 2.8% | risk limit met |
| Weld County Council - At-Large | Weld | targeted | 7,840 | 5.1% | 144 ballot cards | 3% | 2.7% | risk limit met |

</div>

Sources: <https://www.sos.state.co.us/pubs/elections/RLA/2026/general/files/round2/>

### County portions are not audited contests

In 19 of its targets, ColoradoRLA treated one county's share of a statewide or multi-county
contest as if it were a separate contest ("Bent - Proposition 137"), and sized that county's
sample from the margin within that county alone. The county's cards were compared with its cast
vote records, so the sample is real evidence about how that county counted the contest. But it
says little about whether the contest's reported winner really won: the outcome depends on every
county's votes, and in 9 of the 19 the county's own leading choice was the contest's loser, so
ColoradoRLA's "risk limit met" for those rows refers to a different result from the one that was
certified. (Front Range Passenger Rail District Ballot Issue 7A passed, as
[KUNC reported](https://www.kunc.org/news/2026-11-10/colorado-connector-officials-look-to-finalize-railroad-agreements-after-voters-approve-tax-hike)
on November 10.) No sample was sized for these 13 contests as wholes; like other contests on the drawn
cards, they were audited only opportunistically, with no risk limit. A sound design sizes the
sample for the whole contest from its own margin, statewide or across its counties, as Colorado
did for five statewide races, and meets any need for local coverage with a minimum sample in
every county.

These 19 rows are not counted among the audited contests above. Every contest that appeared on
the cards drawn, including these 13, is listed with its examined cards and discrepancies on
[Colorado's opportunistic contests](../colorado-opportunistic/).

<div class="table-scroll contests" markdown="1">

| County | Part of contest | County's sample | County's leader | Contest winner | Outcome |
|---|---|---|---|---|---|
| Baca | Colorado Supreme Court Justice - Hood | 83 ballot cards | No | Yes | county's cards compared; contest not risk-limited |
| Bent | Proposition 137 (STATUTORY) | 45 ballot cards | No/Against | Yes/For | county's cards compared; contest not risk-limited |
| Boulder | Front Range Passenger Rail District Ballot Issue 7A | 79 ballot cards | Yes/For | Yes/For | county's cards compared; contest not risk-limited |
| Broomfield | Proposition 132 (STATUTORY) | 92 ballot cards | No/Against | Yes/For | county's cards compared; contest not risk-limited |
| Cheyenne | Colorado Court of Appeals Judge - Harris | 64 ballot cards | No | Yes | county's cards compared; contest not risk-limited |
| Custer | Proposition 137 (STATUTORY) | 67 ballot cards | No/Against | Yes/For | county's cards compared; contest not risk-limited |
| Delta | Colorado Court of Appeals Judge - Moultrie | 62 ballot cards | Yes | Yes | county's cards compared; contest not risk-limited |
| Denver | Front Range Passenger Rail District Ballot Issue 7A | 50 ballot cards | Yes/For | Yes/For | county's cards compared; contest not risk-limited |
| Elbert | District Court Judge - 23rd Judicial District - Slade | 69 ballot cards | Yes | Yes | county's cards compared; contest not risk-limited |
| Garfield | Colorado Court of Appeals Judge - Sullivan | 68 ballot cards | Yes | Yes | county's cards compared; contest not risk-limited |
| Gunnison | Proposition 135 (STATUTORY) | 71 ballot cards | No/Against | Yes/For | county's cards compared; contest not risk-limited |
| Hinsdale | District Court Judge - 7th Judicial District - Jackson | 45 ballot cards | Yes | Yes | county's cards compared; contest not risk-limited |
| Huerfano | Proposition 136 (STATUTORY) | 52 ballot cards | Yes/For | No/Against | county's cards compared; contest not risk-limited |
| Larimer | Front Range Passenger Rail District Ballot Issue 7A | 147 ballot cards | Yes/For | Yes/For | county's cards compared; contest not risk-limited |
| Morgan | Proposition 137 (STATUTORY) | 98 ballot cards | No/Against | Yes/For | county's cards compared; contest not risk-limited |
| Prowers | Colorado Court of Appeals Judge - Lum | 83 ballot cards | Yes | Yes | county's cards compared; contest not risk-limited |
| Routt | Proposition 135 (STATUTORY) | 135 ballot cards | No/Against | Yes/For | county's cards compared; contest not risk-limited |
| Washington | District Court Judge - 13th Judicial District - Christiansen | 66 ballot cards | No | No | county's cards compared; contest not risk-limited |
| Yuma | District Court Judge - 13th Judicial District - Christiansen | 58 ballot cards | No | No | county's cards compared; contest not risk-limited |

</div>

## Delaware

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Representative | New Castle County | drawn by the county<sup><a href="#de-1">1</a></sup> | 108,671 |  | 2 election districts | matched (minutes) |
| Attorney General | Sussex County | drawn by the county<sup><a href="#de-1">1</a></sup> | 103,110 |  | 1 election district<sup><a href="#de-2">2</a></sup> | matched (minutes) |
| State Treasurer | Kent County | drawn by the county<sup><a href="#de-1">1</a></sup> | 93,967 |  | 1 election district<sup><a href="#de-2">2</a></sup> | matched (minutes) |

</div>

<div class="table-notes">
<p id="de-1"><sup>1</sup> drawn by the county (statewide office for Phase 3)</p>
<p id="de-2"><sup>2</sup> election districts</p>
</div>

Sources: <https://elections.delaware.gov/elections/post_election_audits.html>

## District of Columbia

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Initiative No. 86 | citywide | drawn by lot Oct 9<sup><a href="#dc-1">1</a></sup> |  |  | 8 precincts | within margin<sup><a href="#dc-2">2</a></sup> |
| State Board of Education, Ward 3 | Ward 3 | drawn by lot Oct 9<sup><a href="#dc-1">1</a></sup> |  |  | 1 precinct<sup><a href="#dc-3">3</a></sup> | within margin<sup><a href="#dc-2">2</a></sup> |
| State Board of Education, Ward 6 | Ward 6 | drawn by lot Oct 9<sup><a href="#dc-1">1</a></sup> |  |  | 1 precinct<sup><a href="#dc-3">3</a></sup> | within margin<sup><a href="#dc-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="dc-1"><sup>1</sup> drawn by lot Oct 9 (public, Zoom)</p>
<p id="dc-2"><sup>2</sup> machine and hand counts within 3 votes for every choice</p>
<p id="dc-3"><sup>3</sup> precincts</p>
</div>

Sources: <https://www.dcboe.org/getContentAsset/a1eb09f0-c0e0-409e-a8c8-b8cc4d30047d/5ebbd046-860b-4ee1-81c8-43d0e3bc446e/Public-Tables-Manual-Audit-GE-2026.pdf?language=en>

## Florida

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| every contest<sup><a href="#fl-1">1</a></sup> | Jefferson County | all ballots |  |  | 16 precincts | 3 vote differences in 299,580 ovals |
| Tourist Development Tax | Collier County | random draw<sup><a href="#fl-3">3</a></sup> |  |  | 1 precinct<sup><a href="#fl-2">2</a></sup> | not found |

</div>

<div class="table-notes">
<p id="fl-1"><sup>1</sup> every contest (automated independent audit of 100% of ballots)</p>
<p id="fl-2"><sup>2</sup> precincts</p>
<p id="fl-3"><sup>3</sup> random draw (Nov 13)</p>
</div>

Sources: <https://jefferson-soe.s3.amazonaws.com/uploads/2026/11/18085453/Post-Election-Automated-Audit-2026-General-Election.pdf>, <https://www.wgcu.org/elections/2026-11-17/supervisor-of-elections-in-southwest-florida-counties-certify-general-election-results-and-complete-post-election-audits>

## Georgia

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Risk limit | Measured risk | Outcome |
|---|---|---|---|---|---|---|---|---|
| US Senate | statewide | targeted | 755,387 | 17.9% | 20 batches (81,625 ballots) | 5% | 3.7% | risk limit met |
| Governor | statewide | targeted | 362,993 | 8.6% | 37 batches (129,464 ballots) | 5% | 4.3% | risk limit met |
| Lieutenant Governor | statewide | targeted | 497,504 | 11.8% | 28 batches (108,038 ballots) | 5% | 4.4% | risk limit met |
| Secretary of State | statewide | targeted | 474,873 | 11.3% | 30 batches (114,944 ballots) | 5% | 4.1% | risk limit met |
| Attorney General | statewide | targeted | 464,250 | 11.0% | 30 batches (114,944 ballots) | 5% | 4.4% | risk limit met |
| Commissioner of Agriculture | statewide | targeted | 320,840 | 7.6% | 41 batches (149,948 ballots) | 5% | 4.6% | risk limit met |
| US House of Representatives - District 1 | district | targeted | 7,655 | 2.8% | 67 batches (150,994 ballots) | 5% | 4.8% | risk limit met |
| US House of Representatives - District 2 | district | targeted | 52,784 | 21.4% | 15 batches (34,396 ballots) | 5% | 3.7% | risk limit met |
| US House of Representatives - District 3 | district | targeted | 55,384 | 17.0% | 19 batches (59,799 ballots) | 5% | 3.7% | risk limit met |
| US House of Representatives - District 4 | district | targeted | 171,696 | 64.3% | 7 batches (23,290 ballots) | 5% | 1.9% | risk limit met |
| US House of Representatives - District 5 | district | targeted | 245,060 | 79.0% | 7 batches (41,886 ballots) | 5% | 1.7% | risk limit met |
| US House of Representatives - District 6 | district | targeted | 201,645 | 61.1% | 8 batches (20,086 ballots) | 5% | 2.2% | risk limit met |
| US House of Representatives - District 7 | district | targeted | 42,167 | 12.2% | 25 batches (96,358 ballots) | 5% | 4.5% | risk limit met |
| US House of Representatives - District 8 | district | targeted | 55,163 | 20.6% | 16 batches (32,112 ballots) | 5% | 3.4% | risk limit met |
| US House of Representatives - District 9 | district | targeted | 57,333 | 18.4% | 19 batches (70,737 ballots) | 5% | 4.1% | risk limit met |
| US House of Representatives - District 10 | district | targeted | 23,720 | 7.2% | 38 batches (104,184 ballots) | 5% | 4.4% | risk limit met |
| US House of Representatives - District 11 | district | targeted | 35,263 | 10.6% | 29 batches (89,779 ballots) | 5% | 4.4% | risk limit met |
| US House of Representatives - District 12 | district | targeted | 11,268 | 4.1% | 61 batches (83,809 ballots) | 5% | 4.7% | risk limit met |
| US House of Representatives - District 13 | district | targeted | 185,414 | 59.1% | 8 batches (27,881 ballots) | 5% | 2.4% | risk limit met |
| US House of Representatives - District 14 | district | targeted | 50,384 | 17.4% | 18 batches (62,909 ballots) | 5% | 4.0% | risk limit met |

</div>

Sources: <https://mcusercontent.com/bb95d9c7cf4b94c9f44421f7c/files/>

## Idaho

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Attorney General | Adams County | county drawn by the State Board of Canvassers (Nov 13); contest chosen by the Secretary of State |  |  | precincts (2,221 ballots) | matched<sup><a href="#id-1">1</a></sup> |
| Attorney General | Bannock County | county drawn by the State Board of Canvassers (Nov 13); contest chosen by the Secretary of State |  |  | precincts (2,683 ballots) | 4 ballots short<sup><a href="#id-2">2</a></sup> |
| Advisory Question HB932 | Benewah County | county drawn by the State Board of Canvassers (Nov 13); contest chosen by the Secretary of State |  |  | precincts (2,134 ballots) | 36 ballots short of the canvass in a hand-counted county<sup><a href="#id-3">3</a></sup> |
| Attorney General | Caribou County | county drawn by the State Board of Canvassers (Nov 13); contest chosen by the Secretary of State |  |  | precincts (2,441 ballots) | one mark read as a vote rather than an overvote |
| Attorney General | Gem County | county drawn by the State Board of Canvassers (Nov 13); contest chosen by the Secretary of State |  |  | precincts (3,249 ballots) | one-vote difference |
| State Senate Legislative District 6 | Latah County | county drawn by the State Board of Canvassers (Nov 13); contest chosen by the Secretary of State |  |  | precincts (2,437 ballots) | 4 party-name marks read as votes |
| U.S. Representative District 2 | Oneida County | county drawn by the State Board of Canvassers (Nov 13); contest chosen by the Secretary of State |  |  | precincts (1,685 ballots) | voter history one lower than ballots |
| Advisory Question HB932 | Washington County | county drawn by the State Board of Canvassers (Nov 13); contest chosen by the Secretary of State |  |  | precincts (2,183 ballots) | no differences |

</div>

<div class="table-notes">
<p id="id-1"><sup>1</sup> hand count matched after 11 party-name marks were read as votes (7 Labrador, 4 Hickman); voter history one higher (empty absentee envelope)</p>
<p id="id-2"><sup>2</sup> 4 ballots short: write-in ballots stored apart from their precincts and batches</p>
<p id="id-3"><sup>3</sup> 36 ballots short of the canvass in a hand-counted county (multi-sheet ballots, undervote logging)</p>
</div>

Sources: <https://archive.voteidaho.gov/results/2026/general/audit_report_2026_general.pdf>

## Indiana

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Secretary of State | Monroe County | VSTOP voluntary audit |  |  | 61 ballots | passed |
| U.S. Representative District 9 | Monroe County | VSTOP voluntary audit |  |  | 61 ballots | passed |
| Circuit Court Clerk | Monroe County | VSTOP voluntary audit |  |  | 61 ballots | passed |
| three contests (not named in our source) | Lawrence County | VSTOP voluntary audit |  |  | 46 ballots | 100% match |

</div>

Sources: <https://bsquarebulletin.com/monroe-countys-election-results-pass-audit-61-ballots-a-10-sided-die-16-years-of-advocacy/>, <https://www.wbiw.com/2026/12/03/lawrence-county-completes-2026-general-election-post-election-audit-with-100-match-rate/>

## Iowa

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Senator | each county (one precinct) | designated by the Secretary of State; precincts drawn Nov 4 |  |  | 99 precincts | matched<sup><a href="#ia-1">1</a></sup> |
| Treasurer of State | each county (one precinct) | designated by the Secretary of State; precincts drawn Nov 4 |  |  | 99 precincts | matched<sup><a href="#ia-1">1</a></sup> |

</div>

<div class="table-notes">
<p id="ia-1"><sup>1</sup> matched in the counties reporting (Cass, Montgomery, Winnebago); statewide results not found</p>
</div>

Sources: <https://lucascounty.iowa.gov/files/auditor/post_election_audit_general_election_2026_69521.pdf>

## Kansas

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Governor | statewide (close-race audit, 10% of precincts) | close race<sup><a href="#ks-1">1</a></sup> | 11,142 |  | precincts | reported complete Nov 17<sup><a href="#ks-2">2</a></sup> |
| Secretary of State | statewide (close-race audit, 10% of precincts) | close race<sup><a href="#ks-1">1</a></sup> | 5,649 |  | precincts | reported complete Nov 17<sup><a href="#ks-2">2</a></sup> |
| Attorney General | statewide (close-race audit, 10% of precincts) | close race<sup><a href="#ks-1">1</a></sup> | 16,940 |  | precincts | reported complete Nov 17<sup><a href="#ks-2">2</a></sup> |
| State Representative, District 27 | House District 27 | close race<sup><a href="#ks-1">1</a></sup> | 84 |  | precincts | reported complete Nov 17<sup><a href="#ks-2">2</a></sup> |
| State Representative, District 40 | House District 40 | close race<sup><a href="#ks-1">1</a></sup> | 70 |  | precincts | reported complete Nov 17<sup><a href="#ks-2">2</a></sup> |
| State Representative, District 117 | House District 117 | close race<sup><a href="#ks-1">1</a></sup> | 174 |  | precincts | reported complete Nov 17<sup><a href="#ks-2">2</a></sup> |
| constitutional amendment, plus one federal, one legislative and one county contest per county | each county (1% of precincts) | drawn publicly by the Secretary of State Nov 4 |  |  | precincts | reported complete Nov 17<sup><a href="#ks-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="ks-1"><sup>1</sup> close race (Secretary of State)</p>
<p id="ks-2"><sup>2</sup> reported complete Nov 17; results not published</p>
</div>

Sources: <https://kssos.org/elections/26elec/2026-General-Election-Official-Vote-Totals.pdf>, <https://kssos.org/elections/post-election-audit.html>

## Kentucky

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| 5th Magisterial District (uncontested) | Clark County | random<sup><a href="#ky-1">1</a></sup> |  |  | 1 scanner | matched (1,578 votes) |

</div>

<div class="table-notes">
<p id="ky-1"><sup>1</sup> random (Secretary of State)</p>
</div>

Sources: <https://winchestersun.com/2026/11/13/hand-to-eye-audit-helps-ensure-election-accuracy/>

## Maryland

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Risk limit | Measured risk | Outcome |
|---|---|---|---|---|---|---|---|---|
| Comptroller | statewide (24 jurisdictions) | random draw<sup><a href="#md-1">1</a></sup> | 872,900 | 38.3% | 9 batches (16,282 ballots) | 10% | 5.8% | risk limit met |

</div>

<div class="table-notes">
<p id="md-1"><sup>1</sup> random draw (by the State Administrator, Nov 12)</p>
</div>

Sources: <https://elections.maryland.gov/voting_system/documents/gp26%20reports/2026-Gubernatorial-General-Election-Audit_Report.pdf>

## Michigan

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Senator | statewide | selected for the statewide audit |  |  |  | pending (seed rolled Dec 2) |

</div>

Sources: <https://www.yahoo.com/news/politics/articles/audit-michigan-u-senate-race-213252007.html>

## Minnesota

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Senator | statewide (87 counties) | random draw<sup><a href="#mn-1">1</a></sup> | 288,243 | 10.2% | 223 precincts | all 223 precincts acceptable<sup><a href="#mn-2">2</a></sup> |
| Governor | statewide (87 counties) | random draw<sup><a href="#mn-1">1</a></sup> | 363,967 | 12.9% | 223 precincts | all 223 precincts acceptable<sup><a href="#mn-3">3</a></sup> |
| U.S. Representative District 1 | Congressional District 1 | random draw<sup><a href="#mn-1">1</a></sup> | 317 | 0.1% | 46 precincts | all 46 precincts acceptable<sup><a href="#mn-4">4</a></sup> |
| U.S. Representative District 2 | Congressional District 2 | random draw<sup><a href="#mn-1">1</a></sup> | 53,636 | 14.3% | 14 precincts | all 14 precincts acceptable<sup><a href="#mn-5">5</a></sup> |
| U.S. Representative District 3 | Congressional District 3 | random draw<sup><a href="#mn-1">1</a></sup> | 106,576 | 28.2% | 7 precincts | all 7 precincts acceptable<sup><a href="#mn-6">6</a></sup> |
| U.S. Representative District 4 | Congressional District 4 | random draw<sup><a href="#mn-1">1</a></sup> | 155,633 | 46.3% | 8 precincts | all 8 precincts acceptable<sup><a href="#mn-7">7</a></sup> |
| U.S. Representative District 5 | Congressional District 5 | random draw<sup><a href="#mn-1">1</a></sup> | 207,649 | 60.3% | 6 precincts | all 6 precincts acceptable<sup><a href="#mn-8">8</a></sup> |
| U.S. Representative District 6 | Congressional District 6 | random draw<sup><a href="#mn-1">1</a></sup> | 42,489 | 11.6% | 19 precincts | all 19 precincts acceptable<sup><a href="#mn-9">9</a></sup> |
| U.S. Representative District 7 | Congressional District 7 | random draw<sup><a href="#mn-1">1</a></sup> | 98,822 | 29.9% | 79 precincts | all 79 precincts acceptable<sup><a href="#mn-10">10</a></sup> |
| U.S. Representative District 8 | Congressional District 8 | random draw<sup><a href="#mn-1">1</a></sup> | 22,239 | 6.2% | 44 precincts | all 44 precincts acceptable<sup><a href="#mn-11">11</a></sup> |

</div>

<div class="table-notes">
<p id="mn-1"><sup>1</sup> random draw (by lot at each county canvass)</p>
<p id="mn-2"><sup>2</sup> all 223 precincts acceptable; 66 had differences, none over 1 vote after explained differences</p>
<p id="mn-3"><sup>3</sup> all 223 precincts acceptable; 54 had differences, none over 1 vote after explained differences</p>
<p id="mn-4"><sup>4</sup> all 46 precincts acceptable; 11 had differences, none over 0 votes after explained differences</p>
<p id="mn-5"><sup>5</sup> all 14 precincts acceptable; 2 had differences, none over 0 votes after explained differences</p>
<p id="mn-6"><sup>6</sup> all 7 precincts acceptable; 6 had differences, none over 0 votes after explained differences</p>
<p id="mn-7"><sup>7</sup> all 8 precincts acceptable; 2 had differences, none over 0 votes after explained differences</p>
<p id="mn-8"><sup>8</sup> all 6 precincts acceptable; 4 had differences, none over 0 votes after explained differences</p>
<p id="mn-9"><sup>9</sup> all 19 precincts acceptable; 11 had differences, none over 1 vote after explained differences</p>
<p id="mn-10"><sup>10</sup> all 79 precincts acceptable; 20 had differences, none over 1 vote after explained differences</p>
<p id="mn-11"><sup>11</sup> all 44 precincts acceptable; 7 had differences, none over 0 votes after explained differences</p>
</div>

Sources: <https://www.sos.mn.gov/media/adyjt5ea/2026-post-election-review-results.xlsx>

## Montana

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Senator | 53 counties | drawn by dice by the State Board of Canvassers Nov 10 | 51,119 | 10.4% | precincts | results not found yet |
| U.S. Representative District 1 | counties in the district | drawn by dice by the State Board of Canvassers Nov 10 | 10,278 | 3.8% | precincts | results not found yet |
| U.S. Representative District 2 | counties in the district | drawn by dice by the State Board of Canvassers Nov 10 | 56,993 | 25.8% | precincts | results not found yet |
| Supreme Court Justice #4 | 53 counties | drawn by dice by the State Board of Canvassers Nov 10 | 87,219 | 18.8% | precincts | results not found yet |
| Constitutional Initiative No. 133 | 53 counties | drawn by dice by the State Board of Canvassers Nov 10 | 145,377 | 30.8% | precincts | results not found yet |
| Initiative No. 194 | 53 counties | drawn by dice by the State Board of Canvassers Nov 10 | 145,770 | 31.1% | precincts | results not found yet |

</div>

Sources: <https://sosmt.gov/secretary-christi-jacobsen-state-board-of-canvassers-selects-races-precincts-for-2026-general-election-post-election-audit/>

## Nebraska

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Senator | statewide (about 10% of precincts, every county) | chosen by the Secretary of State; precincts drawn at random | 43,660 | 5.6% | precincts | pending<sup><a href="#ne-1">1</a></sup> |
| Attorney General | statewide (about 10% of precincts, every county) | chosen by the Secretary of State; precincts drawn at random | 85,746 | 11.0% | precincts | pending<sup><a href="#ne-1">1</a></sup> |
| one contest chosen by each county | each county | chosen by each county |  |  | precincts | pending<sup><a href="#ne-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="ne-1"><sup>1</sup> pending (statewide results not posted; Lancaster County matched)</p>
<p id="ne-2"><sup>2</sup> pending (Lancaster County chose a legislative race; matched)</p>
</div>

Sources: <https://sos.nebraska.gov/sites/default/files/doc/elections/2026/2026_General_Canvass_Book.pdf>, <https://www.wowt.com/2026/11/20/mandatory-audit-lancaster-county-general-election-completed/>

## New Hampshire

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| all contests on the ballot | Hudson (Hillsborough County) | random draw<sup><a href="#nh-2">2</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins<sup><a href="#nh-3">3</a></sup> |
| all contests on the ballot | Manchester Ward 7 (Hillsborough County) | random draw<sup><a href="#nh-2">2</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins<sup><a href="#nh-4">4</a></sup> |
| all contests on the ballot | Concord Ward 4 (Merrimack County) | random draw<sup><a href="#nh-2">2</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins |
| all contests on the ballot | Laconia Ward 5 (Belknap County) | random draw<sup><a href="#nh-2">2</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins |
| all contests on the ballot | Moultonborough (Carroll County) | random draw<sup><a href="#nh-2">2</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins |
| all contests on the ballot | Portsmouth Ward 2 (Rockingham County) | random draw<sup><a href="#nh-2">2</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins |
| all contests on the ballot | Rochester Ward 3 (Strafford County) | random draw<sup><a href="#nh-2">2</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins |
| all contests on the ballot | Woodstock (Grafton County) | random draw<sup><a href="#nh-2">2</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins |
| all contests on the ballot | Nashua Ward 9 (Hillsborough County) | targeted<sup><a href="#nh-5">5</a></sup> |  |  | 1 device<sup><a href="#nh-1">1</a></sup> | within expected margins |

</div>

<div class="table-notes">
<p id="nh-1"><sup>1</sup> devices</p>
<p id="nh-2"><sup>2</sup> random draw (one polling place per registered-voter quartile per vendor, Oct 16, not public)</p>
<p id="nh-3"><sup>3</sup> within expected margins; differences of 1-2 votes in 5 contests (e.g. State Rep. Hillsborough 13)</p>
<p id="nh-4"><sup>4</sup> within expected margins; differences of up to 8 votes per candidate in 15 contests; one ballot discrepancy in the hand examination (Statutory Question 2)</p>
<p id="nh-5"><sup>5</sup> targeted (chosen by the Secretary of State, RSA 660:32)</p>
</div>

Sources: <https://www.sos.nh.gov/sites/g/files/ehbemt561/files/media/media_document/2026-general-election-audit-report.pdf>

## New Jersey

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Senator | counties: all 21 counties (Essex, Morris and Salem do not name their contests) | required<sup><a href="#nj-1">1</a></sup> | 834,905 | 27.9% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD1 | counties: Burlington, Camden, Gloucester | required<sup><a href="#nj-1">1</a></sup> | 108,250 | 41.2% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD2 | counties: Atlantic, Cape May, Cumberland, Gloucester, Ocean (and likely Salem) | required<sup><a href="#nj-1">1</a></sup> | 9,111 | 3.3% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD3 | counties: Burlington, Mercer, Monmouth | required<sup><a href="#nj-1">1</a></sup> | 77,878 | 27.8% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD4 | counties: Monmouth, Ocean | required<sup><a href="#nj-1">1</a></sup> | 47,801 | 17.8% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD5 | counties: Bergen, Passaic, Sussex | required<sup><a href="#nj-1">1</a></sup> | 77,755 | 28.2% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD6 | counties: Middlesex, Monmouth | required<sup><a href="#nj-1">1</a></sup> | 85,859 | 39.3% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD7 | counties: Hunterdon, Somerset, Sussex, Union, Warren | required<sup><a href="#nj-1">1</a></sup> | 56,389 | 16.7% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD8 | counties: Hudson, Union | required<sup><a href="#nj-1">1</a></sup> | 107,005 | 84.3% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD9 | counties: Bergen, Hudson, Passaic | required<sup><a href="#nj-1">1</a></sup> | 67,606 | 35.6% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD10 | counties: Hudson, Union | required<sup><a href="#nj-1">1</a></sup> | 128,580 | 69.5% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD11 | counties: Passaic | required<sup><a href="#nj-1">1</a></sup> | 67,086 | 23.2% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |
| U.S. House CD12 | counties: Mercer, Middlesex, Somerset, Union | required<sup><a href="#nj-1">1</a></sup> | 103,876 | 42.8% | election districts and batches | no differences that changed a result<sup><a href="#nj-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="nj-1"><sup>1</sup> required (N.J.S.A. 19:61-9 and the 2026 audit procedure)</p>
<p id="nj-2"><sup>2</sup> no differences that changed a result; small differences in Bergen, Sussex, Somerset and Cape May</p>
</div>

Sources: <https://nj.gov/state/elections/election-information-2026.shtml>

## New Mexico

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Governor | statewide (precincts in every county) | required; precincts drawn by the independent auditor Nov 16 | 106,908 | 14.7% | precincts | not published |

</div>

Sources: <https://www.sos.nm.gov/voting-and-elections/election-audits/>

## North Carolina

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Senate | statewide (100 counties) | the top contest, counted in every county<sup><a href="#nc-1">1</a></sup> |  |  | 200 precincts, early-voting sites and absentee groups | small differences, explained<sup><a href="#nc-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="nc-1"><sup>1</sup> the top contest, counted in every county (per the State Board)</p>
<p id="nc-2"><sup>2</sup> small differences, explained: 182 of 200 samples matched exactly and 16 differed by 3 votes or fewer, which the State Board attributes to unclear voter marks and hand-count mistakes. The two larger ones: in Avery County (5 and 7 votes) the State Board blames distractions during the hand count; in Halifax County, ballots re-fed after a scanner jam made the machine count 12 and 4 votes too high, a real counting error that the audit caught (the report doesn't say whether it was corrected). Too small to affect a statewide outcome; not a risk-limiting audit, so it gives no measured confidence in the outcome</p>
</div>

Sources: <https://s3.amazonaws.com/dl.ncsbe.gov/State_Board_Meeting_Docs/2026-11-24/Canvass/Post-Election_Audit_Report_November_2026.pdf>

## Ohio

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Attorney General | Lucas County | chosen by the Secretary of State<sup><a href="#oh-1">1</a></sup> | 39,230 | 24.4% |  | completed Dec 15<sup><a href="#oh-2">2</a></sup> |
| Representative to Congress District 9 | Lucas County | chosen by the Secretary of State<sup><a href="#oh-1">1</a></sup> | 46,862 | 29.2% |  | completed Dec 15<sup><a href="#oh-2">2</a></sup> |
| U.S. Senator | Lucas County | chosen by the Secretary of State<sup><a href="#oh-1">1</a></sup> | 42,133 | 26.2% |  | completed Dec 15<sup><a href="#oh-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="oh-1"><sup>1</sup> chosen by the Secretary of State (Directive 2026-48: three contests per county)</p>
<p id="oh-2"><sup>2</sup> completed Dec 15; 99.97% accuracy reported, with single-ballot differences in several precincts attributed to sorting</p>
</div>

Sources: <https://github.com/nealmcb/audit-results/blob/main/evidence/OH/oh-sos-lucas-investigation-2026-12-16.pdf>

## Pennsylvania

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Risk limit | Measured risk | Outcome |
|---|---|---|---|---|---|---|---|---|
| Governor | statewide | targeted | 1,115,188 | 22.2% | 14 batches (5,752 ballots) | 10% | 6.9% | risk limit met |

</div>

Sources: <https://www.pa.gov/content/dam/copapwp-pagov/en/vote/elections/risk-limiting-audit-reports/2026-general-election/audit-report-november-3-2026-general-election-2026-11-19t1653z.csv>

## Rhode Island

<div class="callout" markdown="1">

Rhode Island has posted its audit teams' tally sheets but no report yet. Our raw, unreviewed
transcriptions of the sheets are linked from the **[Rhode Island page](../states/RI/)**.

</div>

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Risk limit | Measured risk | Outcome |
|---|---|---|---|---|---|---|---|---|
| State Question 1 | statewide |  | 69,807 | 19.1% | 14 batches (13,490 ballots) | 9% | 8.7% | risk limit met<sup><a href="#ri-1">1</a></sup> |
| Westerly Town Council | Westerly |  | 878 | 9.7% | 900 draws (861 ballots) | 9% | 0.40% | risk limit met<sup><a href="#ri-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="ri-1"><sup>1</sup> risk limit met (achieved 8.7%, per the Board of Elections)</p>
<p id="ri-2"><sup>2</sup> risk limit met (achieved 0.4%, per the Board of Elections)</p>
</div>

Sources: <https://elections.ri.gov/elections/risk-limiting-audit-center>, <https://elections.ri.gov/sites/g/files/xkgbur756/files/2026-11/ballots%20needed%20as%20pdf.pdf>

## South Carolina

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Secretary of State | Abbeville County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 sites<sup><a href="#sc-1">1</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Abbeville County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Secretary of State | Aiken County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| School Board, District 6 | Aiken County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. Senate | Aiken County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council, District 6 | Aiken County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Wastewater Treatment Facilities Referendum | Aiken County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Attorney General | Allendale County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Allendale County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Allendale County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 8 | Anderson County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Broadview Zoning Referendum | Anderson County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Governor and Lieutenant Governor | Anderson County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Comptroller General | Anderson County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Watershed Conservation District, Three and Twenty | Anderson County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Secretary of State | Bamberg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. Senate | Bamberg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| U.S. House of Representatives, District 6 | Bamberg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Barnwell County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| State Superintendent of Education | Barnwell County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council, District 4 | Barnwell County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council, District 4 | Beaufort County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Beaufort County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. Senate | Beaufort County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Auditor | Beaufort County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Attorney General | Beaufort County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 117 | Berkeley County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Mayor, Hanahan | Berkeley County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Attorney General | Berkeley County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Superintendent of Education | Berkeley County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 precincts | hand count matched the tape |
| U.S. Senate | Calhoun County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Attorney General | Calhoun County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| School Board, District 2 | Calhoun County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| School Board of Trustees, District 7 | Charleston County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| County Council, District 2 | Charleston County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. House of Representatives, District 1 | Charleston County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Comptroller General | Charleston County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| U.S. Senate | Charleston County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Comptroller General | Cherokee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. House of Representatives, District 5 | Cherokee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Coroner | Cherokee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Cherokee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Treasurer | Chester County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Watershed Conservation District, Tinker's Creek | Chester County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Chester County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Probate Judge | Chesterfield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Attorney General | Chesterfield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Chesterfield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Comptroller General | Chesterfield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| School Board, District 6 | Clarendon County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Auditor | Clarendon County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Governor and Lieutenant Governor | Clarendon County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Clarendon County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Probate Judge | Colleton County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 sites<sup><a href="#sc-1">1</a></sup> | hand count matched the tape |
| County Treasurer | Colleton County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Colleton County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Governor and Lieutenant Governor | Darlington County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Comptroller General | Darlington County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Fire District Commissioner, Palmetto FD | Darlington County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| School Board, District 3 | Darlington County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Capital Projects Sales Tax Referendum | Dillon County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. Senate | Dillon County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Auditor | Dillon County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Treasurer | Dorchester County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| State House of Representatives, District 98 | Dorchester County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Governor and Lieutenant Governor | Dorchester County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council, District 1 | Dorchester County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 94 | Dorchester County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Secretary of State | Edgefield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| School Board, District 2 | Edgefield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| U.S. Senate | Edgefield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| U.S. House of Representatives, District 5 | Fairfield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Probate Judge | Fairfield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Fairfield County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 62 | Florence County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. House of Representatives, District 7 | Florence County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Auditor | Florence County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Florence County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 ward<sup><a href="#sc-5">5</a></sup> | hand count matched the tape |
| State Superintendent of Education | Georgetown County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| School Board At Large | Georgetown County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Attorney General | Georgetown County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Local Option Sales Tax Referendum | Georgetown County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 22 | Greenville County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. Senate | Greenville County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Greenville County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Governor and Lieutenant Governor | Greenville County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Treasurer | Greenville County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Greenwood County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. Senate | Greenwood County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council, District 2 | Greenwood County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Treasurer | Greenwood County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Superintendent of Education | Hampton County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Hampton County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 precincts | hand count matched the tape |
| U.S. Senate | Horry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| County Council, District 1 | Horry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Board of Education District, District 1 | Horry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Treasurer | Horry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Attorney General | Horry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 120 | Jasper County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. Senate | Jasper County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Jasper County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Secretary of State | Jasper County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Secretary of State | Kershaw County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Coroner | Kershaw County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 precincts | hand count matched the tape |
| U.S. House of Representatives, District 5 | Kershaw County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council, District 4 | Lancaster County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Secretary of State | Lancaster County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Solicitor Circuit 6 | Lancaster County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| School Board, District 1 | Lancaster County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 14 | Laurens County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| State Treasurer | Laurens County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 precincts | hand count matched the tape |
| Probate Judge | Laurens County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Attorney General | Lee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count 1 vote below the tape |
| State Treasurer | Lee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Lee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Comptroller General | Lexington County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 sites<sup><a href="#sc-1">1</a></sup> | hand count matched the tape |
| County Council, District 7 | Lexington County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. House of Representatives, District 2 | Lexington County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Secretary of State | Lexington County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Solicitor Circuit 12 | Marion County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. Senate | Marion County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Governor and Lieutenant Governor | Marion County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count 1 vote below the tape<sup><a href="#sc-6">6</a></sup> |
| Mayor, Blenheim | Marlboro County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Comptroller General | Marlboro County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Governor and Lieutenant Governor | Marlboro County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council, District 5 | McCormick County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| McCormick School District Referendum | McCormick County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Comptroller General | McCormick County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Town Council, Pomaria | Newberry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| School Board, District 5 | Newberry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 ward<sup><a href="#sc-5">5</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Newberry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Attorney General | Newberry County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| City of Westminster Municipal Tax Referendum | Oconee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Soil and Water District Commission | Oconee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Treasurer | Oconee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Fire District Commissioner, Keowee Fire Protection | Oconee County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| School Board, District 5 | Orangeburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Auditor | Orangeburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Secretary of State | Orangeburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 93 | Orangeburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Town Council, Central | Pickens County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 sites<sup><a href="#sc-1">1</a></sup> | hand count matched the tape |
| Secretary of State | Pickens County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Superintendent of Education | Pickens County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Superintendent of Education | Richland County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| State House of Representatives, District 78 | Richland County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| County Council, District 11 | Richland County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 74 | Richland County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 ward<sup><a href="#sc-5">5</a></sup> | hand count matched the tape |
| Secretary of State | Richland County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 ward<sup><a href="#sc-5">5</a></sup> | hand count matched the tape |
| Governor and Lieutenant Governor | Saluda County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Saluda County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Secretary of State | Saluda County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Comptroller General | Spartanburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| State Treasurer | Spartanburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| U.S. House of Representatives, District 5 | Spartanburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Spartanburg County School District 2, Referendum 2 | Spartanburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council Chair | Spartanburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Council, District 2 | Sumter County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Secretary of State | Sumter County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Sumter County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 51 | Sumter County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| County Supervisor | Union County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | Union County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 ward<sup><a href="#sc-5">5</a></sup> | hand count 1 vote below the tape<sup><a href="#sc-7">7</a></sup> |
| Governor and Lieutenant Governor | Union County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count 1 vote above the tape |
| Soil and Water District Commission | Williamsburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Secretary of State | Williamsburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| School Board At Large | Williamsburg County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State House of Representatives, District 46 | York County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 2 sites<sup><a href="#sc-1">1</a></sup> | hand count matched the tape |
| Commissioner of Agriculture | York County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 EV center<sup><a href="#sc-4">4</a></sup> | hand count matched the tape |
| Probate Judge | York County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |
| State Superintendent of Education | York County | random draw<sup><a href="#sc-2">2</a></sup> |  |  | 1 precinct<sup><a href="#sc-3">3</a></sup> | hand count matched the tape |

</div>

<div class="table-notes">
<p id="sc-1"><sup>1</sup> precincts and early-voting centers</p>
<p id="sc-2"><sup>2</sup> random draw (per the State Election Commission)</p>
<p id="sc-3"><sup>3</sup> precincts</p>
<p id="sc-4"><sup>4</sup> early-voting centers</p>
<p id="sc-5"><sup>5</sup> wards</p>
<p id="sc-6"><sup>6</sup> hand count 1 vote below the tape; one ballot unaccounted for</p>
<p id="sc-7"><sup>7</sup> hand count 1 vote below the tape; a jammed ballot may have been counted twice</p>
</div>

Sources: <https://scvotes.gov/wp-content/uploads/2026/11/EVCsPctsContests-1.pdf>

## Tennessee

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Governor | Williamson County | top contest<sup><a href="#tn-1">1</a></sup> |  |  |  (3,168 ballots) | no variance |

</div>

<div class="table-notes">
<p id="tn-1"><sup>1</sup> top contest (by statute)</p>
</div>

Sources: <https://www.williamsoncounty-tn.gov/DocumentCenter/View/29776/TabulationAuditDocsNov2026>

## Texas

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Risk limit | Measured risk | Outcome |
|---|---|---|---|---|---|---|---|---|
| U.S. Senator | statewide | targeted | 1,205,314 | 11.2% | 1,200 ballots | 10% | 0.48% | risk limit met<sup><a href="#tx-1">1</a></sup> |
| U.S. Senate; Chief Justice, Supreme Court; one local race per county | each county using electronic equipment | targeted<sup><a href="#tx-2">2</a></sup> |  |  |  |  |  | partly found<sup><a href="#tx-3">3</a></sup> |
| U.S. Senator | Dallas County | chosen by the Secretary of State | 1,205,314 | 11.2% | 16 voting sites and mail precincts (24,102 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Dallas County | chosen by the Secretary of State | 483,164 | 5.0% | 16 voting sites and mail precincts (24,102 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Dallas County Judge | Dallas County | chosen by the county | 309,165 | 40.3% | 16 voting sites and mail precincts (24,102 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Travis County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts (32,920 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Travis County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts (32,920 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Representative, District 11 | Travis County | chosen by the county | 44,315 | 18.9% | 9 voting sites and mail precincts (476 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Walker County | chosen by the Secretary of State | 1,205,314 | 11.2% | 7 voting sites and mail precincts (17,502 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Walker County | chosen by the Secretary of State | 483,164 | 5.0% | 7 voting sites and mail precincts (17,502 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| State Representative, District 12 | Walker County | chosen by the county | 29,469 | 40.5% | 7 voting sites and mail precincts (17,502 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Concho County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts |  |  | matched<sup><a href="#tx-5">5</a></sup> |
| Chief Justice, Supreme Court | Concho County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Representative, District 11 | Concho County | chosen by the county | 44,315 | 18.9% | 9 voting sites and mail precincts |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Bexar County | chosen by the Secretary of State | 1,205,314 | 11.2% | 13 voting sites and mail precincts (26,435 ballots) |  |  | 6 lines differ, by at most 8 votes |
| Chief Justice, Supreme Court | Bexar County | chosen by the Secretary of State | 483,164 | 5.0% | 13 voting sites and mail precincts (26,435 ballots) |  |  | 5 lines differ, by at most 6 votes |
| Bexar Appraisal District Director, Place 1 | Bexar County | chosen by the county | 106,414 | 28.2% | 13 voting sites and mail precincts |  |  | 5 lines differ, by at most 6 votes for a candidate and 33 undervotes |
| U.S. Senator | Brazos County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts (28,613 ballots) |  |  | one vote fewer by hand<sup><a href="#tx-6">6</a></sup> |
| Chief Justice, Supreme Court | Brazos County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts (28,613 ballots) |  |  | one vote fewer by hand<sup><a href="#tx-6">6</a></sup> |
| Brazos County Commissioner, Precinct 4 | Brazos County | chosen by the county | 4,225 | 31.6% | 9 voting sites and mail precincts |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Denton County | chosen by the Secretary of State | 1,205,314 | 11.2% | voting sites and mail precincts (20,223 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Denton County | chosen by the Secretary of State | 483,164 | 5.0% | voting sites and mail precincts (20,223 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Denton County Judge | Denton County | chosen by the county | 5,647 | 1.5% | voting sites and mail precincts (20,223 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | El Paso County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts (17,826 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | El Paso County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts (17,826 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| El Paso County Judge | El Paso County | chosen by the county | 80,673 | 37.8% | 9 voting sites and mail precincts (17,826 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Harris County | chosen by the Secretary of State | 1,205,314 | 11.2% | 23 voting sites and mail precincts (35,766 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Harris County | chosen by the Secretary of State | 483,164 | 5.0% | 23 voting sites and mail precincts (35,766 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Railroad Commissioner | Harris County | chosen by the county | 683,530 | 7.0% | 23 voting sites and mail precincts (35,766 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Hays County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts (29,286 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Hays County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts (29,286 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Hays County Criminal District Attorney | Hays County | chosen by the county | 29,109 | 27.4% | 9 voting sites and mail precincts (29,286 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Johnson County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts (14,245 ballots) |  |  | 17 lines differ, by at most 7 |
| Chief Justice, Supreme Court | Johnson County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts (14,245 ballots) |  |  | 12 lines differ, by at most 9 votes |
| Commissioner of Agriculture | Johnson County | chosen by the county | 457,641 | 4.7% | 9 voting sites and mail precincts (14,245 ballots) |  |  | 12 lines differ, by at most 3 votes |
| U.S. Senator | Kendall County | chosen by the Secretary of State | 1,205,314 | 11.2% | 7 voting sites and mail precincts (20,760 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Kendall County | chosen by the Secretary of State | 483,164 | 5.0% | 7 voting sites and mail precincts (20,760 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Kendall County Justice of the Peace, Precinct 1 | Kendall County | chosen by the county | 2,535 | 44.8% | 7 voting sites and mail precincts |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Lubbock County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts (7,778 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Lubbock County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts (7,778 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Lubbock Central Appraisal District Director, Place 1 | Lubbock County | chosen by the county | 14,349 | 19.2% | 9 voting sites and mail precincts (7,778 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Montgomery County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts (64,025 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Montgomery County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts (64,025 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Montgomery County Judge | Montgomery County | chosen by the county | 78,539 | 30.9% | 9 voting sites and mail precincts (64,025 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Tarrant County | chosen by the Secretary of State | 1,205,314 | 11.2% | 12 voting sites and mail precincts (34,092 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| Chief Justice, Supreme Court | Tarrant County | chosen by the Secretary of State | 483,164 | 5.0% | 12 voting sites and mail precincts (34,092 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| White Settlement City Council, Place 1 | Tarrant County | chosen by the county |  |  | 12 voting sites and mail precincts (18 ballots) |  |  | matched<sup><a href="#tx-4">4</a></sup> |
| U.S. Senator | Williamson County | chosen by the Secretary of State | 1,205,314 | 11.2% | 9 voting sites and mail precincts (31,289 ballots) |  |  | 9 lines differ, by 1 or 2 votes except 33 by machine and 23 by hand in mail precinct 180 |
| Chief Justice, Supreme Court | Williamson County | chosen by the Secretary of State | 483,164 | 5.0% | 9 voting sites and mail precincts (31,289 ballots) |  |  | 4 lines differ, by 1 or 2 votes |
| U.S. Representative, District 11 | Williamson County | chosen by the county | 44,315 | 18.9% | 9 voting sites and mail precincts |  |  | matched<sup><a href="#tx-4">4</a></sup> |

</div>

<div class="table-notes">
<p id="tx-1"><sup>1</sup> risk limit met; 7 sampled ballots not found, counted for the loser</p>
<p id="tx-2"><sup>2</sup> targeted (statewide races by the Secretary of State; local race by each county)</p>
<p id="tx-3"><sup>3</sup> partly found (sixteen counties)</p>
<p id="tx-4"><sup>4</sup> hand count matched the machine count</p>
<p id="tx-5"><sup>5</sup> matched except one line, apparently a typing error (44 machine, 4 hand)</p>
<p id="tx-6"><sup>6</sup> one vote fewer by hand; county reports one missing ballot</p>
</div>

Sources: <https://36-156-343districtcourts.org/upload/page/6111/2026/HANDCOUNT.pdf>, <https://assets01.aws.connect.clarityelections.com/Assets/Connect/RootPublish/denton-tx.connect.clarityelections.com/ElectionResults/2026/1126/November_3_2026__Summary_and_Certification_of_PEHCA_Results.pdf>, <https://content.govdelivery.com/attachments/TXSOS/2026/11/20/file_attachments/3866638/audit-report-Texas-November-3-2026-General-Election-2026-11-20T1544Z.xlsx>, <https://elections.bexar.gov/DocumentCenter/View/2173/November-3-2026-Post-Election-Summary-and-Certification-Results-PDF>, <https://elections.brazoscountytx.gov/wp-content/uploads/2026/11/PEHCA-certification-Nov2026.pdf>, <https://elections.mctx.org/results/2026_November_Post-Election_Hand_Count_Audit_Results.pdf>, <https://ep-county-elections-production.s3.amazonaws.com/documents/files/000/007/006/original/hand_count_cert_el_paso.pdf>, <https://votelubbock.gov/wp-content/uploads/Post-Election-Hand-Count-Audit-Certification-Lubbock-signed.pdf>, <https://votetravis.gov/wp-content/uploads/G26-Summary-Certification-of-PEHCA-Results.pdf>, <https://www.co.walker.tx.us/egov/documents/1796658485_60435.pdf>, <https://www.dallascountyvotes.org/wp-content/uploads/2026/12/Certification-of-Hand-Count-Dallas.pdf>, <https://www.harrisvotes.com/Portals/harrisvotes/Documents/Election-Reports/2026/Harris%20County%201126%20-%2014-11%20form%20-%20Summary%20and%20Results.pdf>, <https://www.hayscountytx.gov/DocumentCenter/View/5652/PEHCA-Summary-and-Certification-20261103-General>, <https://www.johnsoncountytx.org/home/showpublisheddocument/21850/639329239573000000>, <https://www.kendallcountytx.gov/DocumentCenter/View/4126>, <https://www.sos.state.tx.us/about/newsreleases/2026/111626.shtml>, <https://www.tarrantcountytx.gov/content/dam/main/elections/2026/1126/audit/SOS_PEHCA_Results.pdf>, <https://www.wilcotx.gov/DocumentCenter/View/23066/November-3-2026-PECHA-Summary-and-Certification-14-11f>

## Vermont

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| every contest on the ballot in the towns audited | 7 towns (Jericho, Johnson, Milton, Rochester, Tinmouth, Waterford, Weathersfield) | random selection of towns by the Secretary of State |  |  | 7 towns | mostly write-in differences<sup><a href="#vt-1">1</a></sup> |

</div>

<div class="table-notes">
<p id="vt-1"><sup>1</sup> mostly write-in differences; larger unexplained ones in Weathersfield, Waterford and Rochester</p>
</div>

Sources: <https://sos.vermont.gov/elections/election-info-resources/elections-results-data>

## Virginia

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Congressional District 3 | Chesapeake, Hampton, Newport News, Norfolk, Portsmouth | random draw<sup><a href="#va-1">1</a></sup> |  |  |  | pending<sup><a href="#va-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="va-1"><sup>1</sup> random draw (by lot, State Board of Elections, Nov 16)</p>
<p id="va-2"><sup>2</sup> pending (audit Nov 19; no result posted as of Dec 11; seed 75028332100883798115)</p>
</div>

Sources: <https://www.elections.virginia.gov/resultsreports/election-security/rla>

## Washington

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| Supreme Court Justice Position 7 | statewide (all 39 counties) | random draw<sup><a href="#wa-1">1</a></sup> |  |  |  | pending<sup><a href="#wa-2">2</a></sup> |
| Congressional District 1 U.S. Representative | King, Snohomish | random draw<sup><a href="#wa-3">3</a></sup> |  |  |  | pending<sup><a href="#wa-2">2</a></sup> |
| Kitsap County Prosecuting Attorney | Kitsap | random draw<sup><a href="#wa-4">4</a></sup> |  |  |  | pending<sup><a href="#wa-2">2</a></sup> |
| Legislative District 6 State Representative Pos. 2 | Spokane | random draw<sup><a href="#wa-4">4</a></sup> |  |  |  | pending<sup><a href="#wa-2">2</a></sup> |
| Thurston County Sheriff | Thurston | random draw<sup><a href="#wa-4">4</a></sup> |  |  |  | pending<sup><a href="#wa-2">2</a></sup> |
| City of Bellingham Proposition 2026-06 | Whatcom | random draw<sup><a href="#wa-4">4</a></sup> |  |  |  | pending<sup><a href="#wa-2">2</a></sup> |

</div>

<div class="table-notes">
<p id="wa-1"><sup>1</sup> random draw (by lot from 3 initiatives and 5 Supreme Court positions, Nov 6)</p>
<p id="wa-2"><sup>2</sup> pending (audits Nov 19; no results on hand)</p>
<p id="wa-3"><sup>3</sup> random draw (by lot from congressional districts except the 5th, Nov 6)</p>
<p id="wa-4"><sup>4</sup> random draw (by lot from the county's contests, Nov 6)</p>
</div>

Sources: <https://www.sos.wa.gov/elections/data-research/election-technology/post-election-audits>

## Wisconsin

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| the Commission's four contests (Governor, Attorney General, State Senator or Sheriff, Assembly), in its wards | City of Madison | random draw<sup><a href="#wi-1">1</a></sup> |  |  | 3 wards | not found |
| Governor and Lieutenant Governor | statewide (375 reporting units in 72 counties) | random draw of reporting units<sup><a href="#wi-2">2</a></sup> | 213,191 | 8.0% | 375 reporting units | pending (no results posted) |
| Attorney General | statewide (375 reporting units in 72 counties) | random draw of reporting units<sup><a href="#wi-2">2</a></sup> | 246,914 | 9.3% | 375 reporting units | pending (no results posted) |
| State Senator (Sheriff where no Senate race) | statewide (375 reporting units in 72 counties) | random draw of reporting units<sup><a href="#wi-2">2</a></sup> |  |  | 375 reporting units | pending (no results posted) |
| Representative to the Assembly | statewide (375 reporting units in 72 counties) | random draw of reporting units<sup><a href="#wi-2">2</a></sup> |  |  | 375 reporting units | pending (no results posted) |
| Governor and Lieutenant Governor | Washington County | all ballots<sup><a href="#wi-3">3</a></sup> | 213,191 | 8.0% | 71,166 ballots (71,166 ballots) | matched<sup><a href="#wi-4">4</a></sup> |
| Attorney General | Washington County | all ballots<sup><a href="#wi-3">3</a></sup> | 246,914 | 9.3% | 71,166 ballots (71,166 ballots) | matched<sup><a href="#wi-4">4</a></sup> |

</div>

<div class="table-notes">
<p id="wi-1"><sup>1</sup> random draw (by the Wisconsin Elections Commission)</p>
<p id="wi-2"><sup>2</sup> random draw of reporting units (10% statewide, by Commission staff, Nov 4)</p>
<p id="wi-3"><sup>3</sup> all ballots (voluntary county audit)</p>
<p id="wi-4"><sup>4</sup> hand count matched the machine results with no differences, per the county</p>
</div>

Sources: <https://elections.wi.gov/2026-audit>, <https://www.cityofmadison.com/city-hall/committees/meeting-schedule/documents/agendas/Public%20Notice_1.pdf>, <https://www.wisconsinrightnow.com/ashley-reichert-hand-count-audit-zero-variance/>

## Wyoming

<div class="table-scroll contests" markdown="1">

| Contest | Where | How chosen | Margin (votes) | Diluted margin | Sample | Outcome |
|---|---|---|---|---|---|---|
| U.S. Senator | Big Horn County | assigned by the Secretary of State (federal and statewide); every legislative contest |  |  | 2 precincts (258 ballots) | confirmed<sup><a href="#wy-1">1</a></sup> |
| State Treasurer | Big Horn County | assigned by the Secretary of State (federal and statewide); every legislative contest |  |  | 2 precincts (258 ballots) | confirmed<sup><a href="#wy-1">1</a></sup> |
| State Senate District 19 | Big Horn County | assigned by the Secretary of State (federal and statewide); every legislative contest |  |  | 2 precincts (258 ballots) | confirmed<sup><a href="#wy-1">1</a></sup> |
| State House District 26 | Big Horn County | assigned by the Secretary of State (federal and statewide); every legislative contest |  |  | 2 precincts (258 ballots) | confirmed<sup><a href="#wy-1">1</a></sup> |
| U.S. Representative | Park County | assigned by the Secretary of State (federal and statewide); every legislative contest |  |  | 2 polling places (691 ballots) | confirmed<sup><a href="#wy-2">2</a></sup> |
| Governor | Park County | assigned by the Secretary of State (federal and statewide); every legislative contest |  |  | 2 polling places (691 ballots) | confirmed<sup><a href="#wy-2">2</a></sup> |
| State House District 24 | Park County | assigned by the Secretary of State (federal and statewide); every legislative contest |  |  | 2 polling places (691 ballots) | confirmed<sup><a href="#wy-2">2</a></sup> |
| contests assigned per county (not published) | all 23 counties | assigned by the Secretary of State |  |  |  | all 23 counties confirmed the machine counts<sup><a href="#wy-3">3</a></sup> |

</div>

<div class="table-notes">
<p id="wy-1"><sup>1</sup> confirmed (county certification)</p>
<p id="wy-2"><sup>2</sup> confirmed (county results form)</p>
<p id="wy-3"><sup>3</sup> all 23 counties confirmed the machine counts; Campbell found 10 discrepancies traced to the hand-count board (WPR)</p>
</div>

Sources: <https://parkcounty-wy.gov/wp-content/uploads/2026/11/General-2026-Hand-County-Audit-Results.pdf>, <https://www.bighorncountywy.gov/images/Big_Horn_County_General_Election_Hand_County_Audit_Certification.pdf>, <https://www.wyomingpublicmedia.org/politics-government/2026-11-30/23-counties-confirm-machine-tabulator-accuracy-after-hand-count-audit>

## Data and sources

The data and documents behind this page, in the site's public repository:

- The table: [`data/audited-contests.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests.csv)), built by `scripts/audited_contests.py` from the states' audit reports
- Transcribed: [`data/audited-contests-manual.csv`](https://github.com/nealmcb/audit-results/blob/main/data/audited-contests-manual.csv) ([history](https://github.com/nealmcb/audit-results/commits/main/data/audited-contests-manual.csv)), contests read from reports and news that aren't machine-readable, transcribed with AI assistance (by reading the documents, sometimes their page images) and checked against them where noted
- Official documents: [`evidence/`](https://github.com/nealmcb/audit-results/tree/main/evidence/) ([history](https://github.com/nealmcb/audit-results/commits/main/evidence)), the audit reports themselves, by state
