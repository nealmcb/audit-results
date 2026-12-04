#!/usr/bin/env python3
"""Estimate the initial sample size of a ballot-comparison risk-limiting audit.

Purpose (2026-11-13): states such as Washington run ballot-comparison RLAs in Arlo but don't publish
the expected sample sizes ahead of the audit. This gives the standard estimate, so observers know
roughly how many ballots to expect: with no discrepancies, the Kaplan-Markov bound with error
inflation gamma reaches risk limit alpha after

    n = ceil(-2 * gamma * ln(alpha) / mu)

ballots, where mu is the diluted margin: (winner's votes - runner-up's votes) / ballots cast in the
audit's jurisdiction (all ballot cards there, not just those voting in the contest). Arlo and
ColoradoRLA use gamma = 1.03905. Discrepancies, multi-card ballots and Arlo's own rounding or
round-size choices make real samples larger; treat this as a floor.

It also has the measured risk of a ballot-comparison audit (kaplan_markov_risk, added 2026-12-04 to
show the risk Colorado's audits reached, from ColoradoRLA's discrepancy counts) and the chance that
a BRAVO ballot-polling round of a given size stops, if the reported results are right
(bravo_stop_probability, added 2026-12-04 to judge Texas's 1,200-ballot first round).

Usage:
    python3 -I scripts/rla_sample_size.py --margin 764087 --ballots 3000000 --risk-limit 0.05
    python3 -I scripts/rla_sample_size.py bravo --winner 5469631 --loser 4264317 --ballots 10722383 --n 1200 --risk-limit 0.1
"""
import argparse
import math
import sys

GAMMA = 1.03905


def initial_sample_size(margin, ballots, risk_limit, gamma=GAMMA):
    """Ballots needed if none of them shows a discrepancy."""
    if margin <= 0:
        raise ValueError("margin must be positive")
    mu = margin / ballots
    return math.ceil(-2 * gamma * math.log(risk_limit) / mu), mu


def kaplan_markov_risk(margin, ballots, n, o1=0, o2=0, u1=0, u2=0, gamma=GAMMA):
    """Measured risk of a ballot-comparison audit after n ballots with the given one- and two-vote
    overstatements (o1, o2) and understatements (u1, u2), as ColoradoRLA computes it."""
    mu = margin / ballots
    risk = (1 - mu / (2 * gamma)) ** n
    risk /= (1 - 1 / (2 * gamma)) ** o1 * (1 - 1 / gamma) ** o2
    risk /= (1 + 1 / (2 * gamma)) ** u1 * (1 + 1 / gamma) ** u2
    return min(risk, 1.0)


def bravo_stop_probability(winner, loser, ballots, n, risk_limit):
    """Chance that a BRAVO test of the winner against the loser stops within one round of n
    ballots drawn with replacement, if the reported totals are exactly right.

    Each ballot shows the winner (probability winner/ballots), the loser, or neither; BRAVO
    multiplies its test statistic by 2s for a winner ballot and 2(1-s) for a loser ballot, where
    s = winner / (winner + loser), and stops once the statistic reaches 1/risk_limit. Arlo checks
    the statistic only at the end of the round, so this is the chance the full round passes.
    """
    pw, pl = winner / ballots, loser / ballots
    s = winner / (winner + loser)
    a, b, target = math.log(2 * s), math.log(2 * (1 - s)), math.log(1 / risk_limit)
    lgn = math.lgamma(n + 1)
    total = 0.0
    for w in range(n + 1):
        lw = lgn - math.lgamma(w + 1) + w * math.log(pw)
        for l in range(n - w + 1):
            if w * a + l * b < target:
                continue
            o = n - w - l
            total += math.exp(lw - math.lgamma(l + 1) - math.lgamma(o + 1) + l * math.log(pl)
                              + (o * math.log(1 - pw - pl) if o else 0.0))
    return total


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "bravo":
        ap = argparse.ArgumentParser(description="chance a BRAVO round of n ballots stops")
        ap.add_argument("bravo")
        for f in ("--winner", "--loser", "--ballots", "--n"):
            ap.add_argument(f, type=int, required=True)
        ap.add_argument("--risk-limit", type=float, default=0.1)
        a = ap.parse_args()
        p = bravo_stop_probability(a.winner, a.loser, a.ballots, a.n, a.risk_limit)
        print(f"{a.n} ballots: {p:.1%} chance of meeting a {a.risk_limit:.0%} risk limit in this round")
        return
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--margin", type=int, required=True, help="winner's votes minus runner-up's")
    ap.add_argument("--ballots", type=int, required=True, help="ballots cast in the audit's jurisdiction")
    ap.add_argument("--risk-limit", type=float, default=0.05)
    ap.add_argument("--gamma", type=float, default=GAMMA)
    a = ap.parse_args()
    n, mu = initial_sample_size(a.margin, a.ballots, a.risk_limit, a.gamma)
    print(f"diluted margin {mu:.4f}: about {n} ballots at a {a.risk_limit:.0%} risk limit, with no discrepancies")


if __name__ == "__main__":
    main()
