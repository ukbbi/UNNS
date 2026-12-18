#!/usr/bin/env python3
"""Mechanical checks behind stage3/ASSIGNMENT_REVIEW.md.  Reads THEOREM_CROSSWALK.csv and PROOF_DEPENDENCY_GRAPH.csv.
Usage: python3 scripts/build_assignment_review.py   (prints a report; exit 1 on a failed check)"""
import csv, os, sys
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); WS = os.path.dirname(HERE)
cw = list(csv.DictReader(open(os.path.join(WS, "THEOREM_CROSSWALK.csv"), encoding="utf-8")))
g = list(csv.DictReader(open(os.path.join(WS, "PROOF_DEPENDENCY_GRAPH.csv"), encoding="utf-8")))
C = {r["id"]: r for r in cw}
fail = []
ids = [r["id"] for r in cw]
if ids != ["T%02d" % i for i in range(1, 90)]: fail.append("identifier set is not T01..T89")
prim = Counter(int(r["primary_chapter"]) for r in cw)
print("primary chapter counts:", dict(sorted(prim.items())))
for r in cw:
    ch = int(r["primary_chapter"]); pt = int(r["part"])
    exp = 1 if ch <= 4 else 2 if ch <= 8 else 3 if ch <= 11 else 4 if ch <= 14 else 5
    if pt != exp: fail.append("part mismatch " + r["id"])
    sec = [int(x) for x in r["secondary_chapters"].split(";") if x]
    if ch in sec: fail.append("primary chapter repeated as secondary " + r["id"])
viol = []
for e in g:
    if e["to_kind"] == "theorem" and e["edge_class"] in ("logical_prerequisite", "inherited_result"):
        if int(C[e["to"]]["primary_chapter"]) > int(C[e["from"]]["primary_chapter"]):
            viol.append((e["from"], e["to"]))
print("logical prerequisites in a later chapter:", viol)
if viol: fail.append("chapter-order violations: %s" % viol)
# same-chapter order: within a chapter, prerequisite must not follow in release order unless flagged
against = [(e["from"], e["to"]) for e in g if e["edge_class"] in ("logical_prerequisite",) and e["to_kind"] == "theorem" and e["citation_kind"] == "forward_reference"]
print("logical prerequisites against numbering (reordering inside a chapter needed):", against)
# unreviewed textual edges that go to a later chapter (information only)
info = [(e["from"], e["to"]) for e in g if e["review_status"] == "unreviewed-textual" and e["citation_kind"] == "cites_earlier" and int(C[e["to"]]["primary_chapter"]) > int(C[e["from"]]["primary_chapter"])]
print("unreviewed textual citations pointing to a later chapter (information):", info)
sb = Counter(r["status_basis"] for r in cw)
print("status basis:", dict(sb))
t1_29 = [r for r in cw if int(r["id"][1:]) <= 29]
print("T01-T29 with a register status entry:", [r["id"] for r in t1_29 if r["register_status"]])
CH4 = "accepted with scope notes (Chapter 4 proof review; stage3/CH04_PROOF_REVIEW.md)"
for r in cw:
    expected = CH4 if 21 <= int(r["id"][1:]) <= 35 else "not recorded"
    if r["independent_proof_review"] not in (expected, "not recorded"):
        fail.append("unexpected proof-review decision for " + r["id"])
    if r["independent_proof_review"] != "not recorded" and expected == "not recorded":
        fail.append("an independent proof-review decision is recorded where none exists: " + r["id"])
print("independent_proof_review recorded for:", sum(r["independent_proof_review"] != "not recorded" for r in cw), "theorems")
print("FAIL" if fail else "OK", fail)
sys.exit(1 if fail else 0)
