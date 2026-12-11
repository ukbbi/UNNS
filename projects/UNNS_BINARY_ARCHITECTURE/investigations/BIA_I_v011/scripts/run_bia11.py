"""BIA-I v011 generator: exact carry-automaton state counts, reachability depth, minimality, the
nonregular synchronised nesting relation, finite-resolution automata, growing-alphabet content
suppression, the large-label budget and cross-entropy bound, and the composition profile of histories.
Standard library only.  Run from the release root:  python scripts/run_bia11.py"""
import csv
import json
import math
import os
import sys
import time
from collections import Counter
from fractions import Fraction
from math import log2

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia11_common import (ROOT, V8, ctx, split_label, steps, carry_reach, minimal_states, union_dfa,  # noqa
                          moore_size, depth_stats, pair_word, decode_word, nesting_labels, fundamental_pell, smooth,
                          stormer_lehmer, alphabet_bound, log2_binom, tail_zeta, cost)

RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
t0 = time.time()
S = {"release": "BIA-I v011"}


def say(m):
    print(f"{m} ({time.time() - t0:.0f}s)", flush=True)


def write(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---- BIA-81, BIA-83: exact state counts of the nesting step -----------------------------------------------------
rows = []
for d in list(range(2, 61)) + [64, 65]:
    a, t = split_label(d)
    A, Q = d - 1, t * t
    res_live, res_min = minimal_states(A, Q) if Q % 2 else (None, None)
    rel_live, rel_min = minimal_states(d - 1, d * d)
    assert res_live == A + Q - 1 and res_min == A + Q and rel_live == d * d + d - 2 and rel_min == d * d + d - 1
    rows.append([d, a, t, A, Q, res_live, res_min, t * t + d - 2, rel_live, rel_min, d * d + d - 2])
write("state_counts.csv", ["d", "a", "t (odd part)", "A=d-1", "Q=t^2", "residual machine: reachable states",
                           "residual machine: minimal complete DFA", "t^2+d-2", "relation d^2 y=(d-1)x: reachable states",
                           "relation: minimal complete DFA", "d^2+d-2"], rows)
say("state counts")

# ---- BIA-82: reachability depth ---------------------------------------------------------------------------------
rows = []
tight = below = 0
worst = (0, 0)
for d in range(2, 201):
    a, t = split_label(d)
    A, Q = d - 1, t * t
    st = depth_stats(A, Q)
    # the carry automaton of Q y = A x has the same states and layers as the determined transducer
    assert st["complete"] and st["monotone"] and st["nstar"] == st["ecc"] and st["nstar"] <= st["bound"]
    assert st["lower"] <= st["ecc"]
    tight += st["ecc"] == st["bound"]
    below += st["ecc"] < st["bound"]
    worst = max(worst, (st["bound"] - st["ecc"], d))
    rows.append([d, A, Q, st["states"], st["lower"], st["ecc"], st["nstar"], st["bound"], st["bound"] - st["ecc"]])
write("reach_depth.csv", ["d", "A=d-1", "Q=t^2", "residual states", "ceil(log2(A+Q-1))", "exact depth (first-reach, max)",
                          "least n with all layers from n full", "ceil(log2(A Q))", "bound minus exact"], rows)
S["reach_depth"] = {"labels_checked": 199, "bound_tight": tight, "bound_strict": below,
                    "largest_slack": [worst[0], worst[1]]}
say("reach depth")

# ---- BIA-84, BIA-85: nonregularity words and finite-resolution automata -----------------------------------------
rows = []
for i in range(1, 13):
    rows.append([i] + [(nesting_labels(*decode_word(pair_word(i, j))) or [0])[0] for j in range(1, 13)])
write("nonregular_words.csv", ["i \\ j (word p_i q_j: x = 2^(i+j), y = 2^i - 1; entry = the label d, or 0)"] +
      [f"j={j}" for j in range(1, 13)], rows)
allok = True
for i in range(1, 65):
    for j in range(1, 65):
        x, y = decode_word(pair_word(i, j))
        assert (x, y) == (2 ** (i + j), 2 ** i - 1)
        ds = nesting_labels(x, y)
        allok &= (bool(ds) == (i == j)) and (ds == [2 ** i] if i == j else not ds)
assert allok
S["nonregular"] = {"i,j range": "1..64", "p_i q_j admissible iff i = j, label 2^i": True}
rows = []
for N in range(2, 41):
    tab, acc = union_dfa(range(2, N + 1))
    live = sum(d * d + d - 2 for d in range(2, N + 1))
    rows.append([N, len(tab), moore_size(tab, acc), live + 1])
    assert rows[-1][1] == rows[-1][2]
write("union_automata.csv", ["N", "reachable product states", "minimal complete DFA of the union over d = 2..N",
                             "sum of (d^2+d-2) over d = 2..N, plus 1"], rows)
say("union automata")

# ---- Lehmer's search (BIA-73 c) ---------------------------------------------------------------------------------
rows = []
for q in (1, 2, 3, 5, 6, 10, 15, 30):
    D = 2 * q
    if math.isqrt(D) ** 2 == D:
        continue
    x1, y1 = fundamental_pell(D)
    x, y = x1, y1
    for m in range(1, 4):
        n = (x - 1) // 2
        rows.append([q, D, m, x, y, n, n + 1, smooth(n, (2, 3, 5)) and smooth(n + 1, (2, 3, 5))])
        x, y = x * x1 + D * y * y1, x * y1 + y * x1
write("stormer_lehmer.csv", ["q", "D = 2q", "solution index m", "x", "y", "n = (x-1)/2", "n+1", "both 5-smooth"], rows)
pairs = stormer_lehmer((2, 3, 5))
assert pairs == stormer_lehmer((2, 3, 5), 12)
S["stormer_lehmer"] = {"pairs": [list(p) for p in pairs], "labels": [p[1] for p in pairs]}
say("stormer-lehmer")

# ---- BIA-86, BIA-87, BIA-88: label content, large-label budget -----------------------------------------------------
sys.path.insert(0, os.path.join(V8, "scripts"))
from bia8_common import label_multisets, entropy_bits  # noqa: E402
from bia10_common import log2_dec  # noqa: E402

grow, budget, dens, tail = [], [], [], []
for k in range(4, 41, 4):
    ms = label_multisets(k, 1)
    F = sum(ms.values())
    ctx()
    HW = float(log2_dec(F))
    HM = float(entropy_bits(list(ms.values())))
    small, large = Counter(), Counter()
    joint = Counter()
    for m, c in ms.items():
        sm = tuple(d for d in m if d <= k)
        lg = tuple(d for d in m if d > k)
        small[sm] += c
        large[lg] += c
    HC = float(entropy_bits(list(small.values())))
    HL = float(entropy_bits(list(large.values())))
    # large-label cross-entropy bound
    Jmax = int(k / log2(k + 1))
    u = 1 + 1 / log2(k)
    Z = tail_zeta(u, k)
    En = sum(c * len(lg) for lg, c in large.items()) / F
    B = sum(c * sum(log2(d) for d in lg) for lg, c in large.items()) / F
    rhs = log2(Jmax + 1) + u * B + En * log2(Z)
    assert max(len(lg) for lg in large) <= Jmax
    assert HL <= rhs + 1e-9 and HM <= HC + HL + 1e-9 and HC <= alphabet_bound(k, k) + 1e-9
    grow.append([k, F, f"{HW:.6f}", f"{HM:.6f}", f"{HC:.6f}", f"{alphabet_bound(k, k):.3f}", f"{HL:.6f}", f"{rhs:.6f}",
                 f"{B:.6f}", f"{En:.6f}", f"{HC / HW:.4f}", f"{HL / HW:.4f}", f"{HM / HW:.4f}", f"{B / k:.4f}",
                 f"{(HM - HC) / HW:.4f}"])
    row = [k]
    for K in (6, 10, 20, 40, "sqrt k", "k"):
        KK = k if K == "k" else (math.isqrt(k) if K == "sqrt k" else K)
        cst = sum(c * sum(cost(d) for d in m if d > KK) for m, c in ms.items()) / F
        row.append(f"{cst / k:.4f}")
    budget.append(row)
    if k in (20, 32, 40):
        cn = Counter()
        for m, c in ms.items():
            for d in m:
                cn[d] += c
        for d in sorted(cn):
            if d <= 64 or d in (128, 256, 512, 1024):
                dens.append([k, d, f"{cn[d] / F / k:.6f}"])
        for K in (8, 16, 32, 64, 128, 256, 1024):
            tail.append([k, K, f"{sum(c for d, c in cn.items() if d > K) / F / k:.6f}"])
    say(f"content k={k}")
write("growing_alphabet.csv", ["k", "F(2^k)", "H(W)", "H(M)", "H(C_k)", "explicit bound on H(C_k)", "H(L_k)",
                               "cross-entropy bound on H(L_k)", "B_k = E sum log2 d (d > k)", "E #labels > k", "H(C_k)/H(W)",
                               "H(L_k)/H(W)", "H(M)/H(W)", "B_k / k", "H(M|C_k)/H(W)"], grow)
write("large_label_budget.csv", ["k", "labels > 6", "labels > 10", "labels > 20", "labels > 40", "labels > sqrt k",
                                 "labels > k"], budget)
write("label_density.csv", ["k", "label d", "E[count of d] / k"], dens)
write("tail_density.csv", ["k", "K", "E[# labels > K] / k"], tail)
S["growing_alphabet_k40"] = dict(zip(["k", "F", "HW", "HM", "HC", "bound_HC", "HL", "rhs", "B", "En", "sC", "sL", "sM", "Bk",
                                      "sT"], [str(x) for x in grow[-1]]))

rows = []
for e in (3, 4, 5, 6, 8, 10, 12, 15, 18, 21, 24, 27, 30):
    k = 10 ** e
    rows.append([f"1e{e}", f"{alphabet_bound(k, k) / k:.6f}", f"{math.log2(math.log2(k)) / math.log2(k):.6f}"])
write("alphabet_bound_asymptotic.csv", ["k", "explicit bound on H(C_k) divided by k", "log2 log2 k / log2 k"], rows)
say("alphabet bound")

# ---- BIA-89: composition profile of histories --------------------------------------------------------------------
sys.setrecursionlimit(10000)


def profile(k):
    stats = {"n": 0, "sum_logmax": 0.0, "max_logmax": 0.0, "sum_logprod": 0.0, "viol": 0, "sum_ratio": 0.0}

    def walk(e, o, mmax, lp):
        stats["n"] += 1
        lm = log2(mmax)
        stats["sum_logmax"] += lm / k
        stats["max_logmax"] = max(stats["max_logmax"], lm / k)
        stats["sum_logprod"] += lp / k
        stats["viol"] += lm > lp + 1e-9
        for d, ne, no in steps(e, o):
            a, t = split_label(d)
            walk(ne, no, max(mmax, no), lp + log2(t * t + d - 2))

    walk(k, 1, 1, 0.0)
    return stats


rows = []
for k in range(4, 25, 2):
    st = profile(k)
    n = st["n"]
    rows.append([k, n, f"{st['sum_logmax'] / n:.4f}", f"{st['max_logmax']:.4f}", f"{st['sum_logprod'] / n:.4f}", st["viol"]])
write("composition_profile.csv", ["k", "histories", "mean of log2(max odd part m_j) / k", "max of log2(max odd part m_j) / k",
                                  "mean of log2(product of single-step machine sizes) / k",
                                  "histories with max m_j > product of sizes"], rows)
S["composition_k24"] = rows[-1]
say("composition profile")

json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=2)
print(json.dumps(S, indent=1))
