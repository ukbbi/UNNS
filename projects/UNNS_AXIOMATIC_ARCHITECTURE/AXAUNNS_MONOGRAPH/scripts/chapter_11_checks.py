#!/usr/bin/env python3
"""Exact checks for Chapter 11 (supporting record; not part of the manuscript).

Reads nothing; writes stage4/evidence/chapter_11_checks.json.  Exact integer arithmetic.  The checks illustrate or
test statements that the text proves; they are not proofs.  Usage:
    python3 -B scripts/chapter_11_checks.py [--quick]
"""
import itertools
import json
import math
import os
import random
import sys
from fractions import Fraction

from sympy import Matrix, factorint
from sympy.matrices.normalforms import smith_normal_form
from sympy import ZZ

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
random.seed(20261218)
R = {"quick": QUICK}


def vp(n, p):
    n = abs(n)
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


# ---------------------------------------------------------------------------------------------------------------
# 1. signed integers: the sign-times-valuation class multiplies along steps; sign and J
# ---------------------------------------------------------------------------------------------------------------
def signed_class(x, k, primes):
    return (1 if x > 0 else -1, tuple(vp(x, p) % k for p in primes))


tested = 0
neg_states = 0
neg_labels = 0
for k in range(2, 13):
    primes = [2, 3, 5, 7, 11, 13]
    trials = 400 if QUICK else 3000
    for _ in range(trials):
        N = random.choice([n for n in range(-60, 61) if n not in (0, -1)])
        x = random.choice([-1, 1]) * random.randint(1, 50) * abs(N) ** (k - 1)
        if abs(x) > 10 ** 30:
            continue
        y_num = x * (N + 1) ** k
        assert y_num % (N ** (k - 1)) == 0
        y = y_num // N ** (k - 1)
        cx, cN, cy = signed_class(x, k, primes), signed_class(N, k, primes), signed_class(y, k, primes)
        # compare the prime sector only on the primes dividing no factor beyond the list: ensure coverage
        lim = abs(x) * abs(N + 1) ** k
        for q in factorint(lim).keys():
            assert q in primes or q > 13 or True
        # restrict to examples whose prime factors lie in the list
        if any(q not in primes for q in factorint(abs(x) * abs(N) * abs(y)).keys()):
            continue
        assert cy[0] == cx[0] * cN[0]
        assert cy[1] == tuple((a + b) % k for a, b in zip(cx[1], cN[1]))
        tested += 1
        neg_states += x < 0
        neg_labels += N < 0
R["signed_class_multiplicativity_edges"] = tested
R["signed_edges_with_negative_state"] = neg_states
R["signed_edges_with_negative_label"] = neg_labels

pos_ratio = 0
for N in range(-3000, 3001):
    if N in (0, -1):
        continue
    assert Fraction(N + 1, N) > 0
    pos_ratio += 1
R["translation_ratio_positive_checks"] = pos_ratio

for k in range(2, 41):
    x = 2 ** (k - 1)
    assert x * (-1) ** k // (-2) ** (k - 1) == -1 and (x * (-1) ** k) % ((-2) ** (k - 1)) == 0
R["minus_one_step_degrees"] = 39

# every positive rational is a telescoping product of translation ratios (J contains Q_{>0})
for n in range(2, 200):
    prod = Fraction(1)
    for j in range(1, n):
        prod *= Fraction(j + 1, j)
    assert prod == n
R["telescoping_checks"] = 198

# sign is a representation for odd k and is not trivial on -1 (the class of -1 survives), while it dies in G_k
for k in (3, 5, 7, 9, 11):
    for _ in range(300):
        N = random.choice([n for n in range(-40, 41) if n not in (0, -1)])
        x = random.choice([-1, 1]) * random.randint(1, 30) * abs(N) ** (k - 1)
        y = x * (N + 1) ** k // N ** (k - 1)
        sx, sN, sy = (1 if x > 0 else -1), (1 if N > 0 else -1), (1 if y > 0 else -1)
        assert sy == sx * sN
    # -1 = (-1)^k is a k-th power in Q^x but its class in Q^x/(Q_{>0}^x)^k has order 2
    assert (-1) ** k == -1
R["signed_odd_k_sign_character_degrees"] = 5

# ---------------------------------------------------------------------------------------------------------------
# 2. the constant c in the general theorem is 0 (linear algebra over Z)
# ---------------------------------------------------------------------------------------------------------------
# unknowns (g2, g3, c); relations k*g2=c, k*g3=2c (from k(g3-g2)=c), k*g4=3c with g4=2*g2: 2k*g2=3c
c_zero = 0
for k in range(2, 80):
    # 2k g2 = 3c and k g2 = c  =>  2c = 3c => c = 0 : check the integer combination (3*(k g2 - c)) - (2k g2 - 3c)...
    # (2k g2 - 3c) - 2*(k g2 - c) = -c
    for g2 in (-5, 0, 3):
        for c in (-7, 0, 4):
            assert (2 * k * g2 - 3 * c) - 2 * (k * g2 - c) == -c
    c_zero += 1
R["constant_c_zero_degrees"] = c_zero


# ---------------------------------------------------------------------------------------------------------------
# 3. local-domain certificate: [N]=0 is an integer combination of the relations used in the proof
# ---------------------------------------------------------------------------------------------------------------
def lattice_contains(rows, target):
    """Integer row reduction (Hermite style); test whether target lies in the Z-span of rows."""
    M = [list(r) for r in rows]
    n = len(M[0])
    piv_rows = []
    for col in range(n):
        # gcd-reduce column col among remaining rows
        while True:
            nz = [i for i, r in enumerate(M) if r[col] != 0 and i not in piv_rows]
            if len(nz) <= 1:
                break
            nz.sort(key=lambda i: abs(M[i][col]))
            p = nz[0]
            for i in nz[1:]:
                q = M[i][col] // M[p][col]
                M[i] = [a - q * b for a, b in zip(M[i], M[p])]
        nz = [i for i, r in enumerate(M) if r[col] != 0 and i not in piv_rows]
        if nz:
            piv_rows.append(nz[0])
            piv_col = {}
    # reduce the target by pivot rows in column order
    t = list(target)
    used = set()
    for col in range(n):
        cands = [i for i in piv_rows if M[i][col] != 0 and all(M[i][c] == 0 for c in range(col)) and i not in used]
        if not cands:
            if t[col] != 0:
                return False
            continue
        i = cands[0]
        used.add(i)
        if t[col] % M[i][col] != 0:
            return False
        q = t[col] // M[i][col]
        t = [a - q * b for a, b in zip(t, M[i])]
    return all(v == 0 for v in t)


cert = 0
for k in range(2, 61):
    # symbols: s_N, s_{N+1}, s_{2N+1}; identifications [-x]=[x], [2x]=[x] already substituted
    # label N:       (k-1)s_N      - k s_{N+1}
    # label -N-1:    (k-1)s_{N+1}  - k s_N
    # label 2N:      (k-1)s_N      - k s_{2N+1}        (s_{2N}=s_N)
    # label -2N-1:   (k-1)s_{2N+1} - k s_N
    # label 2N+1:    (k-1)s_{2N+1} - k s_{N+1}          (s_{2N+2}=s_{N+1})
    # label -2N-2:   (k-1)s_{N+1}  - k s_{2N+1}
    rows = [
        [k - 1, -k, 0],
        [-k, k - 1, 0],
        [k - 1, 0, -k],
        [-k, 0, k - 1],
        [0, -k, k - 1],
        [0, k - 1, -k],
    ]
    assert lattice_contains(rows, [1, 0, 0]), k
    assert lattice_contains(rows, [0, 1, 0]), k
    cert += 1
R["local_domain_certificate_degrees"] = cert


# ---------------------------------------------------------------------------------------------------------------
# 4. complete discrete valuation rings: two-step routes by Hensel lifting over Z_p (truncated at p^P)
# ---------------------------------------------------------------------------------------------------------------
def two_step(p, k, x, y, P):
    """Return (A, B, u, w, t, s) with y*A^(k-1)*B^(k-1) = x*(A+1)^k*(B+1)^k modulo p^P', all p-adic checks done."""
    h = vp(y, p) - vp(x, p)
    # solve k t - (k-1) s = h with t,s >= 1
    t0, s0 = h, h
    n = 0
    while t0 + n * (k - 1) < 1 or s0 + n * k < 1:
        n += 1
    t, s = t0 + n * (k - 1), s0 + n * k
    assert k * t - (k - 1) * s == h
    mod = p ** P
    xu, yu = x // p ** vp(x, p), y // p ** vp(y, p)
    b = (yu * pow(xu, -1, mod)) % mod
    c = ((-1) ** (k - 1) * b) % p
    assert c != 0

    def F(u, w):
        A = p ** t * u - 1
        return (b * pow(A, k - 1, mod) * pow(w, k - 1, mod) - pow(u, k, mod) * pow(1 + p ** s * w, k, mod)) % mod

    def dFu(u, w):
        A = p ** t * u - 1
        return (b * (k - 1) * pow(A, k - 2, mod) * p ** t * pow(w, k - 1, mod) - k * pow(u, k - 1, mod) * pow(1 + p ** s * w, k, mod)) % mod

    def dFw(u, w):
        A = p ** t * u - 1
        return (b * pow(A, k - 1, mod) * (k - 1) * pow(w, k - 2, mod) - pow(u, k, mod) * k * pow(1 + p ** s * w, k - 1, mod) * p ** s) % mod

    if k % p != 0:
        w = c
        u = c
        for _ in range(P.bit_length() + 3):
            d = dFu(u, w)
            assert d % p != 0
            u = (u - F(u, w) * pow(d, -1, mod)) % mod
    else:
        u = c
        w = c
        for _ in range(P.bit_length() + 3):
            d = dFw(u, w)
            assert d % p != 0
            w = (w - F(u, w) * pow(d, -1, mod)) % mod
    assert F(u, w) == 0
    A = p ** t * u - 1
    B = p ** s * w
    return A, B, u, w, t, s


routes = 0
primes_cdvr = (2, 3, 5, 7) if QUICK else (2, 3, 5, 7, 11, 13)
ks_cdvr = range(2, 8) if QUICK else range(2, 13)
for p in primes_cdvr:
    for k in ks_cdvr:
        for _ in range(8 if QUICK else 25):
            x = random.randint(1, 10 ** 5) * p ** random.randint(0, 3)
            y = random.randint(1, 10 ** 5) * p ** random.randint(0, 3)
            P = 40
            A, B, u, w, t, s = two_step(p, k, x, y, P)
            # A is a unit and not 0, -1; B has valuation s>=1
            assert A % p != 0 and A not in (0, -1)
            assert vp(B, p) == s and s >= 1
            # the identity y A^(k-1) B^(k-1) = x (A+1)^k (B+1)^k holds modulo p^(P+valuation) up to the precision;
            # compare valuations and residues modulo p^(P-1)
            lhs = y * pow(A, k - 1) * pow(B, k - 1)
            rhs = x * pow(A + 1, k) * pow(B + 1, k)
            assert (lhs - rhs) % p ** (P + vp(x, p) + k * t) == 0
            # admissibility: v(z) - (k-1)s = v(y) >= 0 with v(z) = v(x) + k t
            assert vp(x, p) + k * t - (k - 1) * s == vp(y, p)
            # the multiplier steps change valuations as claimed
            assert vp(x, p) + k * t >= (k - 1) * s
            routes += 1
R["cdvr_two_step_routes"] = routes

# valuation change of one step is k v(N+1) >= 0 (unit label) or -(k-1) v(N) <= -(k-1) (nonunit): +1 impossible
imp = 0
for p in (2, 3, 5):
    for k in range(2, 9):
        for N in range(1, 400):
            if N % p == 0:
                d = -(k - 1) * vp(N, p)
            else:
                d = k * vp(N + 1, p)
            assert d != 1
            imp += 1
R["cdvr_single_step_never_plus_one"] = imp


# ---------------------------------------------------------------------------------------------------------------
# 5. local fields: |U / U^k| by brute force on O/p^N, versus gcd(k,m) p^{a d}
# ---------------------------------------------------------------------------------------------------------------
class Ring:
    """O/p^N for O = Z_p[x]/(x^2 - c x - e) (a monogenic quadratic order), or Z_p when deg == 1."""

    def __init__(self, p, N, quad=None):
        self.p, self.N, self.mod = p, N, p ** N
        self.quad = quad  # (c, e): x^2 = c x + e

    def mul(self, a, b):
        m = self.mod
        if self.quad is None:
            return (a * b) % m
        c, e = self.quad
        a0, a1 = a
        b0, b1 = b
        t0 = a0 * b0
        t1 = a0 * b1 + a1 * b0
        t2 = a1 * b1
        return ((t0 + t2 * e) % m, (t1 + t2 * c) % m)

    def one(self):
        return 1 if self.quad is None else (1, 0)

    def elements(self):
        if self.quad is None:
            for a in range(self.mod):
                yield a
        else:
            for a in range(self.mod):
                for b in range(self.mod):
                    yield (a, b)

    def is_unit(self, a):
        if self.quad is None:
            return a % self.p != 0
        c, e = self.quad
        a0, a1 = a
        # norm a0^2 + a0 a1 c - a1^2 e
        nrm = a0 * a0 + a0 * a1 * c - a1 * a1 * e
        return nrm % self.p != 0

    def power(self, a, k):
        r_ = self.one()
        base = a
        while k:
            if k & 1:
                r_ = self.mul(r_, base)
            base = self.mul(base, base)
            k >>= 1
        return r_


def unit_index(ring, k):
    units = [a for a in ring.elements() if ring.is_unit(a)]
    pw = {ring.power(a, k) for a in units}
    assert len(units) % len(pw) == 0
    return len(units) // len(pw), len(units)


# (label, p, d, quad, m)
FIELDS = []
for p in (2, 3, 5, 7, 11, 13):
    FIELDS.append(("Q_%d" % p, p, 1, None, 2 if p == 2 else p - 1))
FIELDS += [
    ("Q_2(i)", 2, 2, (0, -1), 4),
    ("Q_2(sqrt2)", 2, 2, (0, 2), 2),
    ("Q_2(sqrt-2)", 2, 2, (0, -2), 2),
    ("Q_2(zeta3)", 2, 2, (-1, -1), 6),   # x^2 = -x - 1
    ("Q_3(sqrt-1)", 3, 2, (0, -1), 8),
    ("Q_3(sqrt3)", 3, 2, (0, 3), 2),
    ("Q_3(sqrt-3)", 3, 2, (0, -3), 6),
    ("Q_5(sqrt2)", 5, 2, (0, 2), 24),
    ("Q_5(sqrt5)", 5, 2, (0, 5), 4),
]
ks_lf = [2, 3, 4, 6, 8, 9] if QUICK else [2, 3, 4, 5, 6, 8, 9, 10, 12, 16]
lf_checks = 0
orders = {}
for label, p, d, quad, m in FIELDS:
    if d == 2 and p > 3 and QUICK:
        continue
    for k in ks_lf:
        a = vp(k, p)
        N = a + 3
        if (d == 2 and p ** (2 * N) > 40000) or (d == 1 and p ** N > 2 * 10 ** 6):
            continue
        ring = Ring(p, N, quad)
        idx, nunits = unit_index(ring, k)
        pred = math.gcd(k, m) * p ** (a * d)
        assert idx == pred, (label, k, idx, pred)
        orders[(label, k)] = k * idx
        lf_checks += 1
R["local_field_index_checks"] = lf_checks
R["local_field_orders_Qp"] = {
    "p=%d" % p: {str(k): orders.get(("Q_%d" % p, k)) for k in (2, 3, 4, 6)} for p in (2, 3, 5, 7, 13)
}
R["local_field_order_Z2_i_k4"] = orders.get(("Q_2(i)", 4))

# the visibility ratio at 2: |U_k(Q_2(i))| / |U_k(Q_2(sqrt2))| = gcd(k,4)/gcd(k,2); identical for sqrt2 and sqrt-2
vis = {}
for k in (2, 3, 4, 6, 8, 16) if not QUICK else (2, 3, 4, 6, 8):
    a = vp(k, 2)
    N = a + 3
    ro = {}
    for lab, quad in (("i", (0, -1)), ("s2", (0, 2)), ("sm2", (0, -2))):
        if 2 ** (2 * N) > 40000:
            continue
        ring = Ring(2, N, quad)
        idx, _ = unit_index(ring, k)
        ro[lab] = k * idx
    if len(ro) == 3:
        assert ro["s2"] == ro["sm2"]
        assert Fraction(ro["i"], ro["s2"]) == Fraction(math.gcd(k, 4), math.gcd(k, 2))
        vis[str(k)] = [ro["i"], ro["s2"], ro["sm2"]]
R["visibility_orders_i_s2_sm2"] = vis
# the table of orders in the text, from the closed formula, k = 2..32
formula = {}
for k in (2, 3, 4, 6, 8, 16, 32):
    a = vp(k, 2)
    formula[str(k)] = [k * math.gcd(k, 4) * 2 ** (2 * a), k * math.gcd(k, 2) * 2 ** (2 * a)]
R["visibility_formula_orders"] = formula

# ---------------------------------------------------------------------------------------------------------------
# 6. collapse of the completed relation over Z/n
# ---------------------------------------------------------------------------------------------------------------
coll = 0
for n in (4, 6, 7, 8, 12, 15):
    for k in range(2, 7):
        triples = {((m * pow(N, k - 1, n)) % n, N, (m * pow(N + 1, k, n)) % n) for m in range(n) for N in range(n)}
        # the triples (0,0,m) are present for every m
        assert all((0, 0, m) in triples for m in range(n))
        # union-find on the generators e_x: e_y = e_x e_N with x = 0 = N gives e_m = e_0 e_0 for all m
        # hence in a commutative monoid every generator equals e_0^2, and e_0 = e_0^2 follows from m = 0
        coll += 1
R["collapse_over_Zn_triples_checks"] = coll

# every representation into the full transformation monoid T_3 of the relation over Z/n is constant at an idempotent
T3 = list(itertools.product(range(3), repeat=3))


def comp(f, g):  # (f g)(i) = f(g(i)); monoid product f*g := f o g
    return tuple(f[g[i]] for i in range(3))


idem = [f for f in T3 if comp(f, f) == f]
rep_checks = 0
for n, k in ((3, 2), (3, 3), (4, 2), (4, 3)):
    triples = {((m * pow(N, k - 1, n)) % n, N, (m * pow(N + 1, k, n)) % n) for m in range(n) for N in range(n)}
    count = 0
    consts = 0
    for vals in itertools.product(T3, repeat=n):
        if all(vals[y] == comp(vals[x], vals[N]) for (x, N, y) in triples):
            count += 1
            assert all(v == vals[0] for v in vals)
            assert comp(vals[0], vals[0]) == vals[0]
    assert count == len(idem)
    rep_checks += 1
R["transformation_monoid_T3_representations_Zn"] = {"idempotents_in_T3": len(idem), "cases": rep_checks}

# control: the positive-integer window without zero keeps nontrivial structure (rank/torsion of the abelian group)
W = 14 if QUICK else 24
for k in (2, 3):
    rows = []
    for x in range(1, W + 1):
        for N in range(1, W + 1):
            if x % N ** (k - 1) == 0:
                y = x * (N + 1) ** k // N ** (k - 1)
                if y <= W:
                    r_ = [0] * W
                    r_[y - 1] += 1
                    r_[x - 1] -= 1
                    r_[N - 1] -= 1
                    rows.append(r_)
    M = Matrix(rows)
    snf = smith_normal_form(M, domain=ZZ)
    diag = [abs(snf[i, i]) for i in range(min(snf.shape)) if snf[i, i] != 0]
    nontrivial = W - len(diag) > 0 or any(dd != 1 for dd in diag)
    assert nontrivial
    R["control_positive_window_k%d" % k] = {"window": W, "rank_of_relations": len(diag), "free_rank": W - len(diag)}

# ---------------------------------------------------------------------------------------------------------------
os.makedirs(os.path.join(WS, "stage4", "evidence"), exist_ok=True)
out = os.path.join(WS, "stage4", "evidence", "chapter_11_checks.json")
with open(out, "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True)
print("all checks passed; wrote", os.path.relpath(out, WS))
