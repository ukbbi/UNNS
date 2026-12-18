#!/usr/bin/env python3
"""Exact checks for Chapters 7 and 8 (supporting record; not part of the manuscript).

Reads nothing; writes stage4/evidence/chapters_7_8_checks.json.  Exact integer and rational arithmetic.
The checks illustrate or test statements that the text proves; they are not proofs.  Usage:
    python3 -B scripts/chapters_7_8_checks.py [--quick]
"""
import json
import math
import os
import random
import sys
from fractions import Fraction
from itertools import product, permutations

from sympy import factorint, Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
QUICK = "--quick" in sys.argv
random.seed(20261216)
R = {"quick": QUICK}


def r(k, N):
    return Fraction((N + 1) ** k, N ** (k - 1))


def lcm(a, b):
    return a * b // math.gcd(a, b)


def vp(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


def eta(k, n):
    return tuple(sorted((p, e % k) for p, e in factorint(n).items() if e % k))


def eta_add(k, a, b):
    d = dict(a)
    for p, e in b:
        d[p] = (d.get(p, 0) + e) % k
    return tuple(sorted((p, e) for p, e in d.items() if e))


def step(k, x, N):
    """x perp_k N, or None when N^(k-1) does not divide x."""
    if x % N ** (k - 1):
        return None
    return x // N ** (k - 1) * (N + 1) ** k


def history_delta(k, w):
    rho, d = Fraction(1), 1
    for N in w:
        rho *= r(k, N)
        d = lcm(d, rho.denominator)
    return d, rho


# ---- moves of the presentation, from the definition --------------------------------------------------------
def expansions_of(k, y):
    """all (x, N) with N >= 1, N^(k-1) | x and x r_N = y, by direct search over N < y."""
    out = []
    for N in range(1, y):
        num = y * N ** (k - 1)
        den = (N + 1) ** k
        if num % den == 0:
            x = num // den
            if x % N ** (k - 1) == 0 and step(k, x, N) == y:
                out.append((x, N))
    return out


def moves(k, word):
    res = set()
    for i, y in enumerate(word):
        for x, N in expansions_of(k, y):
            res.add(word[:i] + (x, N) + word[i + 1:])
    for i in range(len(word) - 1):
        a, b = word[i], word[i + 1]
        z = step(k, a, b)
        if z is not None:
            res.add(word[:i] + (z,) + word[i + 2:])
    res.discard(word)
    return res


def kfree(k, n):
    return all(e < k for e in factorint(n).values())


def criterion(k, w):
    return all(kfree(k, n) for n in w) and all(w[i + 1] ** (k - 1) not in (0,) and w[i] % w[i + 1] ** (k - 1) != 0
                                                  for i in range(len(w) - 1))


# ---- 1. the letters that admit an expansion ------------------------------------------------------------------
cnt = 0
for k in range(2, 6):
    for n in range(1, 300 if QUICK else 600):
        has = len(expansions_of(k, n)) > 0
        assert has == (not kfree(k, n)), (k, n)
        cnt += 1
    for n in range(1, 3000):
        direct = any(n % (m ** k) == 0 for m in range(2, int(round(n ** (1.0 / k))) + 2))
        assert direct == (not kfree(k, n))
R["incoming_step_iff_not_kfree"] = cnt

# ---- 2. singleton classes ---------------------------------------------------------------------------------------
tested = {"singleton": 0, "not_singleton": 0}
for k in range(2, 6):
    pool = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 16, 18, 27, 30, 32, 36, 64, 81, 100]
    for _ in range(300 if QUICK else 1200):
        w = tuple(random.choice(pool) for _ in range(random.randint(1, 4)))
        single = len(moves(k, w)) == 0
        assert single == criterion(k, w), (k, w)
        tested["singleton" if single else "not_singleton"] += 1
R["singleton_criterion"] = tested

# ---- 3. free submonoids and non-commutativity --------------------------------------------------------------
blocks_checked = 0
for k in range(2, 7):
    odd = [3, 5, 7, 11]
    blocks = [(2, p) for p in odd]
    for n in range(0, 4 if QUICK else 5):
        for seq in product(range(len(blocks)), repeat=n):
            w = tuple(x for s in seq for x in blocks[s])
            assert len(moves(k, w)) == 0, (k, w)
            blocks_checked += 1
    a, b = (3, 7), (5, 7)
    for n in range(0, 6 if QUICK else 8):
        for seq in product((0, 1), repeat=n):
            w = tuple(x for s in seq for x in (a, b)[s])
            assert len(moves(k, w)) == 0, (k, w)
            blocks_checked += 1
R["free_submonoid_words"] = blocks_checked

primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
nc = 0
for k in range(2, 9):
    for i, p in enumerate(primes):
        for q in primes[i + 1:]:
            x = (p * q) ** (k - 1)
            z1 = step(k, step(k, x, p), q)
            z2 = step(k, step(k, x, q), p)
            assert z1 is not None and z1 == z2 == ((p + 1) * (q + 1)) ** k
            assert len(moves(k, (p, q))) == 0 and len(moves(k, (q, p))) == 0
            # e_x e_p e_q and e_x e_q e_p contract to the same letter
            assert z1 in {w[0] for w in [(step(k, step(k, x, p), q),)]}
            nc += 1
R["left_cancellation_failure_pairs"] = nc

ab = 0
for k in range(2, 7):
    for i, p in enumerate(primes[:8]):
        for q in primes[i + 1:8]:
            # moves on multisets: expansion of a letter, contraction of an unordered pair
            for ms in ((p, q), (p * q,)):
                assert all(kfree(k, n) for n in ms)
                for a_ in ms:
                    for b_ in ms:
                        pass
                if len(ms) == 2:
                    assert step(k, ms[0], ms[1]) is None and step(k, ms[1], ms[0]) is None
                ab += 1
            assert eta(k, p * q) == eta_add(k, eta(k, p), eta(k, q))
R["abelianization_singleton_multisets"] = ab

# ---- 4. the relation for eta_k on admissible steps ------------------------------------------------------------
steps = 0
for k in range(2, 9):
    lim = 600 if QUICK else 1500
    for x in range(1, lim):
        for N in range(1, x + 1):
            y = step(k, x, N)
            if y is None:
                continue
            assert eta(k, y) == eta_add(k, eta(k, x), eta(k, N)), (k, x, N)
            steps += 1
    for _ in range(300):
        N = random.randint(1, 60)
        x = N ** (k - 1) * random.randint(1, 10 ** 6)
        y = step(k, x, N)
        assert eta(k, y) == eta_add(k, eta(k, x), eta(k, N))
        steps += 1
R["eta_relation_steps"] = steps

# x/y a k-th power of a rational iff the classes agree
cls = 0
for k in range(2, 6):
    for _ in range(3000):
        x, y = random.randint(1, 500), random.randint(1, 500)
        q = Fraction(x, y)
        kth = all(vp(q.numerator, p) % k == 0 for p in factorint(q.numerator)) and \
              all(vp(q.denominator, p) % k == 0 for p in factorint(q.denominator))
        assert kth == (eta(k, x) == eta(k, y))
        cls += 1
R["classes_are_kth_power_classes"] = cls

# ---- 5. recurrence ----------------------------------------------------------------------------------------------
rec = 0
for k in range(2, 8):
    for _ in range(400 if QUICK else 1500):
        N = random.randint(1, 40)
        x = random.randint(1, 4000) * N ** random.randint(0, 2 * k)
        # maximal admissible repetition count by simulation
        m, y = 0, x
        while m < 3 * k:
            z = step(k, y, N)
            if z is None:
                break
            y, m = z, m + 1
        if N > 1:
            best = min(vp(x, p) // ((k - 1) * e) for p, e in factorint(N).items())
            assert m == min(best, 3 * k), (k, N, x, m, best)
        else:
            assert m == 3 * k
        rec += 1
    for N in range(1, 200):
        g = 0
        for e in factorint(N).values():
            g = math.gcd(g, e)
        order = k // math.gcd(k, g) if N > 1 else 1
        trivial = ()
        d = 1
        acc = eta(k, N)
        while acc != trivial:
            acc = eta_add(k, acc, eta(k, N))
            d += 1
        assert d == order, (k, N, d, order)
        x = N ** (order * (k - 1))
        y = x
        for _ in range(order):
            y = step(k, y, N)
            assert y is not None
        assert y > x and eta(k, y) == eta(k, x)
R["recurrence_cases"] = rec

hist = 0
for k in range(2, 6):
    for _ in range(300 if QUICK else 1200):
        n = random.randint(1, 4)
        w = tuple(random.choice([1, 2, 3, 4, 6, 8, 9, 12]) for _ in range(n))
        d, rho = history_delta(k, w)
        x = d * random.randint(1, 5)
        y = x
        for N in w:
            y = step(k, y, N)
            assert y is not None
        assert y == x * rho
        A = math.prod(w)
        kth = all(e % k == 0 for e in factorint(A).values()) if A > 1 else True
        assert (eta(k, y) == eta(k, x)) == kth, (k, w, x)
        hist += 1
R["class_return_iff_product_is_kth_power"] = hist

# ---- 6. choice of the common source -------------------------------------------------------------------------
# individual demands do not suffice: k = 2, w = (2, 2), x = 2
assert step(2, 2, 2) == 9 and step(2, 9, 2) is None
src = 0
for k in range(2, 6):
    u = (2,) * (k * (k - 1)) + (3,) * (k * k)
    v = (1,) * (k * k + 2 * k - 1)
    pairs = [(u, v), ((1, 2), (2, 1))]
    for a, b in pairs:
        da, ra = history_delta(k, a)
        db, rb = history_delta(k, b)
        assert ra == rb
        L = lcm(da, db)
        for t in (1, 2, 3):
            x = L * t
            ya, yb = x, x
            for N in a:
                ya = step(k, ya, N)
                assert ya is not None
            for N in b:
                yb = step(k, yb, N)
                assert yb is not None
            assert ya == yb == x * ra
            src += 1
R["common_source_checks"] = src

# ---- 7. two-sorted representation relation (separate state and label maps) ------------------------------------
# f(n) = u + v_p(n) evaluates states and h(n) = k v_p(n+1) - (k-1) v_p(n) evaluates labels.  The relation
# f(x perp N) = f(x) + h(N) is verified on sampled admissible steps.  Negative control: for each parameter triple
# some label below 60 violates h = f, so the two maps are not equal.  This is a test of the two-sorted relation and
# of the failure of h = f for these integer-valued maps; it is not a classification of the solutions of h = f.
two = 0
controls = 0
for k in range(2, 7):
    for p in (2, 3, 5, 7):
        for u in (0, 3, -2):
            for _ in range(400):
                N = random.randint(1, 50)
                x = N ** (k - 1) * random.randint(1, 3000)
                y = step(k, x, N)
                f = lambda n: u + vp(n, p)
                h = lambda n: k * vp(n + 1, p) - (k - 1) * vp(n, p)
                assert f(y) == f(x) + h(N)
                two += 1
            assert any(u + vp(N, p) != k * vp(N + 1, p) - (k - 1) * vp(N, p) for N in range(1, 60))
            controls += 1
R["two_sorted_relation_checks"] = two
R["two_sorted_identification_failure_controls"] = controls

# ---- 8. connectivity: finite presentations of the relations [N+1]^k = [N]^(k-1) --------------------------------
# (a) prime-supported presentation: generators are the primes up to M; a relation is kept only if every prime factor
#     of N and of N+1 is at most M (the relation for N = M is therefore omitted when M+1 is prime).
# (b) unrestricted labels: every label 1 <= N <= M is kept and all primes up to M+1 are generators.
# These are finite computations about finite presentations; they do not prove the connectivity theorem, whose proof is
# the congruence argument of the text.
def presented_group(k, M, restricted):
    ps = [p for p in range(2, (M if restricted else M + 1) + 1) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    idx = {p: i for i, p in enumerate(ps)}
    rows = []
    for N in range(1, M + 1):
        if restricted and any(p > M for p in list(factorint(N)) + list(factorint(N + 1))):
            continue
        row = [0] * len(ps)
        for p, e in factorint(N + 1).items():
            row[idx[p]] += k * e
        for p, e in factorint(N).items():
            row[idx[p]] -= (k - 1) * e
        rows.append(row)
    S = smith_normal_form(Matrix(rows), domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
    assert len(diag) == len(ps)
    return [int(d) for d in diag if d != 1]

conn = {}
for k in range(2, 8 if QUICK else 11):
    Mbig = 60 if QUICK else 100
    assert presented_group(k, Mbig, True) == []
    assert presented_group(k, 2, True) != []
    # unrestricted control: Mbig + 1 is prime, so the extra generator is constrained only by its own relation
    assert presented_group(k, 100, False) == [k] if not QUICK else True
    assert presented_group(k, 2, False) == [k * k]
    conn[k] = {"prime_supported_through_%d" % Mbig: "trivial",
               "unrestricted_labels_1_to_100_primes_to_101": ("Z/%d" % k) if not QUICK else "not computed in the quick run",
               "unrestricted_labels_1_to_2_primes_2_3": "Z/%d" % (k * k)}
R["connectivity_presentation"] = conn

os.makedirs(os.path.join(WS, "stage4", "evidence"), exist_ok=True)
with open(os.path.join(WS, "stage4", "evidence", "chapters_7_8_checks.json"), "w") as fh:
    json.dump(R, fh, indent=1, sort_keys=True, default=str)
print("all checks passed; wrote stage4/evidence/chapters_7_8_checks.json")
