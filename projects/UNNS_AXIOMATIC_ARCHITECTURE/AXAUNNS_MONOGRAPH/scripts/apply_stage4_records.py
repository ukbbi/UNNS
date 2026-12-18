#!/usr/bin/env python3
"""Apply the Stage 4 records to THEOREM_CROSSWALK.csv (idempotent).

The crosswalk is rebuilt from the frozen registers by build_tables.py.  This script then re-applies
  (1) the decision of the Chapter 4 proof review (stage3/CH04_PROOF_REVIEW.md) to the registered results T21 to T35, and
  (2) the manuscript labels and numbers of the written chapters, read from stage4/MANUSCRIPT_CONCORDANCE.csv.
The proof review and the structural verification stay in separate columns.
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
CW = os.path.join(WS, "THEOREM_CROSSWALK.csv")
CONC = os.path.join(WS, "stage4", "MANUSCRIPT_CONCORDANCE.csv")

CH4_RANGE = range(21, 36)
CH4_DECISION = "accepted with scope notes (Chapter 4 proof review; stage3/CH04_PROOF_REVIEW.md)"
NEW = ["manuscript_labels", "manuscript_numbers", "stage4_text_status", "stage4_structural_verification"]
TEXT_STATUS = "written; proof complete in the text (Chapters 1 to 17 and Appendices A to F, version 1.0)"
STRUCT = "exact finite checks passed (stage4/evidence/chapters_1_2_checks.json; stage4/evidence/chapters_3_4_checks.json; stage4/evidence/chapters_5_6_checks.json; stage4/evidence/chapters_7_8_checks.json; stage4/evidence/chapters_9_10_checks.json; stage4/evidence/chapter_11_checks.json; stage4/evidence/chapters_12_13_checks.json; stage4/evidence/chapters_14_15_checks.json; stage4/evidence/chapter_16_checks.json); not a proof review"


def main():
    rows = list(csv.DictReader(open(CW, encoding="utf-8")))
    fields = [f for f in rows[0].keys() if f not in NEW] + NEW
    by = {}
    for c in csv.DictReader(open(CONC, encoding="utf-8")):
        for t in re.findall(r"\bT\d{2}\b", c["register_identifiers"]):
            by.setdefault(t, []).append((c["label"], c["manuscript_number"]))
    for r in rows:
        for c in NEW:
            r[c] = ""
        pairs = by.get(r["id"])
        if pairs:
            r["manuscript_labels"] = " ".join(p[0] for p in pairs)
            r["manuscript_numbers"] = " ".join(p[1] for p in pairs)
            r["stage4_text_status"] = TEXT_STATUS
            r["stage4_structural_verification"] = STRUCT
        if int(r["id"][1:]) in CH4_RANGE:
            r["independent_proof_review"] = CH4_DECISION
    with open(CW, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print("crosswalk: %d results with manuscript numbers; Chapter 4 review recorded for %d results"
          % (sum(1 for r in rows if r["manuscript_labels"]), sum(1 for r in rows if r["independent_proof_review"] == CH4_DECISION)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
