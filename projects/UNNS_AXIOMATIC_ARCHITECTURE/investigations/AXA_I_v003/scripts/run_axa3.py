"""AXA-I v003 - Structural nature of the algebraic axioms.
Generates every table cited in REGISTER.md.  Run from the release root:
    python scripts/run_axa3.py
Standard library only (Python 3.10+)."""
import csv
import json
import math
import os
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from axa3_common import (val, primes_of, factor, divisors, r, perp, run_route, rounds, diamond, diamond_criterion,
                         commuting_pair_count, rounds_formula, integral_pair)

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
summary = {"release": "AXA-I v003"}
T0 = time.time()


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------------------------------------------------------------- AXA-T17 identity
# every elementary multiplier is at least 4, with equality only for N = 1; no transition fixes a state
bad = 0
for N in range(1, 200001):
    if (N + 1) ** 2 < 4 * N or ((N + 1) ** 2 == 4 * N) != (N == 1):
        bad += 1
fix = sum(1 for x in range(1, 5001) for N in divisors(x) if perp(x, N) == x)
summary["identity"] = {"N_max": 200000, "violations": bad, "fixed_points_x_le_5000": fix}

# ---------------------------------------------------------------- AXA-T18 associativity
defined = equal = bad_ratio = bad_sign = 0
sample = []
for x in range(1, 3001):
    for N in divisors(x):
        a = x * (N + 1) ** 2 // N
        for M in divisors(N):                   # N |_ M is defined only when M divides N
            if a % M:
                continue                        # (x |_ N) |_ M undefined
            K = N * (M + 1) ** 2 // M
            if x % K:
                continue                        # x |_ (N |_ M) undefined
            defined += 1
            lhs = a * (M + 1) ** 2 // M
            rhs = x * (K + 1) ** 2 // K
            if lhs == rhs:
                equal += 1
            if lhs <= rhs:
                bad_sign += 1
            ratio = Fraction(lhs, rhs)
            if ratio != Fraction((N + 1) * (M + 1) ** 2, N * (M + 1) ** 2 + M) ** 2:
                bad_ratio += 1
            if len(sample) < 12:
                sample.append((x, N, M, lhs, rhs, str(ratio)))
write_csv("associator_sample.csv", ["x", "N", "M", "(x|_N)|_M", "x|_(N|_M)", "ratio"], sample)
summary["associativity"] = {"x_max": 3000, "triples_with_both_sides_defined": defined, "equal": equal,
                            "lhs_not_greater": bad_sign, "ratio_formula_mismatches": bad_ratio}

# ---------------------------------------------------------------- AXA-T19 / T20 diamond criterion and count
mism = 0
cnt_bad = 0
rows = []
for x in range(1, 3001):
    L = divisors(x)
    c = 0
    for N in L:
        for M in L:
            d = diamond(x, N, M)
            if d != diamond_criterion(x, N, M):
                mism += 1
            c += d
    if c != commuting_pair_count(x):
        cnt_bad += 1
    if x in (1, 2, 4, 6, 8, 12, 16, 30, 36, 60, 64, 120, 210, 360, 720, 1024, 2310):
        rows.append((x, len(L), len(L) ** 2, c, f"{c / len(L) ** 2:.6f}"))
outside = 0
for x in range(1, 121):
    for N in range(1, 200):
        for M in range(1, 200):
            if (x % N or x % M) and diamond(x, N, M):
                outside += 1
write_csv("diamond_counts.csv", ["x", "D(x)", "D(x)^2", "ordered commuting pairs", "fraction"], rows)
summary["diamond"] = {"x_max": 3000, "criterion_mismatches": mism, "count_formula_mismatches": cnt_bad,
                      "pairs_outside_elementary_labels": outside}

# ---------------------------------------------------------------- AXA-T21 iteration
mis = tot = inf = 0
xs = list(range(1, 301)) + [2 ** 10, 2 ** 20 * 3 ** 5, 720720, 5040 * 5040]
for x in xs:
    for N in divisors(x):
        for M in range(1, 61):
            tot += 1
            f = rounds_formula(x, N, M)
            s = rounds(x, N, M, 60)
            if f is None:
                inf += 1
                if s != 60:
                    mis += 1
            elif s != f and not (s == 60 and f >= 60):
                mis += 1
summary["iteration"] = {"cases": tot, "infinite_predicted": inf, "mismatches": mis}
pairs = [(N, M) for N in range(1, 1000) for M in range(N, 1000) if integral_pair(N, M)]
coprime_divisible = all(math.gcd(N, M) == 1 and (M + 1) ** 2 % N == 0 and (N + 1) ** 2 % M == 0 for N, M in pairs)
exact = True
for N in range(1, 400):
    for M in range(1, 400):
        want = math.gcd(N, M) == 1 and (M + 1) ** 2 % N == 0 and (N + 1) ** 2 % M == 0
        if want != integral_pair(N, M):
            exact = False
roots = {(1, 1), (1, 2), (2, 3), (4, 5)}
# descent lemma: an integral pair N <= M with M <= N + 2 is one of the four roots
low = [(N, M) for N, M in pairs if M <= N + 2]
descent_roots = set(low) == roots
# for M >= N + 3 the inverse Vieta step ((N+1)^2/M, N) is again an integral pair with smaller maximum
desc_ok = True
for N, M in pairs:
    if M >= N + 3:
        N2 = (N + 1) ** 2 // M
        if (N + 1) ** 2 % M or not (N2 <= N and integral_pair(N2, N)):
            desc_ok = False
# generate the four chains by the ascent (N, M) -> (M, (M+1)^2 / N) and compare with the enumerated set
chain_of = {}
gen = set()
for root in sorted(roots):
    a, b, steps = root[0], root[1], 0
    while b < 1000:
        chain_of[(a, b)] = (root, steps)
        gen.add((a, b))
        a, b = b, (b + 1) ** 2 // a
        steps += 1
chain_ok = gen == set(pairs)
asc = all(integral_pair(M, (M + 1) ** 2 // N) for N, M in pairs)
vieta = asc
write_csv("integral_pairs.csv", ["N", "M", "root of chain", "steps from root"],
          [(N, M, f"{chain_of[(N, M)][0]}", chain_of[(N, M)][1]) for N, M in pairs])
summary["integral_pairs"] = {"bound": 1000, "count_N<=M<1000": len(pairs), "criterion_exact_below_400": exact,
                             "coprime_and_divisible": coprime_divisible, "vieta_step_closed": vieta,
                             "descent_lemma_roots_exactly_(1,1),(1,2),(2,3),(4,5)": descent_roots,
                             "inverse_vieta_descends": desc_ok,
                             "enumeration_equals_union_of_four_chains": chain_ok}

# dynamical level: rounds of (N,M) versus (M,N) on diamond pairs
asym = same = infin = 0
asym_ex = []
for x in range(1, 1201):
    L = divisors(x)
    for N in L:
        for M in L:
            if N < M and diamond_criterion(x, N, M):
                a1, a2 = rounds(x, N, M, 40), rounds(x, M, N, 40)
                if a1 == 40 and a2 == 40:
                    infin += 1
                elif a1 != a2:
                    asym += 1
                    if len(asym_ex) < 10:
                        asym_ex.append((x, N, M, a1, a2))
                else:
                    same += 1
write_csv("round_asymmetry_examples.csv", ["x", "N", "M", "rounds of (N,M)", "rounds of (M,N)"], asym_ex)
summary["dynamical_asymmetry"] = {"x_max": 1200, "diamond_pairs_N<M": asym + same + infin, "equal_finite": same,
                                  "unequal": asym, "both_infinite": infin, "examples": asym_ex}

# ---------------------------------------------------------------- AXA-T22 cancellation levels
lab_canc = True
for x in range(1, 400):
    for N in divisors(x):
        for y in range(1, 400):
            if y % N == 0 and perp(y, N) == perp(x, N) and x != y:
                lab_canc = False
        for M in divisors(x):
            if M != N and perp(x, M) == perp(x, N):
                lab_canc = False
pair_collisions = []
seen = {}
B = 1000
for N in range(1, B + 1):
    for M in range(N, B + 1):
        v = r(N) * r(M)
        if v in seen:
            pair_collisions.append((seen[v], (N, M)))
        else:
            seen[v] = (N, M)
single_pair = []
for (v, (N, M)) in seen.items():
    K = v.denominator
    if v == r(K):
        single_pair.append((N, M, K))
del seen
import itertools
from collections import defaultdict
by = defaultdict(list)
for L in range(1, 5):
    for ms in itertools.combinations_with_replacement(range(1, 81), L):
        v = Fraction(1)
        for N in ms:
            v *= r(N)
        by[v].append(ms)
kinds = defaultdict(int)
firsts = {}
for v, l in by.items():
    if len(l) > 1:
        k = tuple(sorted(set(len(m) for m in l)))
        kinds[k] += 1
        if k not in firsts or v < firsts[k][0]:
            firsts[k] = (v, l[:3])
rows = [(str(k), kinds[k], str(firsts[k][0]), str(firsts[k][1])) for k in sorted(kinds)]
write_csv("multiplier_collisions.csv", ["route lengths involved", "number of collisions (labels<=80, length<=4)",
                                        "smallest multiplier", "label multisets"], rows)
# explicit routes with the same start and the same endpoint
ex = []
for x, ra, rb in ((288, (32, 81), (4, 450)), (63, (1, 63), (3, 3, 7)), (9, (1, 1, 9), (3, 3, 4))):
    ex.append((x, ra, rb, run_route(x, ra), run_route(x, rb)))
summary["cancellation"] = {"label_cancellation": lab_canc, "pair_multiplier_collisions_labels_le_1000": [[list(a), list(b)] for a, b in pair_collisions],
                           "single_equals_pair_labels_le_1000": single_pair,
                           "collision_length_patterns": {str(k): kinds[k] for k in kinds},
                           "explicit_collisions": [[x, list(a), list(b), ea, eb] for x, a, b, ea, eb in ex]}

# ---------------------------------------------------------------- AXA-T23 Peano axioms on the full domain; T24 antisymmetry
rows = []
dec_ok = True
for k in range(2, 6):
    X = 20000
    sk = 2 ** k
    origins = [x for x in range(1, X + 1) if x % sk != 0]
    # every x has a unique decomposition x = 2^(kj) m with 2^k not dividing m
    for x in range(1, X + 1):
        j, m = 0, x
        while m % sk == 0:
            m //= sk
            j += 1
        if m * sk ** j != x or m % sk == 0:
            dec_ok = False
    rows.append((k, X, len(origins), f"{len(origins) / X:.5f}", f"{1 - 2 ** -k:.5f}"))
write_csv("successor_components.csv", ["k", "x_max", "states without a predecessor under s_k",
                                       "fraction", "1 - 2^-k"], rows)
summary["peano_domain"] = {"decomposition_unique": dec_ok,
                           "no_predecessor_fraction": {str(k): f for k, _x, _n, f, _p in rows}}
reach_ok = all(perp(x, N) > x for x in range(1, 3001) for N in divisors(x))
summary["antisymmetry"] = {"every_step_strictly_increases_x_le_3000": reach_ok}

summary["seconds_total"] = round(time.time() - T0)
with open(os.path.join(RES, "summary.json"), "w") as f:
    json.dump(summary, f, indent=1, default=str)
print(json.dumps(summary, indent=1, default=str))
