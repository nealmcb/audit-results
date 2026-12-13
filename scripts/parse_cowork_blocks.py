#!/usr/bin/env python3
"""Split a Cowork (or Grok/Gemini) reply in our delimited block format into one file per block.

Purpose (2026-11-10): our prompts ask other agents to answer in blocks of the form
    =====BEGIN SLUG===== ... fields ... =====END SLUG=====
This writes each block to OUT_DIR/<SLUG>.txt and prints a one-line summary per block (slug,
STATUS, and the DATES lines), so results can be filed and folded into the calendar.

Usage:
    python3 -I scripts/parse_cowork_blocks.py INPUT.txt OUT_DIR
"""
import pathlib
import re
import sys


def blocks(text):
    # agents don't always copy the delimiter exactly (Gemini has used === and even a single =
    # for =====), so accept one or more
    for m in re.finditer(r"(?m)^=+BEGIN (\S+?)=+\n(.*?)\n=+END \1=+", text, re.S):
        yield m.group(1), m.group(2)


def field(body, name):
    m = re.search(rf"(?m)^{name}:\s*(.*?)(?=^\w[\w_]*:|\Z)", body, re.S)
    return m.group(1).strip() if m else ""


def main(inp, out):
    out_p = pathlib.Path(out)
    out_p.mkdir(parents=True, exist_ok=True)
    n = 0
    for slug, body in blocks(pathlib.Path(inp).read_text(errors="replace")):
        (out_p / f"{slug}.txt").write_text(body + "\n")
        n += 1
        status = field(body, "STATUS").splitlines()[0][:90] if field(body, "STATUS") else ""
        dates = [d for d in field(body, "DATES").splitlines() if d.strip() and d.strip() != "none"]
        print(f"{slug}: {status}")
        for d in dates[:6]:
            print(f"    {d[:150]}")
    print(f"{n} blocks written to {out_p}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
