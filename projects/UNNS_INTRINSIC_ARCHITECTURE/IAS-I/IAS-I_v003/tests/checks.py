"""Finite checks accompanying IAS-I v003. They test the written statements; the theorems rest on the proofs."""
import random
from math import gcd

from core import (ball, count, divisors_of, eta, factor, in_class, inv_h, inv_s, is_prime,
                  labels, lower, s_of, sigma, step, t_of, tau, upper)
from poly import variables
from top_label_search import search

CHECKS = []


def check(cid, ref):
    def wrap(fn):
        CHECKS.append((cid, ref, fn))
        return fn
    return wrap


@check("K01", "T1 coincidence theorem, direct search")
def k01():
    """Search the original equation r_x r_b = r_N r_d under the hypotheses of T1."""
    limit, tested = 20000, 0
    for x in range(4, limit + 1):
        proper = [N for N in labels(x) if 1 < N < x]
        if not proper:
            continue
        square = {p: 2 * e for p, e in factor(x + 1).items()}
        bs = divisors_of(square)
        for N in proper:
            image = x // N * (N + 1) ** 2
            for b in bs:
                num = (x + 1) ** 2 * (b + 1) ** 2 * N
                den = x * b * (N + 1) ** 2
                g = gcd(num, den)
                num, den = num // g, den // g
                tested += 1
                # r_d is the reduced fraction (d+1)^2/d
                assert not (num == (den + 1) ** 2 and image % den == 0), (x, N, b, den)
    return f"no solution for x<={limit}; {tested} triples (x,N,b)"


@check("K02", "T1 reduced system, steps 1-3")
def k02():
    """All integer solutions of the reduced equation m*K = s(b+1-s) with b | s^2, m >= 2."""
    limit, found, shapes = 400, 0, 0
    for N in range(2, limit + 1):
        for s in range(1, N + 3):
            j = N + 2 - s
            for b in divisors_of({p: 2 * e for p, e in factor(s).items()}):
                K = j * N * (b + 1) + b - N * (N + 2)
                rhs = s * (b + 1 - s)
                if K == 0:
                    assert rhs != 0 or j == 1 or b == s - 1, (N, s, b)
                    if rhs == 0:
                        assert j == 1 and b == N, (N, s, b)    # the case excluded by b | (x+1)^2
                    continue
                if rhs % K or rhs // K < 2:
                    continue
                m = rhs // K
                found += 1
                assert b <= s - 2 and j >= 2, (N, s, b, m)
                x = N * m
                shapes += ((x + 1) * (b + 1)) % s == 0
    assert shapes == 0
    return (f"N<={limit}: {found} integer solutions with m>=2, all with b<=s-2 and j>=2; "
            f"none satisfies s | (x+1)(b+1)")


@check("K03", "T1 algebraic steps as formal identities")
def k03():
    x, b, s, N, d, j, m = variables("x b s N d j m")
    x = m * N
    D = m * (N + 1) ** 2

    def F(z):
        return z * z - z * (x + 1) * (b + 1) + D * b

    assert F(x + b + 1) == b * (D - x * (x + b + 1))
    sj = N + 2 - j
    K = j * N * (b + 1) + b - N * (N + 2)
    assert F(sj) == m * K - sj * (b + 1 - sj)
    b1 = sj - 1
    assert j * N * (b1 + 1) + b1 - N * (N + 2) == (j - 1) * (N ** 2 - (j - 1) * N - 1)
    c = b + 1
    assert 2 * K - sj * (c - sj) == c * (N * (2 * j - 1) + j) - 2 * (N + 1) ** 2 + sj ** 2

    def f(J):
        return (N + 3 - J) * (N * (2 * J - 1) + J) - 2 * (N + 1) ** 2 + (N + 2 - J) ** 2

    assert f(2) == 2 * N ** 2 + N and f(N + 1) == 2 * N ** 2 + 1

    q, t, u, rho, g, lam = variables("q t u rho g lam")
    b = rho * t * t
    A = g * t
    E = A - q * b
    Nn = u * (g * t + q) - 1
    ss = g * u * t
    jj = u * q + 1
    F_ = u * E - b
    M = Nn * F_ - b
    assert ss + jj - 2 == Nn and ss - jj * b == F_
    assert M == u * ((A + q) * F_ - E)
    assert ss * (ss - b - 1) == u * A * (u * A - b - 1)
    mm = 1 + u * lam
    Dp = (A + q) * F_ - E
    assert mm * Dp - A * (u * A - b - 1) == u * (lam * Dp - q * (b * (A + q) - A))
    mu = lam * F_ - q * b + q
    assert lam * Dp - q * (b * (A + q) - A) == (A + q) * (mu - q) - (lam * E - q * A)
    assert (A + q) * mu - q * q - lam * E == (A + q) * (mu - q) - (lam * E - q * A)

    eps, k, ff, nu, delta, mu = variables("eps k ff nu delta mu")
    g = eps + q * rho * t
    A = g * t
    E = A - q * b
    P = rho * t
    assert E == t * eps and A + q == E + q * (b + 1)
    assert (A + q) * mu - q * q - lam * E == -(E * (lam - mu) - q * (mu * (b + 1) - q))
    assert (q + t * nu) * (b + 1) - q == t * (q * P + nu * (b + 1))
    assert u * E - b == t * (u * eps - P)
    assert lam * t * ff - (q * (b - 1) + q + t * nu) == t * (lam * ff - (q * P + nu))
    assert (b + 1 - q * P * k) - (P * delta + 1) == P * (t - q * k - delta)
    GL = eps * (q * P + nu - ff * (q + t * nu))
    GR = ff * q * (q * P + nu * (P * t + 1))
    eqB = eps * (lam - q - t * nu) - q * (q * P + nu * (P * t + 1))
    eqA = lam * ff - (q * P + nu)
    assert ff * eqB - eps * eqA == GL - GR
    Z = ff * (q + t * nu) - nu
    assert Z == ff * q + nu * (ff * t - 1)
    assert q * P * (eps - ff * (q + nu * t)) - (eps * Z + ff * q * nu) == GL - GR
    # nu = 0
    assert eps * (u * eps - P) - P * (eps - q * (u * eps - P)) == u * eps * (eps + P * q) - P * (2 * eps + q * P)
    # f = delta = 1
    t = q * u + 1
    P = u * eps - 1
    Z = q + nu * (t - 1)
    assert Z == q * (1 + nu * u)
    G = eps * (q * P + nu - (q + t * nu)) - q * (q * P + nu * (P * t + 1))
    H = eps * (P - 1 - nu * u) - (q * P + nu * (P * t + 1))
    assert G == q * H
    rest = H - Z
    assert all(any(v == "eps" for v, _ in mono) for mono in rest.t)
    return "all identities used in steps 1-7 verified as polynomial identities"


@check("K04", "T2 shared covers of the other labels")
def k04():
    """For tau(x) >= 4 every x r_N, 1<N<x, has the common upper cover described in the proof."""
    cases = 0
    for x in range(4, 20001):
        ls = labels(x)
        if len(ls) < 4:
            continue
        for N in ls:
            if N in (1, x):
                continue
            m = x // N
            others = [p for p in factor(m) if p != N]
            M = others[0] if others else N * N
            assert M not in (1, N) and x % M == 0, (x, N, M)
            a, c = step(x, N), step(x, M)
            assert a % M == 0 and c % N == 0 and step(a, M) == step(c, N), (x, N, M)
            cases += 1
    return f"{cases} pairs (x,N), x<=20000"


@check("K05", "T2(i) formula for 4x")
def k05():
    limit = 4000
    for x in range(1, limit + 1):
        assert [v for v in upper(x) if sigma(x, v)] == [4 * x], x
    return f"x<={limit}: the formula holds for exactly one cover, 4x"


@check("K06", "T2(ii) formula for (x+1)^2")
def k06():
    limit, squares = 1500, 0
    for x in range(1, limit + 1):
        assert [y for y in upper(x) if tau(x, y)] == [(x + 1) ** 2], x
    for p in range(2, 48):
        if is_prime(p):
            x = p * p
            assert [y for y in upper(x) if tau(x, y)] == [(x + 1) ** 2], x
            squares += 1
    return f"x<={limit} and the {squares} prime squares up to 47^2"


@check("K07", "T3 formula for 2x+1")
def k07():
    limit = 120
    for x in range(1, limit + 1):
        y1 = s_of(t_of(x))
        assert [w for w in lower(y1) if eta(x, w)] == [2 * x + 1], x
    return f"x<={limit}: the formula holds for exactly one state, 2x+1"


@check("K08", "T4 dyadic residue classes")
def k08():
    limit, J, n = 3000, 9, 0
    for x in range(1, limit + 1):
        for j in range(1, J + 1):
            m = 2 ** j
            # the true class and a sample of false ones
            for r in {x % m, (x + 1) % m, (x + 2) % m, (x + m // 2) % m, (3 * x + 1) % m}:
                assert in_class(x, r, j) == (x % m == r), (x, r, j)
                n += 1
    for x in range(1, 200):
        for j in range(1, 7):
            assert [r for r in range(2 ** j) if in_class(x, r, j)] == [x % 2 ** j]
    return f"{n} membership tests, x<={limit}, j<={J}; complete partition for x<200, j<=6"


@check("K09", "T4 square step")
def k09():
    n = 0
    for x in range(2, 100000, 4):
        y = (x + 1) ** 2
        w = inv_s(inv_h(y))
        assert w == x * (x + 2) // 8
        for j in (3, 5, 8):
            r = x % 2 ** j
            assert w % 2 ** (j - 2) == (r * (r + 2) // 8) % 2 ** (j - 2)
        n += 1
    for j in range(3, 11):
        m = 2 ** j
        images = {(r * (r + 2) // 8) % (m // 4) for r in range(2, m, 4)}
        assert len(images) == m // 4        # the map on classes is injective
    return f"{n} states; the induced map of classes is injective for j<=10"


@check("K10", "T2 facts at the states 1 and 4")
def k10():
    """4 = s(1); among the covers of 4 the state 25 is the one with three upper covers."""
    assert [x for x in range(1, 100000) if count(x) == 1] == [1]
    assert s_of(1) == 4
    assert sorted((v, count(v)) for v in upper(4)) == [(16, 5), (18, 6), (25, 3)]
    return "1, 4, 25 explicitly singled out"


@check("K11", "T6 balls for k >= 3")
def k11():
    cases = 0
    for k, radius in ((3, 3), (4, 3)):
        for x in range(1, 25):
            B = ball(x, radius, k)
            used = set()
            for u in B:
                used |= set(factor(u))
            primes = [p for p in (10007, 10009, 99991) if p not in used]
            assert primes
            for p in primes:
                C = ball(p * x, radius, k)
                assert C == {p * u: d for u, d in B.items()}, (k, x, p)
                for u in B:
                    assert {v for v in upper(p * u, k) if v in C} == {p * v for v in upper(u, k) if v in B}
                cases += 1
    # contrast: for k = 2 the prime itself is a label
    assert len(upper(10007, 2)) == 2 and len(upper(1, 2)) == 1
    return f"{cases} pointed balls of radius 3 (k=3,4) isomorphic to their translates; k=2 differs at radius 0"


@check("K12", "P8 successor and squaring")
def k12():
    for x in range(1, 3000):
        z = (x + 1) ** 2
        assert [n for n in (x, x + 1, x + 2) if n * n == z] == [x + 1]
    return "x<3000"


@check("K13", "B3 prime symmetries of finite grammars")
def k13():
    ratios = [(9, 2), (16, 3), (25, 4), (7, 5)]
    used = set()
    for a, c in ratios:
        used |= set(factor(a)) | set(factor(c))
    p, q = [r for r in (11, 13, 17) if r not in used][:2]

    def swap(n):
        f = factor(n)
        out = 1
        for r, e in f.items():
            out *= {p: q, q: p}.get(r, r) ** e
        return out

    n = 0
    for x in range(1, 20000):
        for a, c in ratios:
            legal = x * a % c == 0
            assert legal == (swap(x) * a % c == 0)
            if legal:
                assert swap(x * a // c) == swap(x) * a // c
                n += 1
    assert swap(p) == q
    return f"exchange of {p} and {q} commutes with {n} steps and moves {p}"


@check("K14", "B4 units and ring automorphisms")
def k14():
    rnd = random.Random(14)
    n = 0
    # Z without zero: x -> -x
    for _ in range(3000):
        N = rnd.choice([v for v in range(-60, 61) if v not in (0, -1)])
        h = rnd.choice([v for v in range(-60, 61) if v])
        x, y = h * N, h * (N + 1) ** 2
        assert (-x) % N == 0 and (-x) // N * (N + 1) ** 2 == -y
        n += 1

    # Gaussian integers: conjugation and multiplication by units
    def mul(a, b):
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def conj(a):
        return (a[0], -a[1])

    for _ in range(3000):
        N = (rnd.randint(-9, 9), rnd.randint(-9, 9))
        h = (rnd.randint(-9, 9), rnd.randint(-9, 9))
        if N in ((0, 0), (-1, 0)) or h == (0, 0):
            continue
        sq = mul((N[0] + 1, N[1]), (N[0] + 1, N[1]))
        x, y = mul(h, N), mul(h, sq)
        for unit in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            img = lambda z: mul(unit, conj(z))
            M = conj(N)
            h2 = mul(unit, conj(h))
            assert img(x) == mul(h2, M)
            assert img(y) == mul(h2, mul((M[0] + 1, M[1]), (M[0] + 1, M[1])))
        n += 1

    # F_2[t] as bit masks: t -> t+1
    def pmul(a, b):
        r = 0
        while b:
            if b & 1:
                r ^= a
            a <<= 1
            b >>= 1
        return r

    def shift(a):
        r, power = 0, 1
        while a:
            if a & 1:
                r ^= power
            power = pmul(power, 0b11)
            a >>= 1
        return r

    for _ in range(3000):
        N = rnd.randint(2, 255)        # excludes 0 and 1 = -1
        h = rnd.randint(1, 255)
        x, y = pmul(h, N), pmul(h, pmul(N ^ 1, N ^ 1))
        assert shift(x) == pmul(shift(h), shift(N))
        assert shift(y) == pmul(shift(h), pmul(shift(N) ^ 1, shift(N) ^ 1))
        n += 1
    assert shift(0b10) == 0b11
    return f"{n} sampled steps over Z, Z[i] and F_2[t] preserved"


@check("K15", "C9.5 explicit formulas for 2, 3, 4 and 6")
def k15():
    limit = 400
    one = [x for x in range(1, limit + 1) if count(x) == 1]
    assert one == [1]
    three = [x for x in range(1, limit + 1) if eta(1, x)]
    four = [x for x in range(1, limit + 1) if sigma(1, x)]
    assert three == [3] and four == [4]
    nine = [x for x in range(1, limit + 1) if eta(4, x)]
    assert nine == [9]
    two = [x for x in range(1, 60) if tau(x, 9)]
    assert two == [2]
    # 6: the covers y = h(s(x)) and y = t(x) coincide
    six = [x for x in range(1, 60) if any(eta(s_of(x), y) and tau(x, y) for y in upper(x))]
    assert six == [6]
    return "the formulas single out 2, 3, 4, 6 in the ranges tested"


@check("K16", "T7 growth bound; P9 finite search for k = 3, 4, 5")
def k16():
    for k in (2, 3, 4):
        for x in range(1, 4000):
            for y in upper(x, k):
                assert x < y <= 2 ** k * x * x, (k, x, y)
    rows = []
    for k, limit in ((3, 10 ** 5), (4, 10 ** 6), (5, 10 ** 6)):
        states, triples, found = search(k, limit)
        assert not found, found[:3]
        rows.append(f"k={k}: no coincidence for x<={limit} ({states} states)")
    return "step bound x<4000; " + "; ".join(rows)


@check("K17", "P9 shared-cover formula for k = 3, 4")
def k17():
    """The formula picks exactly 2^k x on the tested states with at least three labels."""
    rows = []
    for k, limit in ((3, 6000), (4, 40000)):
        n = 0
        for x in range(1, limit + 1):
            if len(upper(x, k)) < 3:
                continue
            ups = upper(x, k)
            hits = [v for v in ups
                    if all(not upper(u, k).isdisjoint(upper(v, k)) for u in ups if u != v)]
            assert hits == [2 ** k * x], (k, x, hits)
            n += 1
        rows.append(f"k={k}: {n} states x<={limit}")
    return "; ".join(rows)
