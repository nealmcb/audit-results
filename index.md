---
layout: home
title: Audit Results 2026
---

# Post-election audits of the November 3, 2026 general election

**A provisional proposal, started 2026-11-10.** Many dates are computed from statute and not
yet confirmed, and errors are likely. See the
[README](https://github.com/nealmcb/audit-results#readme) for what this is, who it is for and
how to help.

This site tracks the audits that states run after the November 3, 2026 US general election: when
they happen, what each state published before its random selection, the audit data as it
appears, and what still needs doing by people who can make a phone call, file a records request
or watch an audit in person.

The aim comes from Philip Stark and David Wagner's
[Evidence-Based Elections](https://www.stat.berkeley.edu/~stark/Preprints/evidenceVote12.pdf)
(2012): an election should produce convincing evidence that its reported outcome is right, rather
than asking the public to trust its officials and equipment. That takes a burden off election
officials too: they needn't be trusted, or perfect, when the evidence speaks for itself. Audits are
where much of that evidence is made. This site gathers and preserves it, so anyone can see it and
check it.

- **[Calendar](calendar.md)**: audit dates for all 50 states and DC, each marked official,
  computed from statute, news, precedent or unverified, with its source.
- **[States](states/index.md)**: one page per state, with its dates and the pages we watch.
- **[Audited contests](contests.md)**: every audited contest we know of, with its margin and
  sample size, from the states' audit reports.
- **[Captures](captures.md)**: timestamped, hashed copies of state audit pages, taken every 30
  minutes, so anyone can see what was public before each random draw.
- **[What the audits found, so far](summary.md)**: highlights and what would make audits more
  checkable.
- **[Risk-limiting audit methods](methods.md)**: how each state's RLA worked, and what was public
  before its random seed was drawn.
- **[Pages that turn away automatic capture](access.md)**: the state and county sites whose
  security services refuse our capture script, why, and how people can help save those pages.
- **[News](news.md)**: articles and official posts about the 2026 audits, tagged by state.
- **[Help wanted](help-wanted.md)**: confirmations, records requests and observations that need
  a person.

## Why capture before the draw?

A risk-limiting audit compares a random sample of paper ballots with the machine count. Its
evidence is strongest when the ballot manifests, the vote records it checks against and the list
of audited contests are fixed in public before the random seed is drawn. Then nobody can adjust
them after learning which ballots will be checked. Few states publish these in advance. Some,
like Georgia, post cryptographic hashes after the draw but before the hand count. These captures
record what each state had published, and when.

## Related work

- [auditAnation](https://auditanation.org/): Tom Ryan's comparison of the 2024 audits in all
  50 states and DC, the inspiration for this site.
- [VoteWell.net election audits](https://docs.google.com/document/d/1so60R0ML3qdfJvX0JwQo72MOxNXa8rs6oQ8QlHIdYkY/edit):
  a state-by-state directory of past audit reports, with a map of audit rules, audit costs, and a
  collection of 2020 audit data.
- [Verified Voting audit law database](https://verifiedvoting.org/auditlaw/).
- [Citizen Election Verification](https://sites.google.com/view/auditenhancement): how
  citizen verifiers in Colorado obtain and timestamp the audit's evidence before the random draw
  and check the audit as it happens. A model of what can be achieved.
- [Reviews of Georgia's Arlo audits](https://nealmcb.github.io/rla-review-arlo/): hash
  commitments, sample reproduction and discrepancy analysis.
