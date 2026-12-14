#!/usr/bin/env python3
"""Sort the rows of a calendar table in calendar-source.md by date, in place.

Written 2026-12-13: rows added during update sweeps were being inserted near related rows, which
left the "Full calendar" table out of date order (e.g. a Dec 9 row before a Dec 8 one). This sorts
the body rows of one table, found by its section heading, by the first "Nov N", "Dec N" or "Jan N"
in the date cell. Leading words like "by", "from" or a weekday are ignored; ranges sort by their
start. The sort is stable, so rows with the same date keep their order. Rows with no parseable
date go last.

Usage:
  scripts/sort_calendar.py [--section "## Full calendar"] [--check] [FILE]

--check reports whether the table is already sorted and changes nothing (exit status 1 if not).

Library use: date_key(cell) -> sortable tuple; sort_table(lines, heading) -> (lines, changed).
"""
import re
import sys

MONTHS = {"Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12, "Jan": 13}  # Jan is the following year


def date_key(cell):
    m = re.search(r"\b(Sep|Oct|Nov|Dec|Jan)\w*\.? (\d{1,2})\b", cell)
    return (MONTHS[m.group(1)], int(m.group(2))) if m else (99, 99)


def sort_table(lines, heading):
    start = next(i for i, l in enumerate(lines) if l.startswith(heading))
    i = start + 1
    while i < len(lines) and not lines[i].startswith("|"):
        i += 1
    body_start = i + 2  # skip the header row and the |---| separator
    j = body_start
    while j < len(lines) and lines[j].startswith("|"):
        j += 1
    body = lines[body_start:j]
    key = lambda row: date_key(row.split("|")[1])
    new = sorted(body, key=key)
    return lines[:body_start] + new + lines[j:], new != body


def main(argv):
    heading, check, path = "## Full calendar", False, "calendar-source.md"
    args = list(argv)
    while args:
        a = args.pop(0)
        if a == "--section":
            heading = args.pop(0)
        elif a == "--check":
            check = True
        else:
            path = a
    lines = open(path, encoding="utf-8").read().split("\n")
    new, changed = sort_table(lines, heading)
    if check:
        print("out of order" if changed else "sorted")
        return 1 if changed else 0
    if changed:
        open(path, "w", encoding="utf-8").write("\n".join(new))
    print("sorted" if changed else "already sorted")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
