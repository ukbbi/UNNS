"""BIA-I v001 - Binary nesting laws and the 2-adic completion of the nesting relation.

Computes every result table cited in REGISTER.md. Standard library only.
Run from the release root:  python scripts/run_bia.py
"""
import csv
import json
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bia_common import (v2, odd_part, phi, popcount, in_closure,
                        square_divisor_roots)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)

Y_MAX = 1 << 20          # edge census: all edges with target <= 2^20
K_FIBRE = 64             # powers-of-two fibres listed through 2^64
K_HIST = 48              # exact history totals through 2^48
R_IMAGE = 12             # finite residue images mod 2^r, r <= 12
N_SEP = 22               # reverse separation census below 2^n, n <= 22
MOD64 = 1 << 64

summary = {"release": "BIA-I v001", "parameters": {
    "Y_MAX": Y_MAX, "K_FIBRE": K_FIBRE, "K_HIST": K_HIST,
    "R_IMAGE": R_IMAGE, "N_SEP": N_SEP}}


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------------------------------------------------------------------------
# 1. Edge census: valuation transport, odd-part law, discriminant and label
#    recovery on every edge s -N-> y with y <= 2^20 (forward generation).
# ---------------------------------------------------------------------------
def edge_census():
    s_max = Y_MAX // 4
    divs = [[] for _ in range(s_max + 1)]
    for d in range(1, s_max + 1):
        for k in range(d, s_max + 1, d):
            divs[k].append(d)
    n_edges = 0
    fail = {"valuation": 0, "odd_part": 0, "discriminant": 0,
            "recovery": 0, "mersenne_shift": 0}
    hist = {}                       # (label parity, delta v2) -> count
    odd_targets_with_odd_label = 0
    for s in range(1, s_max + 1):
        for N in divs[s]:
            m = s // N
            y = m * (N + 1) ** 2
            if y > Y_MAX:
                continue
            n_edges += 1
            dv = v2(y) - v2(s)
            if dv != 2 * v2(N + 1) - v2(N):
                fail["valuation"] += 1
            if odd_part(y) != odd_part(m) * odd_part(N + 1) ** 2:
                fail["odd_part"] += 1
            D = y * (y - 4 * s)
            r = math.isqrt(D)
            if r * r != D or r != s * (N * N - 1) // N:
                fail["discriminant"] += 1
            num = y - 2 * s + r
            if num % (2 * s) or num // (2 * s) != N:
                fail["recovery"] += 1
            if (N + 1) & N == 0:               # Mersenne label 2^j - 1
                j = (N + 1).bit_length() - 1
                if y != m << (2 * j):
                    fail["mersenne_shift"] += 1
            if y % 2 == 1 and N % 2 == 1:
                odd_targets_with_odd_label += 1
            key = ("odd" if N % 2 else "even", dv)
            hist[key] = hist.get(key, 0) + 1
    rows = sorted([(p, dv, c) for (p, dv), c in hist.items()],
                  key=lambda t: (t[0], t[1]))
    write_csv("edge_valuation_histogram.csv",
              ["label_parity", "delta_v2", "edges"], rows)
    summary["edge_census"] = {"edges": n_edges, "failures": fail,
                              "odd_target_odd_label_edges":
                                  odd_targets_with_odd_label}
    return n_edges, fail


# ---------------------------------------------------------------------------
# 2. Powers-of-two fibres as binary words (BIA-01).
# ---------------------------------------------------------------------------
def power_fibres():
    rows, bad = [], 0
    for k in range(1, K_FIBRE + 1):
        target = 1 << k
        found = []
        for d in square_divisor_roots(target):
            pred = target // (d * d) * (d - 1)
            found.append((d - 1, pred))
        found.sort(key=lambda t: t[0])
        expect = [((1 << j) - 1, ((1 << j) - 1) << (k - 2 * j))
                  for j in range(1, k // 2 + 1)]
        if found != expect:
            bad += 1
        for j, (N, pred) in enumerate(found, start=1):
            word = bin(pred)[2:]
            if word != "1" * j + "0" * (k - 2 * j) or popcount(pred) != j:
                bad += 1
            rows.append((k, j, N, pred, word, popcount(pred)))
    write_csv("power_fibres_binary.csv",
              ["k", "j", "label_N", "predecessor", "binary_word", "popcount"],
              rows)
    summary["power_fibres"] = {"k_max": K_FIBRE, "rows": len(rows),
                               "failures": bad}
    return bad


# ---------------------------------------------------------------------------
# 3. Exact history totals into 2^k (backward recursion, square divisors).
#    H(x) = sum over d^2 | x, d >= 2 of (1 + H(x (d-1) / d^2)).
#    Histories are (source, nonempty ordered label word), as in SIB-I.
# ---------------------------------------------------------------------------
_memo = {}


def history_total(x):
    if x in _memo:
        return _memo[x]
    total = 0
    for d in square_divisor_roots(x) if x >= 4 else []:
        total += 1 + history_total(x // (d * d) * (d - 1))
    _memo[x] = total
    return total


def power_histories():
    rows = []
    for k in range(0, K_HIST + 1):
        H = history_total(1 << k)
        rows.append((k, 1, k // 2, H))
    write_csv("power_history_totals.csv",
              ["k", "popcount_of_2^k", "incoming_fibre_R", "total_histories"],
              rows)
    summary["power_histories"] = {"k_max": K_HIST,
                                  "H_at_k_max": rows[-1][3],
                                  "memo_states": len(_memo)}
    return rows


# ---------------------------------------------------------------------------
# 4. Reverse separation: squarefree integers (no incoming history) with
#    popcount >= n/2 below 2^n.  Exact counts.
# ---------------------------------------------------------------------------
def reverse_separation():
    L = 1 << N_SEP
    sqfree = bytearray([1]) * L
    sqfree[0] = 0
    p = 2
    while p * p < L:
        q = p * p
        for t in range(q, L, q):
            sqfree[t] = 0
        p += 1
    rows = []
    for n in range(2, N_SEP + 1):
        lim = 1 << n
        cnt = 0
        half = (n + 1) // 2
        for x in range(1, lim):
            if sqfree[x] and popcount(x) >= half:
                cnt += 1
        rows.append((n, cnt, cnt / lim))
    write_csv("reverse_separation.csv",
              ["n", "squarefree_below_2^n_with_popcount_ge_ceil(n/2)",
               "fraction_of_2^n"], rows)
    summary["reverse_separation"] = {"n_max": N_SEP,
                                     "min_fraction": min(r[2] for r in rows)}
    return rows


# ---------------------------------------------------------------------------
# 5. Finite residue images of Phi mod 2^r and the closure criterion.
# ---------------------------------------------------------------------------
def residue_images():
    rows = []
    for r in range(1, R_IMAGE + 1):
        M = 1 << r
        mask = M - 1
        seen = bytearray(M * M)
        for N in range(M):
            sq = (N + 1) * (N + 1) & mask
            for m in range(M):
                seen[((m * N) & mask) * M + ((m * sq) & mask)] = 1
        cnt = sum(seen)
        rows.append((r, cnt, M * M, cnt / (M * M)))
    write_csv("residue_image_counts.csv",
              ["r", "image_classes_mod_2^r", "all_classes", "density"], rows)
    summary["residue_images"] = {"r_max": R_IMAGE,
                                 "density_at_r_max": rows[-1][3]}
    return rows


def criterion_density():
    rows = []
    for r in range(2, 11):
        M = 1 << r
        cnt = sum(1 for x in range(M) for y in range(M) if in_closure(x, y))
        rows.append((r, cnt, cnt / (M * M)))
    write_csv("criterion_density_on_integer_representatives.csv",
              ["r", "pairs_in_[0,2^r)^2_satisfying_criterion", "fraction"],
              rows)
    return rows


def measure_exact():
    """Haar measure from the valuation decomposition of BIA-06."""
    p_desc = Fraction(1, 3)
    p_c1 = Fraction(1, 12)
    p_c2plus = Fraction(1, 4)
    asc = Fraction(0)
    for c in range(1, 200):
        prob_gap = Fraction(1, 3) * Fraction(1, 4 ** c)
        asc += prob_gap * (p_c1 if c == 1 else p_c2plus)
    tail = Fraction(1, 3) * Fraction(1, 4 ** 200) / Fraction(3, 4) * p_c2plus
    total = p_desc + asc + tail
    summary["measure"] = {"descending_region": str(p_desc),
                          "ascending_part": str(asc + tail),
                          "total": str(total), "total_float": float(total)}
    return total


def soundness_box(B=96):
    bad = 0
    n = 0
    for m in range(-B, B + 1):
        for N in range(-B, B + 1):
            x, y = phi(m, N)
            n += 1
            if not in_closure(x, y):
                bad += 1
    summary["criterion_soundness"] = {"box": B, "points": n, "failures": bad}
    return bad


def duality_and_collapse():
    bad = 0
    tests = 0
    for N in range(-201, 202, 2):           # odd labels = 2-adic units
        Ninv = pow(N, -1, MOD64)
        for m in range(-40, 41):
            a = phi(m, N)
            b = phi(m * N * N, Ninv)
            tests += 1
            if (a[0] - b[0]) % MOD64 or (a[1] - b[1]) % MOD64:
                bad += 1
    chain_bad = 0
    for y in list(range(-50, 51)) + [1 << 20, 3 ** 13, -(7 ** 9)]:
        state = y
        for h in range(1, 30):
            pred = -2 * state
            m, N = state, -2              # pred = m N, target = m (N+1)^2
            if phi(m, N) != (pred, state):
                chain_bad += 1
            state = pred
    axis_bad = sum(1 for t in range(-100, 101)
                   if phi(t, 0) != (0, t) or phi(-t, -1) != (t, 0))
    summary["duality_collapse"] = {"duality_tests": tests,
                                   "duality_failures": bad,
                                   "chain_failures": chain_bad,
                                   "axis_failures": axis_bad}
    return bad + chain_bad + axis_bad


def main():
    n_edges, fail = edge_census()
    print("edge census:", n_edges, "edges, failures", fail)
    print("power fibres failures:", power_fibres())
    ph = power_histories()
    print("history totals: k=12 ->", ph[12][3], " k=%d ->" % K_HIST, ph[-1][3])
    rs = reverse_separation()
    print("reverse separation min fraction:", min(r[2] for r in rs))
    ri = residue_images()
    print("residue image densities:", [round(r[3], 6) for r in ri])
    cd = criterion_density()
    print("criterion densities:", [round(r[2], 6) for r in cd])
    mu = measure_exact()
    print("Haar measure:", mu, float(mu))
    print("soundness failures:", soundness_box())
    print("duality/collapse failures:", duality_and_collapse())
    with open(os.path.join(RES, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
