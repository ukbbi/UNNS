#!/usr/bin/env python3
"""Checks for Chapter 16 (supporting record; not part of the manuscript).

Reads nothing; writes stage4/evidence/chapter_16_checks.json.  The checks test statements that the text proves or
cites; they are not proofs, and nothing here tests Schanuel's conjecture.  Entries are marked EXACT (integer or
rational arithmetic) or NUMERICAL (multiprecision floating point).  Usage:
    python3 -B scripts/chapters_16_checks.py [--quick]
"""
import itertools
import json
import math
import os
import random
import sys
from fractions import Fraction

import mpmath
import sympy
from sympy import Matrix, factorint

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
random.seed(20261220)
R = {"quick": QUICK}


def r_mult(N, k):
    return Fraction((N + 1) ** k, N ** (k - 1))


def valuation_matrix(Qs):
    primes = sorted({p for q in Qs for p in list(factorint(q.numerator)) + list(factorint(q.denominator))})
    rows = []
    for p in primes:
        row = []
        for q in Qs:
            v = 0
            n, d = q.numerator, q.denominator
            while n % p == 0:
                n //= p
                v += 1
            while d % p == 0:
                d //= p
                v -= 1
            row.append(v)
        rows.append(row)
    return primes, Matrix(rows) if rows else Matrix(0, len(Qs), [])


def rank_mod(M, ell):
    """Rank over F_ell by Gaussian elimination on a list of lists of ints (EXACT)."""
    A = [[int(x) % ell for x in row] for row in M.tolist()]
    rk = 0
    ncols = len(A[0]) if A else 0
    for c in range(ncols):
        piv = next((i for i in range(rk, len(A)) if A[i][c]), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][c], -1, ell)
        A[rk] = [(x * inv) % ell for x in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % ell for x, y in zip(A[i], A[rk])]
        rk += 1
    return rk


def certificate(Qs):
    """Exact rank certificate: nonzero minor, verified kernel vectors; returns rank r."""
    primes, V = valuation_matrix(Qs)
    n = len(Qs)
    r = V.rank()
    # nonzero r x r minor
    found = False
    rows_idx = list(range(V.rows))
    cols_idx = list(range(n))
    if r == 0:
        found = True
    else:
        # use the pivot columns and a row subset from the row echelon form of the transpose
        _, pivcols = V.rref()
        sub = V[:, list(pivcols)]
        _, pivrows = sub.T.rref()
        minor = sub.extract(list(pivrows), list(range(len(pivcols))))
        assert minor.det() != 0
        found = True
    # kernel vectors verified by the product identity prod Q_i^{c_i} = 1
    kern = V.nullspace()
    assert len(kern) == n - r
    for v in kern:
        den = math.lcm(*[int(x.q) for x in v]) if len(v) else 1
        c = [int(x * den) for x in v]
        prod = Fraction(1)
        for qi, ci in zip(Qs, c):
            prod *= qi ** ci
        assert prod == 1
    # independence of the kernel basis
    if kern:
        assert Matrix.hstack(*kern).rank() == len(kern)
    return r, n, found


# ----------------------------------------------------------------------------------------------------------
# 16.1 multiplier in logarithmic form (EXACT) and the convergence inequalities (NUMERICAL)
cnt = 0
for _ in range(300 if not QUICK else 60):
    k = random.randint(2, 6)
    w = [random.randint(1, 40) for _ in range(random.randint(1, 8))]
    A = math.prod(w)
    Q = Fraction(1)
    rho = Fraction(1)
    for N in w:
        Q *= 1 + Fraction(1, N)
        rho *= r_mult(N, k)
    assert rho == A * Q ** k
    cnt += 1
R["multiplier_log_form_EXACT"] = cnt
mpmath.mp.dps = 40
for N in range(1, 301):
    u = mpmath.mpf(1) / N
    assert u * mpmath.log(2) <= mpmath.log(1 + u) <= u
R["convergence_inequality_NUMERICAL"] = "u log 2 <= log(1+u) <= u for u = 1/N, N = 1..300 at 40 digits"

# ----------------------------------------------------------------------------------------------------------
# 16.2 rank certificates (EXACT)
fam = {}
fam["3/2,4/3"] = [Fraction(3, 2), Fraction(4, 3)]
fam["2,3/2,4/3"] = [Fraction(2), Fraction(3, 2), Fraction(4, 3)]
fam["Fermat factors j<=6"] = [1 + Fraction(1, 2 ** (2 ** (j - 1))) for j in range(1, 7)]
fam["(N+1)/N, N<=30"] = [Fraction(N + 1, N) for N in range(1, 31)]
fam["1+2^-j, j<=20"] = [1 + Fraction(1, 2 ** j) for j in range(1, 21)]
fam["1+3^-j, j<=12"] = [1 + Fraction(1, 3 ** j) for j in range(1, 13)]
fam["1+2^-j and 1+3^-j, j<=8"] = [1 + Fraction(1, 2 ** j) for j in range(1, 9)] + [1 + Fraction(1, 3 ** j) for j in range(1, 9)]
expected = {"3/2,4/3": (2, 2), "2,3/2,4/3": (3, 2), "Fermat factors j<=6": (6, 6), "(N+1)/N, N<=30": (30, 11),
            "1+2^-j, j<=20": (20, 20), "1+3^-j, j<=12": (12, 12), "1+2^-j and 1+3^-j, j<=8": (16, 14)}
tab = {}
for name, Qs in fam.items():
    r, n, ok = certificate(Qs)
    assert ok and (n, r) == expected[name], (name, n, r)
    tab[name] = [n, r]
R["rank_table_EXACT"] = tab
# the two relations of the joint family
assert Fraction(9, 8) * Fraction(4, 3) == Fraction(3, 2) and Fraction(9, 8) * Fraction(10, 9) == Fraction(5, 4)
# rank 11 = number of primes up to 31
assert len(list(sympy.primerange(2, 32))) == 11
# random families (N <= 40)
cnt = 0
ranks = []
for _ in range(60 if QUICK else 200):
    n = random.randint(3, 12)
    Qs = [Fraction(N + 1, N) for N in (random.randint(1, 40) for _ in range(n))]
    r, nn, ok = certificate(Qs)
    assert ok
    ranks.append(r)
    cnt += 1
R["random_rank_certificates_EXACT"] = {"families": cnt, "rank_range": [min(ranks), max(ranks)]}

# ----------------------------------------------------------------------------------------------------------
# 16.3 observation of finite rational data (EXACT)
D2 = [2 ** i for i in range(1, 13)]
primes = list(sympy.primerange(2, 400))
cnt = 0
for _ in range(500 if not QUICK else 100):
    x = Fraction(random.randint(1, 3000), random.randint(1, 3000))
    y = Fraction(random.randint(1, 3000), random.randint(1, 3000))
    if x == y:
        continue
    px, _ = valuation_matrix([x, y])
    _, V = valuation_matrix([x, y])
    diffs = [int(V[i, 0] - V[i, 1]) for i in range(V.rows)]
    assert any(d != 0 for d in diffs)
    # some degree in D2 (powers of two up to 4096) separates: |d| < 4096 for these ranges
    assert any(any(d % k != 0 for d in diffs) for k in D2)
    cnt += 1
R["powers_of_two_up_to_4096_separate_sampled_rationals_EXACT"] = cnt   # finite illustration of the unbounded-family theorem, which is proved in the text
# finite family blindness: x and x z^K have the same classes at every degree dividing K
cnt = 0
for _ in range(300):
    fam_k = random.sample(range(2, 15), random.randint(1, 3))
    K = math.lcm(*fam_k)
    x = Fraction(random.randint(1, 50), random.randint(1, 50))
    z = Fraction(random.randint(1, 20), random.randint(1, 20))
    y = x * z ** K
    _, V = valuation_matrix([x, y])
    for k in fam_k:
        for i in range(V.rows):
            assert (V[i, 0] - V[i, 1]) % k == 0
    cnt += 1
R["finite_family_blindness_EXACT"] = cnt
# a finite family of degrees conceals any finite rank: Q_i = p_i^K  (EXACT)
cnt = 0
for _ in range(100):
    fam_k = random.sample(range(2, 30), random.randint(1, 4))
    K = math.lcm(*fam_k)
    n = random.randint(1, 6)
    ps = list(sympy.primerange(2, 60))[:n]
    Qs = [Fraction(p) ** K for p in ps]
    _, V = valuation_matrix(Qs)
    assert V == K * sympy.eye(n) and V.rank() == n
    for k in fam_k:
        assert all(int(V[i, j]) % k == 0 for i in range(V.rows) for j in range(V.cols))
    cnt += 1
R["finite_degrees_conceal_rank_EXACT"] = cnt
# rank mod ell: r_ell <= r, equality for primes not dividing a nonzero r x r minor; counterexample Q = 4
cnt = 0
for _ in range(60 if QUICK else 150):
    n = random.randint(2, 7)
    Qs = [Fraction(random.randint(1, 60), random.randint(1, 60)) for _ in range(n)]
    primes_P, V = valuation_matrix(Qs)
    if V.rows == 0:
        continue
    r = V.rank()
    bad = set()
    if r:
        # all r x r minors: collect primes dividing some nonzero minor with gcd structure -> use gcd of all nonzero r x r minors
        g = 0
        for rs in itertools.combinations(range(V.rows), r):
            for cs in itertools.combinations(range(n), r):
                m = int(V.extract(list(rs), list(cs)).det())
                g = math.gcd(g, abs(m))
        bad = set(factorint(g)) if g > 1 else set()
    for ell in sympy.primerange(2, 120):
        rl = rank_mod(V, ell)
        assert rl <= r
        if ell not in bad:
            assert rl == r, (Qs, ell)
        cnt += 1
R["rank_mod_ell_EXACT"] = cnt
_, V4 = valuation_matrix([Fraction(4)])
assert V4.rank() == 1 and rank_mod(V4, 2) == 0
R["rank_mod_ell_counterexample_EXACT"] = "Q = 4: r = 1, r_2 = 0"

# ----------------------------------------------------------------------------------------------------------
# 16.4 the pair (2, L'): exact growth ratio and telescoping (EXACT)
a = [2 * 4 ** (m - 1) for m in range(1, 45)]
for m in range(1, 43):
    s_m = sum(a[:m])
    assert s_m == 2 * (4 ** m - 1) // 3
    assert Fraction(a[m], s_m) == Fraction(3 * 4 ** m, 4 ** m - 1)
    assert a[m] > a[m - 1]
for J in range(1, 13):
    P = Fraction(1)
    for j in range(1, J + 1):
        P *= 1 + Fraction(1, 2 ** (2 ** (j - 1)))
    assert P == 2 * (1 - Fraction(1, 2 ** (2 ** J)))
R["pair_two_EXACT"] = "a_{m+1}/s_m = 3*4^m/(4^m-1) for m <= 42; prod_{j<=J}(1+2^{-2^{j-1}}) = 2(1-2^{-2^J}) for J <= 12"

# ----------------------------------------------------------------------------------------------------------
# 16.7 the independent pair: closed forms and relations (NUMERICAL; interval arithmetic), truncated products (tail bound)
mpmath.mp.dps = 50
J = 20000 if not QUICK else 3000
P1 = mpmath.mpf(1)
P2 = mpmath.mpf(1)
for j in range(1, J + 1):
    P1 *= 1 + mpmath.mpf(1) / j ** 2
    P2 *= 1 + mpmath.mpf(1) / (2 * j - 1) ** 2
C = mpmath.sinh(mpmath.pi) / mpmath.pi
Cp = mpmath.cosh(mpmath.pi / 2)
# The truncated products do NOT agree with the closed forms to 50 digits: the omitted tail is bounded analytically.
# The omitted product minus one is at most exp(sum_{j>J} 1/N_j) - 1 <= 2 * sum <= 2/J (relative); allow 3/J.
assert 0 < C - P1 < 3 * C / J
assert 0 < Cp - P2 < 3 * Cp / J
# The algebraic relations are evaluated at 50-digit working precision with interval arithmetic (enclosures contain 0).
iv = mpmath.iv
iv.dps = 50


def isinh(x):
    return (iv.exp(x) - iv.exp(-x)) / 2


def icosh(x):
    return (iv.exp(x) + iv.exp(-x)) / 2


ipi = iv.pi
iu = iv.exp(ipi / 2)
iw = iv.exp(ipi)
iC = isinh(ipi) / ipi
iCp = icosh(ipi / 2)
rel1 = iu ** 2 - 2 * iCp * iu + 1
rel2 = ipi - (iu ** 2 - iu ** -2) / (2 * iC)
rel3 = iw ** 2 - 2 * ipi * iC * iw - 1
for rel in (rel1, rel2, rel3):
    assert rel.a <= 0 <= rel.b and (rel.b - rel.a) < mpmath.mpf(10) ** -40
# scaled squares C_d = d/(2 pi) (u_d - 1/u_d), u_d^d = e^pi, C_1/C_2 = C'
for d in range(1, 13):
    ud = iv.exp(ipi / d)
    Cd = isinh(ipi / d) / (ipi / d)
    r1 = Cd - d * (ud - 1 / ud) / (2 * ipi)
    r2 = ud ** d - iw
    for rel in (r1, r2):
        assert rel.a <= 0 <= rel.b and (rel.b - rel.a) < mpmath.mpf(10) ** -40
C2 = isinh(ipi / 2) / (ipi / 2)
rel = iC / C2 - iCp
assert rel.a <= 0 <= rel.b and (rel.b - rel.a) < mpmath.mpf(10) ** -40
# EXACT symbolic: R(X) = X^(b-a) (X^(2a)-1)/(X^(2b)-1) is nonconstant for a != b (pairs d != e <= 10)
X = sympy.symbols("X")
cnt = 0
for d in range(1, 11):
    for e in range(1, 11):
        if d == e:
            continue
        m = math.lcm(d, e)
        a_, b_ = m // d, m // e
        Rf = sympy.cancel(X ** (b_ - a_) * (X ** (2 * a_) - 1) / (X ** (2 * b_) - 1))
        assert sympy.diff(Rf, X) != 0
        cnt += 1
R["scaled_squares_nonconstant_R_EXACT"] = cnt
R["independent_pair_NUMERICAL"] = {
    "J": J,
    "truncated_product_gap": "closed form minus truncated product is positive and below 3/J relative (analytic tail bound); not a 50-digit agreement",
    "sinh(pi)/pi": mpmath.nstr(C, 20), "cosh(pi/2)": mpmath.nstr(Cp, 20),
    "relations": "u^2 - 2 C' u + 1 = 0; pi = (u^2 - u^-2)/(2C); w^2 - 2 pi C w - 1 = 0 (u = e^{pi/2}, w = e^pi); C_d = d (u_d - 1/u_d)/(2 pi), u_d^d = e^pi (d <= 12); C_1/C_2 = C'; each evaluated with 50-digit interval arithmetic, enclosure width < 1e-40 and containing 0",
    "note": "the algebraic-independence proof does not rely on any numerical value"}
# admissibility of the schedules N_j = j^2 and N_j = (2j-1)^2 is replayed step by step in scripts/chapters_12_13_checks.py (schedule embedding)

# ----------------------------------------------------------------------------------------------------------
# 16.9 complementary selections: prod_{j<=J} over S times over the complement = 2(1-2^{-2^J}) (EXACT)
cnt = 0
for mask in range(2 ** 10):
    LS = Fraction(1)
    LC = Fraction(1)
    for j in range(1, 11):
        f = 1 + Fraction(1, 2 ** (2 ** (j - 1)))
        if mask >> (j - 1) & 1:
            LS *= f
        else:
            LC *= f
    assert LS * LC == 2 * (1 - Fraction(1, 2 ** (2 ** 10)))
    cnt += 1
R["complementary_selections_EXACT"] = cnt
# replay of the raw history H_k (EXACT): the same full integer identity as in Chapter 15: x = 2^v * B^k, with B the accumulated odd product
cnt = 0
for k in range(2, 8):
    x = 1
    sigma = 0
    B = 1
    s_acc = 0
    for jj in range(1, 7):
        a_j = 2 ** (jj - 1)
        N = 2 ** a_j
        while x % N ** (k - 1) != 0:     # label-one padding until the label is admissible
            x *= 2 ** k
            sigma += 1
        assert x % N ** (k - 1) == 0      # admissibility before the step
        x_new = x * (N + 1) ** k // N ** (k - 1)
        assert x_new * N ** (k - 1) == x * (N + 1) ** k   # exact multiplier identity, no rounding
        x = x_new
        B *= N + 1
        s_acc += a_j
        v = k * sigma - (k - 1) * s_acc
        assert v >= 0 and x == (2 ** v) * B ** k
        cnt += 1
R["raw_history_integer_identity_EXACT"] = cnt

os.makedirs(os.path.join(WS, "stage4", "evidence"), exist_ok=True)
out = os.path.join(WS, "stage4", "evidence", "chapter_16_checks.json")
with open(out, "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True)
print("all checks passed; wrote", os.path.relpath(out, WS))
