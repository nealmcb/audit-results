#!/usr/bin/env python3
"""Reproduce an Arlo ballot-level sample (ballot polling or ballot comparison) from a ballot
manifest and the random seed, and compare it with the ballots actually audited.

Written 2026-12-13 to check Rhode Island's Westerly Town Council ballot-polling audit (Nov 23-24,
2026) against our transcription of its tally sheets, using the seed read from the Nov 20 dice-roll
video. It follows Arlo's own code (votingworks/arlo, server/api/shared.py compute_sample_ballots and
server/audit_math/sampler.py draw_sample): every ballot is keyed by
((jurisdiction name, tabulator, batch name), ballot position), with positions 1..N for a batch of
N ballots, and drawn with Ron Rivest's consistent_sampler (pip install consistent_sampler), with
replacement, 18-digit tickets, taking the first `size` tickets.

Things that must match Arlo's setup exactly, and that we may have to guess: the jurisdiction name
as entered in Arlo, the tabulator and batch-name strings as in the uploaded manifest, and the seed
string. Card-style-data audits (SUPERSIMPLE_CARD_STYLE_DATA) sample differently and aren't handled.

Usage:
  arlo_ballot_sample.py MANIFEST.csv SEED --jurisdiction NAME --size N [--audited AUDITED.csv]

MANIFEST.csv needs columns "Batch Name", "Number of Ballots" and (optionally) "Tabulator".
AUDITED.csv needs columns batch_name and ballot (the ballot position); one row per draw.

Library use: draw(manifest_rows, seed, jurisdiction, size) -> [(ticket, batch_name, position)].
"""
import argparse
import collections
import csv
import re
import sys

import consistent_sampler


def read_manifest(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if r.get("Batch Name")]


def draw(manifest_rows, seed, jurisdiction, size):
    ballots = [
        ((jurisdiction, (r.get("Tabulator") or None), r["Batch Name"]), pos)
        for r in manifest_rows
        for pos in range(1, int(r["Number of Ballots"]) + 1)
    ]
    out = consistent_sampler.sampler(ballots, seed=str(seed), take=size, with_replacement=True,
                                      output="tuple", digits=18)
    return [(ticket, key[2], pos) for ticket, (key, pos), _ in out]


def norm(name):
    return re.sub(r"\s*-\s*", " - ", name.strip())


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("manifest")
    ap.add_argument("seed")
    ap.add_argument("--jurisdiction", required=True)
    ap.add_argument("--size", type=int, required=True)
    ap.add_argument("--audited")
    a = ap.parse_args(argv)
    sample = draw(read_manifest(a.manifest), a.seed, a.jurisdiction, a.size)
    drawn = collections.Counter((norm(b), p) for _, b, p in sample)
    if not a.audited:
        for t, b, p in sample:
            print(t, b, p, sep="\t")
        return 0
    with open(a.audited, newline="", encoding="utf-8") as f:
        audited = collections.Counter((norm(r["batch_name"]), int(r["ballot"]))
                                      for r in csv.DictReader(f) if r.get("ballot", "").strip().isdigit())
    both = sum((drawn & audited).values())
    print(f"drawn {sum(drawn.values())} (distinct {len(drawn)}), audited {sum(audited.values())} "
          f"(distinct {len(audited)}), in both {both}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
