#!/usr/bin/env python3
"""Exact checks for the statements and examples of Chapters 5 and 6 of the monograph.

Supporting record.  Everything is computed with integers and exact fractions.  The checks illustrate
the statements; they do not replace the proofs of the text.  Output: stage4/evidence/chapters_5_6_checks.json

Usage:  python3 -B scripts/chapters_5_6_checks.py [--quick]
"""
import json
import math
import os
import random
import sys
from fractions import Fraction
from itertools import permutations

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
R = {"quick": QUICK}
random.seed(20261217)


def r(k, N):
    return Fraction((N + 1) ** k, N ** (k - 1))


def lcm(a, b):
    return a * b // math.gcd(a, b)


def vp(n, p):
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def pair(k, w):
    """(delta, rho) of the history w (labels executed left to right)."""
    rho = Fraction(1)
    d = 1
    for N in w:
        rho *= r(k, N)
        d = lcm(d, rho.denominator)
    return d, rho


def compose(a, b):
    """execution-order composition of pairs: first a, then b."""
    d1, r1 = a
    d2, r2 = b
    return lcm(d1, (r1 / d2).denominator), r1 * r2


def domain_value(k, w, x):
    """apply the history w to the state x if admissible, else None."""
    for N in w:
        if x % (N ** (k - 1)) != 0:
            return None
        x = x // (N ** (k - 1)) * (N + 1) ** k
    return x


def max_exponent(n):
    h = 0
    d = 2
    while d * d <= n:
        if n % d == 0:
            e = 0
            while n % d == 0:
                n //= d
                e += 1
            h = max(h, e)
        d += 1
    if n > 1:
        h = max(h, 1)
    return h


def tau_equal(a, b):
    return a == b  # a maps is determined by (delta, rho)


# ---- 1. composition law ------------------------------------------------------------------------
ntrials = 3000 if QUICK else 20000
bad = 0
for _ in range(ntrials):
    k = random.randint(2, 6)
    u = tuple(random.randint(1, 40) for _ in range(random.randint(0, 4)))
    v = tuple(random.randint(1, 40) for _ in range(random.randint(0, 4)))
    pu, pv = pair(k, u), pair(k, v)
    if compose(pu, pv) != pair(k, u + v):
        bad += 1
    # valuation form: v_p(delta(uv)) = a + b - min(b, e),  e = v_p(delta(u) rho(u))
    d1, r1 = pu
    d2, _ = pv
    E = d1 * r1
    assert E.denominator == 1
    E = int(E)
    d12 = pair(k, u + v)[0]
    for p in (2, 3, 5, 7):
        a = vp(d1, p)
        b = vp(d2, p)
        e = vp(E, p)
        if vp(d12, p) != a + b - min(b, e):
            bad += 1
    # equivalent coordinates K = delta, E = delta*rho
    Ku, Eu, Kv, Ev = d1, E, d2, int(pv[0] * pv[1])
    g = math.gcd(Eu, Kv)
    Kuv, Euv = pair(k, u + v)[0], int(pair(k, u + v)[0] * pair(k, u + v)[1])
    if Kuv * g != Ku * Kv or Euv * g != Eu * Ev:
        bad += 1
assert bad == 0
R["composition_law"] = {"trials": ntrials, "mismatches": bad}

# ---- 2. failure of cancellation, equalizing labels for (1,2) and (2,1) ----------------------------
fail = []
for k in range(2, 13):
    u, v = (1, 2), (2, 1)
    pu, pv = pair(k, u), pair(k, v)
    assert pu[1] == pv[1] == 2 * 3 ** k
    assert pu[0] == 1 and pv[0] == 2 ** (k - 1) and pu != pv
    # prefix label 1 (executed first): (1,1,2) and (1,2,1) coincide as maps
    assert pair(k, (1,) + u) == pair(k, (1,) + v)
    assert pair(k, (1,) + u)[0] == 1
    # suffix label 4 (executed last): (1,2,4) and (2,1,4) coincide as maps
    assert pair(k, u + (4,)) == pair(k, v + (4,))
    assert pair(k, u + (4,))[0] == 2 ** (2 * k - 3)
    # the uniform labels of the equalization theorem
    L = lcm(pu[0], pv[0])
    N = L - 1
    Np = pu[1] * L
    assert Np.denominator == 1
    Np = int(Np)
    assert pair(k, (N,) + u) == pair(k, (N,) + v)
    assert pair(k, u + (Np,)) == pair(k, v + (Np,))
    assert pair(k, (N,) + u)[0] == N ** (k - 1)
    assert pair(k, u + (Np,))[0] == L * Np ** (k - 2)
    fail.append({"k": k, "prefix_label": N, "suffix_label": Np})
R["cancellation_failure_k2_12"] = fail[:3] + [fail[-1]]

# ---- 3. equalization on all equal-multiplier pairs of small words -----------------------------------
def contents_by_multiplier(k, bound):
    """all contents (nondecreasing label tuples) with multiplier <= bound, grouped by multiplier."""
    out = {}
    stack = [((), Fraction(1), 1)]
    while stack:
        c, rho, last = stack.pop()
        out.setdefault(rho, []).append(c)
        N = last
        while True:
            rN = r(k, N)
            if N >= bound / rho:
                break
            if rho * rN <= bound:
                stack.append((c + (N,), rho * rN, N))
            N += 1
    return out


BOUND = {2: 2500, 3: 2500, 4: 2500}
if QUICK:
    BOUND = {2: 800, 3: 800, 4: 800}
tot_pairs = 0
tot_diff = 0
capped = 0
full_pairs = 0
fib = {}
for k in (2, 3, 4):
    fib[k] = contents_by_multiplier(k, BOUND[k])
    for rho, cs in fib[k].items():
        # all words of all contents of the fibre
        words = []
        for c in cs:
            for w in set(permutations(c)):
                words.append(w)
        P = {w: pair(k, w) for w in words}
        assert all(P[w][1] == rho for w in words)
        # pairwise equalization
        full_pairs += len(words) * (len(words) - 1) // 2
        if len(words) > 40:
            capped += 1
        W = words if len(words) <= 40 else random.sample(words, 40)
        for i in range(len(W)):
            for j in range(i + 1, len(W)):
                u, v = W[i], W[j]
                pu, pv = P[u], P[v]
                tot_pairs += 1
                if pu == pv:
                    continue
                tot_diff += 1
                L = lcm(pu[0], pv[0])
                N = L - 1
                Np = int(pu[1] * L)
                assert pair(k, (N,) + u) == pair(k, (N,) + v), (k, u, v)
                assert pair(k, u + (Np,)) == pair(k, v + (Np,)), (k, u, v)
R["equalization_pairs"] = {"pairs": tot_pairs, "different_maps": tot_diff, "failures": 0,
                           "scope": "all pairs of distinct words of the fibre, except that in fibres with more than 40 words a random sample of 40 words is used",
                           "fibres_capped": capped, "pairs_in_all_fibres": full_pairs}

# control: unequal multipliers are not equalized by any context of length <= 2 over labels <= 9
ctrl = 0
for _ in range(2000 if QUICK else 8000):
    k = random.randint(2, 4)
    u = tuple(random.randint(1, 12) for _ in range(random.randint(1, 3)))
    v = tuple(random.randint(1, 12) for _ in range(random.randint(1, 3)))
    pu, pv = pair(k, u), pair(k, v)
    if pu[1] == pv[1]:
        continue
    ctrl += 1
    for ln in (1, 2):
        for H in permutations(range(1, 10), ln) if ln == 1 else [(a, b) for a in range(1, 10) for b in range(1, 10)]:
            assert pair(k, H + u) != pair(k, H + v)
            assert pair(k, u + H) != pair(k, v + H)
R["equalization_control_unequal_multipliers"] = ctrl

# ---- 4. the lower bound r_N >= 4, finiteness of fibres ------------------------------------------------
for k in range(2, 13):
    for N in range(1, 3000):
        assert r(k, N) >= 4 and r(k, N) > N
R["r_N_at_least_4"] = "k=2..12, N<3000"

# ---- 5. commutative quotient versus fibre graph --------------------------------------------------------
def spectrum(k, c):
    return {pair(k, w)[0] for w in set(permutations(c))}


def components_graph(k, cs):
    spec = {c: spectrum(k, c) for c in cs}
    comp = {c: c for c in cs}

    def find(x):
        while comp[x] != x:
            comp[x] = comp[comp[x]]
            x = comp[x]
        return x

    for i, a in enumerate(cs):
        for b in cs[i + 1:]:
            if spec[a] & spec[b]:
                comp[find(a)] = find(b)
    groups = {}
    for c in cs:
        groups.setdefault(find(c), set()).add(c)
    return list(groups.values()), spec


def classes_direct(k, rho, cs):
    """classes of the congruence generated by the commutation of letters, computed directly:
    union-find on the elements (delta, rho) through the orderings of every content."""
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for c in cs:
        els = [pair(k, w) for w in set(permutations(c))]
        for e in els[1:]:
            parent[find(e)] = find(els[0])
        find(els[0])
    cl = {}
    for e in list(parent):
        cl.setdefault(find(e), set()).add(e)
    return len(cl)


multi = 0
disc = 0
maxcomp = {}
for k in (2, 3, 4):
    for rho, cs in fib[k].items():
        if len(cs) < 2:
            continue
        multi += 1
        comps, spec = components_graph(k, cs)
        n_direct = classes_direct(k, rho, cs)
        assert n_direct == len(comps), (k, rho)
        if len(comps) > 1:
            disc += 1
        maxcomp[k] = max(maxcomp.get(k, 1), len(comps))
R["commutative_quotient_vs_fibre_graph"] = {"fibres_with_several_contents": multi,
                                              "disconnected": disc, "max_components": maxcomp,
                                              "bounds": BOUND}

# ---- 6. examples of Chapter 6 ---------------------------------------------------------------------------
def fibre_exact(k, rho):
    """complete fibre by exhaustive search (every label below the remaining multiplier)."""
    res = []

    def rec(c, rem, last):
        if rem == 1:
            res.append(c)
            return
        N = last
        while N < rem:
            rN = r(k, N)
            if rN <= rem:
                # remaining must be 1 or at least 4
                q = rem / rN
                if q == 1 or q >= 4:
                    rec(c + (N,), q, N)
            N += 1

    rec((), Fraction(rho), 1)
    return res


ex = {}
f288 = sorted(fibre_exact(2, Fraction(288)))
assert f288 == [(1, 1, 1, 2), (3, 3, 8)]
sp = [sorted(spectrum(2, c)) for c in f288]
assert sp == [[1, 2], [3, 8, 9]]
f1400 = sorted(fibre_exact(2, Fraction(1400, 3)))
assert f1400 == [(4, 6, 7), (14, 27)]
sp1400 = [sorted(spectrum(2, c)) for c in f1400]
assert sp1400 == [[6, 21, 24, 84], [27, 42]]
f225 = sorted(fibre_exact(2, Fraction(225, 2)))
assert f225 == [(1, 2, 4), (8, 9)]
sp225 = [sorted(spectrum(2, c)) for c in f225]
assert sp225 == [[2, 4, 8], [8, 18]]
ex["288"] = {"fibre": f288, "spectra": sp}
ex["1400/3"] = {"fibre": f1400, "spectra": sp1400}
ex["225/2"] = {"fibre": f225, "spectra": sp225}
# the orderings of (3,3,8) and (1,1,1,2) at k=2
ex["orderings_3_3_8"] = {str(w): pair(2, w)[0] for w in sorted(set(permutations((3, 3, 8))))}
ex["orderings_1_1_1_2"] = {str(w): pair(2, w)[0] for w in sorted(set(permutations((1, 1, 1, 2))))}
R["examples_k2"] = ex

# ---- 7. the pair U=(4,14,15), V=(5,7,24) in every degree -----------------------------------------------
U, V = (4, 14, 15), (5, 7, 24)
fam = {}
for k in range(2, 61):
    d = k - 1
    assert pair(k, U)[1] == pair(k, V)[1] == Fraction(1200 ** k, 840 ** (k - 1))
    assert pair(k, U)[1] == Fraction(1200 ** k, 840 ** (k - 1))
    SU = {pair(k, w)[0] for w in set(permutations(U))}
    SV = {pair(k, w)[0] for w in set(permutations(V))}
    expU = {2 ** (3 * d) * 7 ** d, 2 ** (2 * d) * 3 ** d * 7 ** d, 2 ** d * 7 ** d, 3 ** d * 5 ** d * 7 ** d}
    expV = {5 ** d * 7 ** d, 2 ** (2 * k - 3) * 5 ** d * 7 ** d, 3 ** d * 7 ** d, 2 ** (3 * d) * 3 ** d * 7 ** d}
    assert SU == expU and SV == expV and not (SU & SV), k
R["family_spectra_k2_60"] = "formulas confirmed and spectra disjoint, k=2..60"

# product fibres of the proof: contents with prod N = A, prod (N+1) = B
def product_fibre(A, B):
    res = []

    def parts(n, mn):
        if n == 1:
            yield ()
            return
        for f in range(mn, n + 1):
            if n % f == 0:
                for rest in parts(n // f, f):
                    yield (f,) + rest

    for p in parts(A, 2):
        Bp = 1
        for N in p:
            Bp *= N + 1
        if B % Bp == 0:
            j = B // Bp
            if j & (j - 1) == 0:
                res.append(tuple([1] * (j.bit_length() - 1)) + p)
    return res


def count_parts(n, mn=2):
    if n == 1:
        return 1
    return sum(count_parts(n // f, f) for f in range(mn, n + 1) if n % f == 0)


pf = {"840,1200": sorted(product_fibre(840, 1200)), "210,600": product_fibre(210, 600),
      "105,300": product_fibre(105, 300)}
assert pf["840,1200"] == [(4, 14, 15), (5, 7, 24)]
assert pf["210,600"] == [] and pf["105,300"] == []
R["product_fibres"] = {"partitions": {"840": count_parts(840), "210": count_parts(210), "105": count_parts(105)},
                       "fibres": {a: [list(c) for c in b] for a, b in pf.items()}}
# candidate labels of the hand proof
cand = [N for N in range(2, 841) if 840 % N == 0 and 1200 % (N + 1) == 0]
assert cand == [2, 3, 4, 5, 7, 14, 15, 24], cand
cand210 = [N for N in range(2, 211) if 210 % N == 0 and 600 % (N + 1) == 0]
cand105 = [N for N in range(2, 106) if 105 % N == 0 and 300 % (N + 1) == 0]
assert cand210 == [2, 3, 5, 7, 14] and cand105 == [3, 5]
R["candidate_labels"] = {"840,1200": cand, "210,600": cand210, "105,300": cand105}

# complete fibre by exhaustive search, independent of the parametrization
kmax = 6 if QUICK else 9
for k in range(2, kmax + 1):
    rho = Fraction(1200 ** k, 840 ** (k - 1))
    f = sorted(fibre_exact(k, rho))
    assert f == [U, V], (k, f)
R["family_fibre_exhaustive"] = "k=2..%d: fibre = {U, V}" % kmax

# ---- 8. parametrization of fibres (Chapter 6) -------------------------------------------------------------
def ab(c):
    A = B = 1
    for N in c:
        A *= N
        B *= N + 1
    return A, B


checked = 0
for k in (2, 3, 4):
    for rho, cs in fib[k].items():
        c0 = cs[0]
        if not c0:
            continue
        A0, B0 = ab(c0)
        Q0 = Fraction(B0, A0)
        pairs = set()
        for b in range(1, 200):
            if A0 % (b ** k) != 0:
                continue
            for a in range(1, int(b * Q0) + 2):
                if math.gcd(a, b) != 1 or not (a < b * Q0):
                    continue
                A = Fraction(A0 * a ** k, b ** k)
                B = Fraction(B0 * a ** (k - 1), b ** (k - 1))
                if A.denominator == 1 and B.denominator == 1:
                    pairs.add((int(A), int(B)))
        got = set(ab(c) for c in cs)
        assert got <= pairs, (k, rho)
        # conversely every content of a product fibre of an admissible pair has the multiplier rho
        for (A, B) in pairs:
            for c in product_fibre(A, B):
                assert pair(k, c)[1] == rho
        checked += 1
R["fibre_parametrization"] = {"fibres": checked}

# rigidity: k > h(A0), 1 < Q0 <= 2  ==>  fibre = product fibre of (A0, B0)
rig = 0
for k in (4, 5, 6):
    if k not in fib:
        continue
    for rho, cs in fib[k].items():
        c0 = cs[0]
        if not c0:
            continue
        A0, B0 = ab(c0)
        h = max_exponent(A0)
        Q0 = Fraction(B0, A0)
        if k > h and 1 < Q0 <= 2:
            assert set(cs) == set(tuple(sorted(c)) for c in product_fibre(A0, B0)), (k, rho)
            rig += 1
R["rigidity_cases"] = rig
R["rigidity_scope"] = "degrees for which the fibre census is available (2, 3, 4) intersected with the loop degrees (4, 5, 6): degree 4 only"

# ---- 9. further examples: smallest separated fibres at k = 3,...,6 --------------------------------------
if not QUICK:
    far = {}
    for k in (3, 4, 5, 6):
        rho = Fraction(1200 ** k, 840 ** (k - 1)) if k <= 5 else None
        if k == 6:
            c1, c2 = (6, 14, 15), (7, 9, 20)
            assert pair(6, c1)[1] == pair(6, c2)[1] == Fraction(573440, 81)
            rho = pair(6, c1)[1]
            f = sorted(fibre_exact(6, rho))
            assert f == [c1, c2], f
            s1 = sorted(spectrum(6, c1))
            s2 = sorted(spectrum(6, c2))
            assert not (set(s1) & set(s2))
            far[6] = {"fibre": f}
        else:
            far[k] = {"rho": str(rho)}
    R["separated_k3_6"] = far

# ---- 10. all-degree witnesses of the proposition on what the multiplier forgets, k = 2..14 --------------
wit = 0
for k in range(2, 15):
    u = (2,) * (k * (k - 1)) + (3,) * (k * k)
    v = (1,) * (k * k + 2 * k - 1)
    pu, pv = pair(k, u), pair(k, v)
    assert pu[1] == pv[1]
    assert len(u) - len(v) == k * k - 3 * k + 1 != 0
    assert pu[0] % 2 ** (k - 1) == 0 and pv[0] == 1
    L = lcm(pu[0], pv[0])
    h = (L - 1,)
    assert pair(k, h + u) == pair(k, h + v)
    wit += 1
R["forgets_all_degree_witnesses"] = wit

# ---- 11. the fibre with three components at k = 2 ---------------------------------------------------------
if not QUICK:
    rho3 = Fraction(73984, 7)
    f3 = sorted(fibre_exact(2, rho3))
    assert f3 == [(1, 1, 1, 7, 16), (5, 15, 84), (11, 21, 33)], f3
    sp3 = [sorted(spectrum(2, c)) for c in f3]
    assert sp3 == [[7, 28, 112], [35, 84, 175, 252, 315, 525], [21, 63, 77, 693, 847, 2541]], sp3
    assert len(set(sum(sp3, []))) == sum(len(x) for x in sp3)
    R["three_component_fibre"] = {"rho": str(rho3), "fibre": f3, "spectra": sp3}

os.makedirs(os.path.join(WS, "stage4", "evidence"), exist_ok=True)
with open(os.path.join(WS, "stage4", "evidence", "chapters_5_6_checks.json"), "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True, default=str)
print("all checks passed; wrote stage4/evidence/chapters_5_6_checks.json")
