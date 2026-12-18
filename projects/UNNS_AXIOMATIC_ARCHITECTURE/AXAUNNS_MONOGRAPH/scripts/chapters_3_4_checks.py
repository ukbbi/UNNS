#!/usr/bin/env python3
"""Exact checks for the statements and tables of Chapters 3 and 4 of the monograph.

Supporting record.  Everything is computed with integers and exact fractions.  The checks illustrate
the statements; they do not replace the proofs of the text.  Output: stage4/evidence/chapters_3_4_checks.json

Usage:  python3 -B scripts/chapters_3_4_checks.py [--quick]
"""
import json
import math
import os
import random
import sys
from fractions import Fraction
from itertools import combinations

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
R = {"quick": QUICK}
random.seed(20261216)


def r(k, N):
    return Fraction((N + 1) ** k, N ** (k - 1))


def vp(n, p):
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def factor(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def rho(k, w):
    q = Fraction(1)
    for N in w:
        q *= r(k, N)
    return q


def delta(k, w):
    L, q = 1, Fraction(1)
    for N in w:
        q *= r(k, N)
        L = L * q.denominator // math.gcd(L, q.denominator)
    return L


def admissible(k, w, x):
    y = Fraction(x)
    for N in w:
        y *= r(k, N)
        if y.denominator != 1:
            return False
    return True


def endpoint(k, w, x):
    return x * rho(k, w)


# ===================================================================== Chapter 3
# 3.1 associativity: exact definedness and the associator ratio
cnt = {"left_defined": 0, "right_defined": 0, "both": 0}
for k in range(2, 6):
    Nmax = 40 if k == 2 else (60 if k == 3 else 130)
    for N in range(1, Nmax + 1):
        for M in range(1, N + 1):
            if N % (M ** (k - 1)) != 0:
                continue
            K = N * (M + 1) ** k // M ** (k - 1)
            for t in range(1, 60):
                for x in (N ** (k - 1) * t, K ** (k - 1) * t, (N * M) ** (k - 1) * t):
                    left_def = (x * r(k, N) * r(k, M)).denominator == 1 and (x * r(k, N)).denominator == 1
                    assert left_def == (x % (N * M) ** (k - 1) == 0), (k, N, M, x)
                    right_def = (x * r(k, K)).denominator == 1
                    assert right_def == (x % K ** (k - 1) == 0)
                    cnt["left_defined"] += left_def
                    cnt["right_defined"] += right_def
                    if left_def and right_def:
                        cnt["both"] += 1
                        ratio = (x * r(k, N) * r(k, M)) / (x * r(k, K))
                        formula = Fraction((N + 1) * (M + 1) ** k, N * (M + 1) ** k + M ** (k - 1)) ** k
                        assert ratio == formula and ratio > 1
R["associativity"] = cnt
# the example with M = 1: both sides are defined at x = (2^k N)^(k-1)
for k in range(2, 9):
    for N in (1, 2, 3, 5, 12):
        K = 2 ** k * N
        x = K ** (k - 1)
        assert (x * r(k, N)).denominator == 1 and (x * r(k, N) * r(k, 1)).denominator == 1 and (x * r(k, K)).denominator == 1
        assert Fraction(2 ** k * (N + 1), 2 ** k * N + 1) ** k == (x * r(k, N) * r(k, 1)) / (x * r(k, K))
R["associativity_M1_examples"] = "k=2..8, N in {1,2,3,5,12}"
# the example of x = 18
assert (18 * r(2, 2)).denominator == 1 and 18 * r(2, 2) == 81 and (81 * r(2, 2)).denominator != 1
assert 2 * r(2, 2) == 9 and 18 % 9 == 0

# 3.2 commutation criterion and count
ccount = {"states": 0, "pairs": 0}
for k in range(2, 6):
    for x in range(1, 1500 if k == 2 else 800):
        fx = factor(x)
        q = {p: e // (k - 1) for p, e in fx.items()}
        labs = [N for N in range(1, x + 1) if x % (N ** (k - 1)) == 0]
        comm = 0
        for N in labs:
            for M in labs:
                ok1 = admissible(k, (N, M), x)
                ok2 = admissible(k, (M, N), x)
                crit = all((k - 1) * (vp(N, p) + vp(M, p)) <= vp(x, p) for p in fx)
                assert ok1 == ok2 == crit, (k, x, N, M)
                if ok1:
                    comm += 1
                    ccount["pairs"] += 1
                    if N != M:
                        pts = {x, x * r(k, N), x * r(k, M), x * r(k, N) * r(k, M)}
                        assert len(pts) == 4
        prod = 1
        for p, e in q.items():
            prod *= math.comb(e + 2, 2)
        assert comm == prod, (k, x)
        D = 1
        for p, e in q.items():
            D *= e + 1
        assert len(labs) == D
        ccount["states"] += 1
R["commutation"] = ccount
# examples
assert admissible(2, (1, 4), 1) and not admissible(2, (4, 1), 1)
assert 4 % 2 == 0 and 4 % 4 == 0 and not admissible(2, (2, 4), 4) and not admissible(2, (4, 2), 4)
R["commutation_examples"] = "x=1 labels (1,4); x=4 labels 2,4"
# round counts at x = 8 (quadratic): rounds of (1,8) and (8,1)
def rounds(k, w, x, cap=10000):
    n = 0
    y = Fraction(x)
    while n < cap and admissible(k, w, y):
        y = endpoint(k, w, y)
        n += 1
    return n
assert rounds(2, (1, 8), 8) == 3 and rounds(2, (8, 1), 8) == 1
assert rounds(2, (1, 8), 16) == 4 and rounds(2, (8, 1), 16) == 2
assert rounds(2, (2, 27), 54) == 3 and rounds(2, (27, 2), 54) == 1
R["round_examples"] = {"x=8": [3, 1], "x=16": [4, 2], "x=54": [3, 1]}

# 3.3 collisions
B = 1000
pairprod = {}
for N in range(1, B + 1):
    for M in range(N, B + 1):
        pairprod.setdefault(r(2, N) * r(2, M), []).append((N, M))
coll = [v for v in pairprod.values() if len(v) > 1]
assert sorted(map(tuple, coll)) == sorted([((4, 450), (32, 81)), ((4, 825), (27, 176))]), coll
singles = {r(2, N): N for N in range(1, B + 1)}
assert not any(p in singles for p in pairprod)
R["pair_collisions_k2_labels_le_1000"] = coll
assert r(2, 4) * r(2, 450) == r(2, 32) * r(2, 81) == Fraction(203401, 72)
assert r(2, 1) * r(2, 63) == r(2, 3) ** 2 * r(2, 7) == Fraction(16384, 63)
assert r(2, 8) * r(2, 63) == r(2, 1) ** 2 * r(2, 2) * r(2, 7) == Fraction(4608, 7)
assert r(2, 1) ** 2 * r(2, 9) == r(2, 3) ** 2 * r(2, 4) == Fraction(1600, 9)
assert 63 * r(2, 1) * r(2, 63) == 16384 and admissible(2, (1, 63), 63) and admissible(2, (3, 3, 7), 63)
assert admissible(2, (4, 450), 288) and admissible(2, (32, 81), 288) and endpoint(2, (4, 450), 288) == 813604 == endpoint(2, (32, 81), 288)
assert admissible(2, (1, 1, 9), 9) and admissible(2, (3, 3, 4), 9) and not admissible(2, (4, 3, 3), 9)
for k in range(2, 13):
    assert r(k, 2) ** (k * (k - 1)) * r(k, 3) ** (k * k) == r(k, 1) ** (k * k + 2 * k - 1)
R["multiplier_relation_every_k"] = "r_2^(k(k-1)) r_3^(k^2) = r_1^(k^2+2k-1), k=2..12"

# 3.4 cancellation at the level of partial transformations
for k in range(2, 13):
    u, v = (1, 2), (2, 1)
    assert rho(k, u) == rho(k, v) == 2 * 3 ** k
    assert delta(k, u) == 1 and delta(k, v) == 2 ** (k - 1)
    assert delta(k, (1,) + u) == delta(k, (1,) + v) == 1 and rho(k, (1,) + u) == rho(k, (1,) + v)
    assert delta(k, u + (4,)) == delta(k, v + (4,)) == 2 ** (2 * k - 3) and rho(k, u + (4,)) == rho(k, v + (4,))
R["transformation_cancellation_failure"] = "k=2..12"

# ===================================================================== Chapter 4
def v_rho(k, w, p):
    t = sum(vp(N, p) for N in w)
    s = sum(vp(N + 1, p) - vp(N, p) for N in w)
    return k * s + t, t, s


# 4.1 iteration law
cases = 0
for k in (2, 3, 4):
    for _ in range(3000 if not QUICK else 600):
        l = random.randint(1, 4)
        w = tuple(random.choice([1, 1, 2, 3, 4, 5, 6, 8, 9, 15, 27, 63]) for _ in range(l))
        x = random.choice([1, 2, 4, 8, 16, 36, 54, 72, 128, 288, 864, 1296, 5184, 3 ** 6 * 2 ** 9])
        rr = rho(k, w)
        d = delta(k, w)
        if x % d != 0:
            pred = 0
        elif rr.denominator == 1:
            pred = float("inf")
        else:
            pred = 1 + min((vp(x, p) - vp(d, p)) // (-vp(rr.numerator, p) + vp(rr.denominator, p)) for p in factor(rr.denominator))
        sim = rounds(k, w, x, cap=300)
        if pred == float("inf"):
            assert sim == 300
        else:
            assert sim == pred, (k, w, x, sim, pred)
        cases += 1
R["iteration_law"] = cases
# two-label formula (quadratic) in valuations
c2 = 0
for _ in range(20000 if not QUICK else 3000):
    N = random.randint(1, 60)
    M = random.randint(1, 60)
    x = random.choice([1, 2, 4, 6, 8, 12, 16, 24, 36, 48, 54, 72, 96, 144, 288, 432, 864, 1728, 5184])
    primes = set(factor(N)) | set(factor(N + 1)) | set(factor(M)) | set(factor(M + 1)) | set(factor(x))
    first_ok = True
    mu_neg = []
    for p in primes:
        a, b, c, d_, e = vp(N, p), vp(M, p), vp(N + 1, p), vp(M + 1, p), vp(x, p)
        mu = 2 * c + 2 * d_ - a - b
        if e - a < 0 or e + 2 * c - a - b < 0:
            first_ok = False
        if mu < 0:
            mu_neg.append((p, a, b, c, e, mu))
    if not first_ok:
        pred = 0
    elif not mu_neg:
        pred = float("inf")
    else:
        pred = min(1 + min(e - a, e + 2 * c - a - b) // (-mu) for (p, a, b, c, e, mu) in mu_neg)
    sim = rounds(2, (N, M), x, cap=200)
    assert sim == (200 if pred == float("inf") else pred), (N, M, x, sim, pred)
    c2 += 1
R["two_label_round_formula"] = c2

# 4.2 threshold law
cnt = {"words": 0, "kmax_values": set()}
for _ in range(60000 if not QUICK else 8000):
    l = random.randint(1, 5)
    w = tuple(random.choice([1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 15, 24, 27, 32, 63, 255]) for _ in range(l))
    A = math.prod(w)
    Q = Fraction(1)
    for N in w:
        Q *= Fraction(N + 1, N)
    b, d = Q.numerator, Q.denominator
    if d == 1:
        kmax = float("inf")
    else:
        kmax = min(vp(A, p) // vp(d, p) for p in factor(d))
    kmax2 = float("inf") if all(v_rho(2, w, p)[2] >= 0 for p in factor(math.prod(N * (N + 1) for N in w))) else min(
        v_rho(2, w, p)[1] // (-v_rho(2, w, p)[2]) for p in factor(math.prod(N * (N + 1) for N in w)) if v_rho(2, w, p)[2] < 0)
    assert kmax == kmax2
    for k in range(2, 14):
        integral = rho(k, w).denominator == 1
        assert integral == (k <= kmax), (w, k, kmax)
    cnt["words"] += 1
    cnt["kmax_values"].add(kmax if kmax != float("inf") else "inf")
R["threshold_law"] = {"words": cnt["words"], "kmax_values": sorted(map(str, cnt["kmax_values"]))}
assert rho(3, (3, 8)).denominator == 1 and rho(4, (3, 8)).denominator != 1

# 4.3 integral pairs, quadratic
def integral_pair(N, M):
    return (r(2, N) * r(2, M)).denominator == 1


lim = 3000 if not QUICK else 800
pairs = [(N, M) for N in range(1, lim) for M in range(N, lim) if (M + 1) ** 2 % N == 0 and integral_pair(N, M)]
roots = [(1, 1), (1, 2), (2, 3), (4, 5)]
chains = {}
for rt in roots:
    ch = [rt]
    while True:
        N, M = ch[-1]
        Mp = (M + 1) ** 2 // N
        assert (M + 1) ** 2 % N == 0
        ch.append((M, Mp))
        if Mp >= 10 ** 40:
            break
    chains[rt] = ch
for rt, ch in chains.items():
    for (N, M) in ch[:30]:
        assert integral_pair(N, M) and math.gcd(N, M) == 1
    Kv = Fraction(rt[0] ** 2 + rt[1] ** 2 + 2 * rt[0] + 2 * rt[1] + 1, rt[0] * rt[1])
    assert Kv.denominator == 1
    for (N, M) in ch:
        assert Fraction(N * N + M * M + 2 * N + 2 * M + 1, N * M) == Kv
        # recurrence
    seq = [ch[0][0]] + [m for (_, m) in ch]
    Ki = int(Kv)
    for i in range(len(seq) - 2):
        assert seq[i + 2] == Ki * seq[i + 1] - seq[i] - 2
chain_union = sorted(set(p for ch in chains.values() for p in ch if p[1] < lim))
assert sorted(pairs) == chain_union, (len(pairs), len(chain_union))
R["integral_pairs_k2"] = {"limit": lim, "count": len(pairs), "invariants": {str(rt): int(Fraction(rt[0] ** 2 + rt[1] ** 2 + 2 * rt[0] + 2 * rt[1] + 1, rt[0] * rt[1])) for rt in roots},
                           "chain_terms_checked": {str(rt): len(ch) for rt, ch in chains.items()}}
# K integral <=> integral pair, small range
for N in range(1, 400):
    for M in range(1, 400):
        assert integral_pair(N, M) == ((N * N + M * M + 2 * N + 2 * M + 1) % (N * M) == 0)
# descent: every integral pair with N<=M<lim descends to a root
def descend(N, M):
    while M >= N + 3:
        N, M = sorted(((N + 1) ** 2 // M, N))
    return (N, M)
for (N, M) in pairs:
    assert descend(N, M) in roots
# growth ratios
for rt in roots:
    seq = [rt[0]] + [m for (_, m) in chains[rt]]
    Ki = int(Fraction(rt[0] ** 2 + rt[1] ** 2 + 2 * rt[0] + 2 * rt[1] + 1, rt[0] * rt[1]))
    lam = (Ki + math.sqrt(Ki * Ki - 4)) / 2
    assert abs(seq[-1] / seq[-2] - lam) < 1e-9, (rt, seq[-1] / seq[-2], lam)
R["growth_ratios_checked"] = True

# 4.4 integral pairs of degree k
Pk = {}
limk = 1500 if not QUICK else 400
for k in range(2, 9):
    if k == 2:
        continue
    lst = [(N, M) for N in range(1, limk) for M in range(N, limk) if math.gcd(N, M) == 1 and (r(k, N) * r(k, M)).denominator == 1]
    Pk[k] = lst
assert Pk[3] == [(1, 1), (1, 2), (2, 3), (3, 8), (8, 27)], Pk[3]
for k in range(4, 9):
    assert Pk[k] == [(1, 1), (1, 2), (2, 3)], (k, Pk[k])
for k in range(3, 9):
    assert set(Pk[k]) <= set(pairs if lim > limk else pairs)
R["integral_pairs_by_degree"] = {str(k): v for k, v in Pk.items()}
for k in range(2, 41):
    assert r(k, 1) ** 2 == 2 ** (2 * k) and r(k, 1) * r(k, 2) == 2 * 3 ** k and r(k, 2) * r(k, 3) == 3 * 2 ** (k + 1)
# step 3 of the cubic classification
surv = {}
for rt, Ki in (((1, 1), 7), ((1, 2), 6), ((2, 3), 4), ((4, 5), 3)):
    bound = (Ki + 2) ** 3
    s = [p for p in chains[rt] if bound % p[0] == 0 and bound % p[1] == 0]
    surv[str(rt)] = {"K": Ki, "bound": bound, "survivors": s,
                     "pairs_within_bound": [p for p in chains[rt] if p[0] <= bound and p[1] <= bound]}
    assert all((r(3, N) * r(3, M)).denominator == 1 for (N, M) in s)
assert surv["(1, 1)"]["survivors"] == [(1, 1)] and surv["(1, 2)"]["survivors"] == [(1, 2)]
assert surv["(2, 3)"]["survivors"] == [(2, 3), (3, 8), (8, 27)] and surv["(4, 5)"]["survivors"] == []
assert surv["(1, 1)"]["pairs_within_bound"] == [(1, 1), (1, 4), (4, 25), (25, 169)]
assert surv["(1, 2)"]["pairs_within_bound"] == [(1, 2), (2, 9), (9, 50), (50, 289)]
assert surv["(2, 3)"]["pairs_within_bound"] == [(2, 3), (3, 8), (8, 27), (27, 98)]
assert surv["(4, 5)"]["pairs_within_bound"] == [(4, 5), (5, 9), (9, 20), (20, 49), (49, 125)]
R["cubic_step3"] = surv
# the divisibility g | K+2 along the chains (to 10^60)
for rt, Ki in (((1, 1), 7), ((1, 2), 6), ((2, 3), 4), ((4, 5), 3)):
    N, M = rt
    for _ in range(200):
        Mp = (M + 1) ** 2 // N
        g = math.gcd(N, Mp)
        assert (Ki + 2) % g == 0
        N, M = M, Mp
for k in range(4, 40):
    assert vp(rho(k, (3, 8)).denominator, 2) == k - 3 and vp(rho(k, (8, 27)).denominator, 2) == k - 3
R["valuation_3_minus_k"] = "k=4..39"

# 4.5 uniform thresholds
def CK(l):
    C = 1
    for j in range(l):
        C *= (2 ** l - 2 ** j) ** (2 ** (l - 1 - j))
    return C

table = {}
for l in range(1, 9):
    KA = l * 2 ** l - 1
    KB = 2 ** l - 1 + (CK(l).bit_length() - 1)
    table[l] = (KA, KB, min(KA, KB))
assert table[1] == (1, 1, 1) and table[2] == (7, 7, 7) and table[3] == (23, 25, 23) and table[4] == (63, 71, 63)
assert table[5] == (159, 181, 159) and table[6] == (383, 436, 383) and table[7] == (895, 1010, 895) and table[8] == (2047, 2288, 2047)
R["threshold_table"] = {str(l): list(v) for l, v in table.items()}
R["C_ell"] = {str(l): CK(l) for l in range(1, 6)}
checked = 0
def check_prefix(w):
    global checked
    l = len(w)
    w = sorted(w)
    A = math.prod(w)
    Bp = math.prod(N + 1 for N in w)
    g = math.gcd(Bp, A)
    b, d = Bp // g, A // g
    # proof A
    Bj = 1
    Aj = 1
    for j in range(1, l + 1):
        m = l - j + 1
        Bn = Bj * (w[j - 1] + 1)
        assert Bn <= 2 ** m * d * Bj ** 2
        assert w[j - 1] <= (2 ** m - 1) * d * Bj
        Bj = Bn
    # proof B
    Aj = 1
    for j in range(0, l):
        An = Aj * w[j]
        assert An <= (2 ** l - 2 ** j) * d * Aj ** 2
        Aj = An
    assert Aj <= CK(l) * d ** (2 ** l - 1)
    if d == 1:
        assert A <= CK(l)
    else:
        kmax = min(vp(A, p) // vp(d, p) for p in factor(d))
        assert kmax <= table[l][2]
    checked += 1
    return d, A
for l in range(1, 5):
    top = 40 if l <= 3 else 22
    stack = [()]
    def rec(prefix, start):
        if len(prefix) == l:
            check_prefix(prefix)
            return
        for N in range(start, top + 1):
            rec(prefix + (N,), N)
    rec((), 1)
for _ in range(20000 if not QUICK else 3000):
    l = random.randint(1, 7)
    check_prefix(tuple(random.choice([1, 1, 2, 2, 3, 3, 4, 5, 6, 8, 9, 15, 27, 32, 255, 256, 4095]) for _ in range(l)))
R["prefix_inequalities_checked"] = checked

# 4.5 stable populations by exact enumeration
def stable_words(l):
    out = []
    def rec(prefix, P, start, remaining):
        if remaining == 1:
            lo = P.numerator // P.denominator + 1
            for q in range(lo, int(2 * P) + 1):
                if q <= P:
                    continue
                c = P / (q - P)
                if c.denominator == 1 and c >= start:
                    out.append(prefix + (int(c),))
            return
        N = start
        while True:
            hi = P * Fraction(N + 1, N) ** remaining
            if P.numerator // P.denominator + 1 > hi:
                break
            rec(prefix + (N,), P * Fraction(N + 1, N), N, remaining - 1)
            N += 1
    # the first factor has P = 1 and the lower integer is 2
    def rec0(prefix, P, start, remaining):
        rec(prefix, P, start, remaining)
    if l == 1:
        return [(1,)]
    rec((), Fraction(1), 1, l)
    return out
S = {}
for l in range(1, 6 if not QUICK else 5):
    ws = stable_words(l)
    ws = sorted(set(ws))
    for w in ws:
        Q = Fraction(1)
        for N in w:
            Q *= Fraction(N + 1, N)
        assert Q.denominator == 1
    S[l] = ws
assert [len(S[l]) for l in sorted(S)][:4] == [1, 3, 12, 83]
if not QUICK:
    assert len(S[5]) == 1323
    assert max(max(w) for w in S[5]) == 65535
assert S[2] == [(1, 1), (1, 2), (2, 3)]
R["stable_population_sizes"] = {str(l): len(v) for l, v in S.items()}
R["stable_largest_labels"] = {str(l): max(max(w) for w in v) for l, v in S.items()}
R["stable_words_length_1_2"] = {"1": S[1], "2": S[2]}
# brute force scan of the stable words for l <= 3 (labels < 400)
brute = []
for a in range(1, 400):
    for b in range(a, 400):
        for c in range(b, 400):
            if ((a + 1) * (b + 1) * (c + 1)) % (a * b * c) == 0:
                brute.append((a, b, c))
    if QUICK and a > 40:
        break
assert sorted(brute) == sorted(S[3]) if not QUICK else True

# 4.6 the eleven initial pairs
table33 = []
trip = []
for a in range(1, 4):
    for b in range(a, 7):
        P = Fraction((a + 1) * (b + 1), a * b)
        # the initial pair must admit an integer q with P < q <= P(1+1/b), and q >= 2 and q > 2 when a = 1
        hi = P * Fraction(b + 1, b)
        if a == 1 and (2 * Fraction(b + 1, b) ** 2) < 3:
            continue
        if a == 2 and (Fraction(3, 2) * Fraction(b + 1, b) ** 2) < 2:
            continue
        if a == 3 and (Fraction(4, 3) * Fraction(b + 1, b) ** 2) < 2:
            continue
        table33.append((a, b))
        qs = [q for q in range(2, int(hi) + 1) if q > P and q <= hi]
        for q in qs:
            c = P / (q - P)
            if c.denominator == 1 and c >= b:
                trip.append((a, b, int(c), q))
assert len(table33) == 11, table33
assert sorted((a, b, c) for a, b, c, q in trip) == sorted(S[3])
R["initial_pairs"] = table33
R["stable_triples"] = sorted(trip)
cand = 0
for (a, b) in table33:
    P = Fraction((a + 1) * (b + 1), a * b)
    hi = P * Fraction(b + 1, b)
    cand += len([q for q in range(2, int(hi) + 1) if q > P and q <= hi])
R["candidate_abq"] = cand

# 4.7 decomposition
dec = {}
Tr = [t[:3] for t in trip]
for k in list(range(2, 13)) + [20]:
    ind = []
    for w in Tr:
        proper = [sub for n in (1, 2) for sub in combinations(w, n)]
        if not any(rho(k, sub).denominator == 1 for sub in proper):
            ind.append(w)
    dec[k] = sorted(ind)
assert [len(dec[k]) for k in (2, 3, 4, 5, 12)] == [2, 4, 5, 5, 5]
assert dec[2] == [(2, 4, 15), (2, 6, 7)]
assert dec[3] == [(2, 4, 15), (2, 5, 9), (2, 6, 7), (3, 4, 5)]
assert dec[4] == [(2, 4, 15), (2, 5, 9), (2, 6, 7), (3, 3, 8), (3, 4, 5)]
for k in range(4, 13):
    assert dec[k] == dec[4]
for k in range(2, 13):
    for N in range(1, 300):
        assert (r(k, N).denominator == 1) == (N == 1)
R["indecomposable_triples"] = {str(k): v for k, v in dec.items()}

# 4.8 lower bounds
for l in range(1, 11):
    w = (1,) * (l - 1) + (2 ** l,)
    A = 2 ** l
    Q = Fraction(2 ** l + 1, 2)
    assert Q == math.prod(Fraction(N + 1, N) for N in w) and Q.denominator == 2
    assert l == vp(A, 2) // 1
    for k in range(2, l + 3):
        assert (rho(k, w).denominator == 1) == (k <= l)
for w in ((3, 11, 32), (4, 8, 15)):
    Q = math.prod(Fraction(N + 1, N) for N in w)
    assert Q == Fraction(3, 2)
    A = math.prod(w)
    assert A in (1056, 480)
    for k in range(2, 8):
        assert (rho(k, w).denominator == 1) == (k <= 5)
# T_1 and T_2
for N in range(2, 500):
    for k in range(2, 7):
        assert r(k, N).denominator != 1
best2 = 0
lim2 = 400 if not QUICK else 120
for a in range(1, lim2):
    for b in range(a, lim2):
        Bp = (a + 1) * (b + 1)
        A = a * b
        g = math.gcd(Bp, A)
        d = A // g
        if d > 1:
            km = min(vp(A, p) // vp(d, p) for p in factor(d))
            best2 = max(best2, km)
assert best2 == 3
R["max_finite_threshold_pairs"] = {"labels_below": lim2, "max": best2}
# triples: maximum finite threshold, labels <= 400
if not QUICK:
    best, argbest = 0, []
    lim3 = 401
    for a in range(1, lim3):
        for b in range(a, lim3):
            ab = a * b
            Bab = (a + 1) * (b + 1)
            for c in range(b, lim3):
                A = ab * c
                Bp = Bab * (c + 1)
                g = math.gcd(Bp, A)
                if g == A:
                    continue
                d = A // g
                # k_max
                km = None
                for p, e in factor(d).items():
                    t = vp(A, p) // e
                    km = t if km is None else min(km, t)
                if km > best:
                    best, argbest = km, [(a, b, c)]
                elif km == best:
                    argbest.append((a, b, c))
    assert best == 5 and argbest == [(3, 11, 32), (4, 8, 15)], (best, argbest)
    R["max_finite_threshold_triples"] = {"labels_up_to": 400, "max": best, "attained_by": argbest}

out = os.path.join(WS, "stage4", "evidence", "chapters_3_4_checks.json")
R["generated_by"] = "scripts/chapters_3_4_checks.py"
os.makedirs(os.path.dirname(out), exist_ok=True)
def clean(o):
    if isinstance(o, dict):
        return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [clean(v) for v in o]
    if isinstance(o, Fraction):
        return str(o)
    return o
with open(out, "w", encoding="utf-8") as f:
    json.dump(clean(R), f, indent=1)
print("all checks passed; wrote", os.path.relpath(out, WS))
