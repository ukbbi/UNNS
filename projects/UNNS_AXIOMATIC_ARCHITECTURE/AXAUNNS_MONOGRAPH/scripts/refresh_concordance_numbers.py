#!/usr/bin/env python3
"""Refresh the manuscript numbers of stage4/MANUSCRIPT_CONCORDANCE.csv from the compiled book.

Supporting record.  Reads MONOGRAPH.aux (produced by a compile of the manuscript) and rewrites the column
manuscript_number from the label of each row; rows are sorted by number.  Every label of the concordance must
occur in the auxiliary file.  Numbers arise from positions in the book; the labels do not change.

Usage:  python3 -B scripts/refresh_concordance_numbers.py
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
CONC = os.path.join(WS, "stage4", "MANUSCRIPT_CONCORDANCE.csv")
AUX = os.path.join(WS, "MONOGRAPH.aux")


def main():
    if not os.path.exists(AUX):
        print("MONOGRAPH.aux not found: compile the manuscript first")
        return 1
    aux = open(AUX, encoding="utf-8").read()
    num = {}
    for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux):
        num[m.group(1)] = m.group(2)
    rows = list(csv.DictReader(open(CONC, encoding="utf-8")))
    missing = [r["label"] for r in rows if r["label"] not in num]
    if missing:
        print("labels missing from the auxiliary file:", missing)
        return 1
    for r in rows:
        r["manuscript_number"] = num[r["label"]]
    rows.sort(key=lambda r: tuple(int(t) for t in r["manuscript_number"].split(".")))
    with open(CONC, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["manuscript_number", "label", "register_identifiers", "content"], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("concordance: %d rows refreshed" % len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
