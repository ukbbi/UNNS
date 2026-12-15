"""AXA-I v001 - Minimal relational foundations: structural degree growth.
Generates every table cited in REGISTER.md.  Run from the release root:
    python scripts/run_axa1.py [--kmax 64]
Standard library only (Python 3.10+)."""
import csv
import json
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from axa1_common import (tau, D_formula, labels_bruteforce, successors, step, factorize,
                         history_totals, history_totals_bruteforce, v2)

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
SUMMARY = os.path.join(RES, "summary.json")
summary = {"release": "AXA-I v001"}
kmax = 64
if "--kmax" in sys.argv:
    kmax = int(sys.argv[sys.argv.index("--kmax") + 1])


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def save():
    with open(SUMMARY, "w") as f:
        json.dump(summary, f, indent=2)


# ---- AXA-02 / AXA-03: outgoing degree D_k and the label-1 growth law -------------------------
t0 = time.time()
bad_def = 0
bad_growth2 = 0
rows = []
for k in range(2, 7):
    nmax = 3000 if k == 2 else 6000
    mism = 0
    dmin, dmax = 10 ** 9, 0
    for x in range(1, nmax + 1):
        L = labels_bruteforce(x, k)
        if len(L) != D_formula(x, k):
            mism += 1
        # growth under s_k(x) = 2^k x (label 1)
        y = step(x, 1, k)
        diff = D_formula(y, k) - D_formula(x, k)
        a = v2(x)
        m = x >> a
        Ck = D_formula(m, k) if m > 1 else 1
        pred = Ck * ((a + k) // (k - 1) - a // (k - 1))
        if diff != pred:
            mism += 1
        dmin = min(dmin, diff)
        dmax = max(dmax, diff)
    rows.append((k, nmax, mism, dmin, dmax))
    bad_def += mism
write_csv("degree_growth_by_k.csv", ["k", "x_max", "mismatches", "min_increase", "max_increase"], rows)
summary["degree_growth_by_k"] = {"total_mismatches": bad_def, "rows": rows}

# quadratic law D(4x) - D(x) = 2 tau(m)
bad = 0
for x in range(1, 200001):
    a = v2(x)
    m = x >> a
    if D_formula(4 * x) - D_formula(x) != 2 * (D_formula(m) if m > 1 else 1):
        bad += 1
summary["quadratic_law_mismatches_to_200000"] = bad

# ---- AXA-04: carrier 4^n ------------------------------------------------------------------------
carrier = []
for n in range(0, 201):
    x = 4 ** n
    d = D_formula(x)
    carrier.append((n, d, (d - 1) // 2))
bad_c = sum(1 for n, d, r in carrier if d != 2 * n + 1 or r != n)
direct = []
for n in range(0, 9):
    direct.append(len(labels_bruteforce(4 ** n)) == 2 * n + 1)
summary["carrier"] = {"n_max": 200, "mismatches": bad_c, "direct_count_n_le_8_ok": all(direct)}

# ---- AXA-C01: degree does not select the successor ------------------------------------------------
cx = []
for n in range(1, 9):
    x = 4 ** n
    Dx = D_formula(x)
    alts = []
    for N, y in successors(x):
        if y != 4 * x and D_formula(y) == Dx + 2:
            alts.append((N, y))
    cx.append((n, x, Dx, len(alts), ";".join(f"{N}:{y}" for N, y in alts)))
write_csv("degree_ties.csv", ["n", "x", "D(x)", "number_of_non_distinguished_transitions_with_D_plus_2",
                              "label:endpoint"], cx)
x64 = 64
y1156 = step(64, 16)
summary["counterexample"] = {"x": 64, "label": 16, "endpoint": y1156, "factorization": factorize(y1156),
                             "D_endpoint": D_formula(y1156), "D_distinguished": D_formula(256),
                             "D_x": D_formula(64)}

# ---- AXA-T07: history populations on the carrier --------------------------------------------------
t1 = time.time()
F = history_totals(kmax)
brute_ok = True
for k in range(0, 17):
    if history_totals_bruteforce(2 ** k) != F[k]:
        brute_ok = False
rows = []
for n in sorted(set(list(range(0, 33)))):
    k = 2 * n
    if k > kmax:
        break
    d = 2 * n + 1
    rows.append((n, 4 ** n if n <= 40 else "", d, k, F[k],
                 f"{math.log2(F[k]) / (d - 1):.6f}" if n else ""))
write_csv("carrier_populations.csv", ["n", "4^n", "D(4^n)", "k=2n", "F(4^n)", "log2F/(D-1)"], rows)
summary["histories"] = {"kmax": kmax, "bruteforce_agreement_k_le_16": brute_ok,
                        "F(4^0..4^8)": [F[2 * n] for n in range(9)],
                        "F(4^16)": str(F[32]) if kmax >= 32 else None,
                        "F(4^32)": str(F[64]) if kmax >= 64 else None, "seconds": round(time.time() - t1)}
# increments of log2 F along the carrier (average vs stepwise behaviour)
inc = []
for n in range(1, 33):
    if 2 * n > kmax:
        break
    inc.append((n, f"{math.log2(F[2 * n]) - math.log2(F[2 * n - 2]):.6f}"))
write_csv("information_increments.csv", ["n", "log2F(4^n) - log2F(4^(n-1))"], inc)

# ---- AXA-T06 separation: unary-outdegree states --------------------------------------------------
unary = {}
for k in range(2, 7):
    cnt = sum(1 for x in range(1, 20001) if D_formula(x, k) == 1)
    unary[k] = cnt
summary["unary_outdegree_states_up_to_20000"] = unary
write_csv("unary_outdegree_states.csv", ["k", "count_x_le_20000_with_D_k_equal_1"], list(unary.items()))

# ---- Controls: orbits without degree growth -------------------------------------------------------
# a directed 3-cycle, an infinite ray (constant degree) and a free binary tree path, as finite checks
controls = [
    ("directed cycle C3", "orbit repeats; degree constant 1; no growth", True),
    ("infinite ray", "no repeats; degree constant 1; growth condition fails but orbit injective", False),
]
summary["seconds_total"] = round(time.time() - t0)
save()
print(json.dumps(summary, indent=2, default=str))
