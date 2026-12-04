"""Independent examination of the primary source (IA-001.4).

Each function returns a short detail string; an AssertionError marks a failure.
Every check is a finite computation: it corroborates a statement on the stated
range and does not replace its proof.
"""
import random
from fractions import Fraction
from math import log, log2

from core import (T, ball, book, cubic_root, det_exact, distance, divisors, factor, fire,
                  induced, is_prime, maxpp_branch, nb_radius, neighbours, r, up, down, v, value)

CHECKS = []


def check(cid, refs):
    def wrap(f):
        CHECKS.append((cid, refs, f))
        return f
    return wrap


@check("S-01", "Prop 2.3; labels from endpoint ratios")
def edge_labels():
    n = 0
    seen = {}
    for N in range(1, 400):
        assert r(N) not in seen
        seen[r(N)] = N
        assert N == 1 or r(N) > r(N - 1)
        for k in range(1, 40):
            q = Fraction(k * (N + 1) ** 2, k * N)
            assert q.numerator == (N + 1) ** 2 and q.denominator == N
            n += 1
    return f"{n} edges: reduced ratio is (N+1)^2/N; r_N strictly increasing, N<400"


@check("S-02", "Thm 3.1, Prop 3.2")
def valuation():
    n = 0
    for x in range(1, 3001):
        for N in divisors(x):
            y = T(N, x)
            for p, _ in factor(x * (N + 1) * N):
                assert v(p, y) == v(p, x) + 2 * v(p, N + 1) - v(p, N)
                n += 1
    return f"{n} prime/transition instances, x<=3000"


@check("S-03", "Lemma 3.3 (history anchor)")
def anchor():
    rnd = random.Random(1)
    n = 0
    for _ in range(4000):
        w = [rnd.randint(1, 12) for _ in range(rnd.randint(1, 6))]
        R, K = Fraction(1), 1
        for N in w:
            R *= r(N)
            K = K * R.denominator // __import__("math").gcd(K, R.denominator)
        for x in (K, 2 * K, 3 * K, K + 1, K * 7 + K // 2 + 1, rnd.randint(1, 10 ** 6)):
            y, ok = x, True
            for N in w:
                if y % N:
                    ok = False
                    break
                y = T(N, y)
            assert ok == (x % K == 0)
            n += 1
    return f"{n} (word, start) pairs"


@check("S-04", "Thm 4.1 degree formula, no degree 3, primes degree 2")
def degrees():
    for x in range(1, 20001):
        nb = neighbours(x)
        assert len(nb) == len(set(nb))
        assert len(nb) == len(divisors(x)) + sum(1 for q in divisors(x) if q >= 2 and x % (q * q) == 0)
        assert len(nb) != 3
        assert (len(nb) == 2) == is_prime(x)
        assert (len(nb) == 1) == (x == 1)
    # brute force from the edge definition for small x
    for x in range(1, 301):
        brute = set()
        for N in range(1, 20 * x + 1):
            if x % N == 0:
                brute.add(x // N * (N + 1) ** 2)
            if x % (N + 1) ** 2 == 0:
                brute.add(x // (N + 1) ** 2 * N)
        assert brute == set(neighbours(x))
    return "x<=20000 formula; x<=300 brute force from edge set"


@check("S-05", "Thm 4.1 triangle-free, girth 4, odd girth 5")
def cycles():
    for x in range(1, 6001):
        for y in up(x):
            ny = set(neighbours(y))
            assert not (ny & set(neighbours(x))), (x, y)
    for cyc in ([2, 8, 36, 9], [6, 24, 96, 784, 27]):
        assert len(set(cyc)) == len(cyc)
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            assert b in neighbours(a)
    return "no triangle through any edge with lower end x<=6000; 4- and 5-cycles verified"


@check("S-06", "Thm 4.3 route, balls, d(1,2)=5; scaled route n<=500")
def doubling():
    assert set(ball(1, 2)) == {1, 4, 16, 18, 25}
    assert set(ball(2, 2)) == {2, 8, 9, 32, 36, 48, 50, 81, 100}
    for n in range(1, 501):
        route = [n * t for t in (1, 4, 16, 100, 9, 2)]
        for a, b in zip(route, route[1:]):
            assert b in neighbours(a)
    assert distance(1, 2) == 5
    return "d(1,2)=5"


@check("S-07", "Thm 4.1 sharpness certificates")
def sharp():
    assert distance(163, 164) == 6
    assert distance(23 ** 2, 24 ** 2) == 5
    return "d(163,164)=6; d(529,576)=5"


@check("S-08", "Thm 4.1 upper bounds, finite range only (global proof inherited)")
def sharp_range():
    s = max(distance(n, n + 1) for n in range(1, 301))
    q = max(distance(n * n, (n + 1) ** 2) for n in range(1, 61))
    assert s <= 6 and q <= 5
    return f"max d(n,n+1)={s} for n<=300; max d(n^2,(n+1)^2)={q} for n<=60"


@check("S-09", "scaling inequality; power lifting d(n^k,(n+1)^k)<=6k")
def scaling():
    rnd = random.Random(2)
    for _ in range(150):
        a, b, m = rnd.randint(1, 60), rnd.randint(1, 60), rnd.randint(2, 30)
        assert distance(m * a, m * b) <= distance(a, b)
    for k in (3, 4):
        for n in range(1, 9):
            assert distance(n ** k, (n + 1) ** k, cap=6 * k) <= 6 * k
    return "150 random triples; k=3,4, n<=8"


@check("S-10", "Prop 6.1 book structure; F(2^m) induced")
def books():
    for x in range(2, 4001):
        F = book(x)
        b = len(divisors(x)) - 1
        E = sum(len(s) for s in F.values()) // 2
        assert len(F) == 2 * b + 2 and E == 3 * b + 1 and E - len(F) + 1 == b
        for a, s in F.items():
            assert s <= set(neighbours(a))
    for m in range(1, 15):
        F = book(2 ** m)
        assert induced(F) == {a: sorted(s) for a, s in F.items()}
    nonind = [x for x in range(2, 4001)
              if induced(book(x)) != {a: sorted(s) for a, s in book(x).items()}]
    return f"x<=4000; F(2^m) induced m<=14; non-induced F(x) with x<=4000: {len(nonind)}, first {nonind[:6]}"


@check("S-11", "Thm 6.2, Cor 6.3: cubic entropy and bounds")
def entropy():
    for m in range(1, 31):
        lo, hi = nb_radius(book(2 ** m))
        lam = cubic_root(m)
        assert lo - 1e-9 <= lam <= hi + 1e-9 and hi - lo < 1e-8, (m, lo, hi, lam)
        if m >= 2:
            assert m ** (1 / 3) < lam < m ** (1 / 3) + 1 / 3
            assert log(m) / 3 < log(lam) < log(m) / 3 + 1 / (3 * m ** (1 / 3))
    lo, hi = nb_radius(book(64))
    assert abs(lo - 2) < 1e-8 and abs(hi - 2) < 1e-8 and len(divisors(729)) == 7
    return "NB radius matches cubic root, m<=30; F(64) gives log 2"


@check("S-12", "determinant formula (exact), period two, subdominant modulus")
def determinant():
    for m in range(1, 7):
        F = book(2 ** m)
        E = [(a, b) for a in F for b in F[a]]
        for u in (Fraction(1, 3), Fraction(-2, 5), Fraction(3, 7), Fraction(5, 2)):
            M = [[(1 if i == j else 0) - (u if (e[1] == f[0] and f[1] != e[0]) else 0)
                  for j, f in enumerate(E)] for i, e in enumerate(E)]
            M = [[Fraction(t) for t in row] for row in M]
            rhs = ((1 - u ** 6) ** (m - 1) * (1 - u ** 2) * (1 - u + u ** 2 - m * u ** 3)
                   * (1 + u + u ** 2 + m * u ** 3))
            assert det_exact(M) == rhs
    for m in range(2, 2000):
        lam = cubic_root(m)
        R2 = 1 - 1 / lam + 1 / lam ** 2
        assert abs(R2 - (m / lam) / lam ** 2) < 1e-9 and 1 / lam ** 2 <= R2 < 1
    return "det(I-uB) exact at 4 rationals, m<=6; |mu|^2/lambda^2 = R_m^2, m<2000"


@check("S-13", "Prop 5.6, Prop 5.7, Obs 5.8")
def projection():
    P = (2, 3)
    pi = lambda x: tuple(v(p, x) for p in P)
    assert pi(6) == pi(30) and 30 % 5 == 0 and 6 % 5 != 0
    for N in range(1, 61):
        supp_ok = all(p in P for p, _ in factor(N))
        classes = {}
        for x in range(1, 4001):
            classes.setdefault(pi(x), set()).add(x % N == 0)
        determined = all(len(s) == 1 for s in classes.values())
        assert determined == supp_ok, N
    assert set(neighbours(4)) == {1, 16, 18, 25}
    assert set(neighbours(36)) == {5, 8, 9, 144, 162, 192, 225, 294, 400, 507, 722, 1369}
    assert not set(neighbours(4)) & set(neighbours(36)) and 36 not in neighbours(4)
    assert pi(1) == pi(5) == (0, 0) and pi(4) == (2, 0) and pi(36) == (2, 2)
    return "legality determined by projection iff supp N in {2,3}; N<=60, x<=4000; Obs 5.8 witnesses"


@check("S-14", "prime-fire reduction under random prime selectors")
def primefire():
    rnd = random.Random(3)
    for trial in range(400):
        x = rnd.randint(2, 10 ** 6)
        exps = dict(factor(x))
        last_high = 0
        for t in range(600):
            N = rnd.choice([p for p, e in exps.items() if e > 0])
            if N >= 5:
                last_high = t
            fire(exps, N)
        assert last_high < 300
    return "400 random selected orbits of 600 steps: no prime>=5 fired after step 300"


@check("S-15", "MAXPP: rotation, frequency, complexity, growth bound")
def maxpp():
    theta = log(48) / log(864)
    gamma = theta * log2(4.5) + (1 - theta) * log2(16 / 3)
    assert abs(theta - 0.5725296678) < 1e-9 and abs(gamma - 2.2747033) < 1e-7
    worst = 0.0
    for x0 in range(2, 202):
        exps = dict(factor(x0))
        word, xs = [], []
        for t in range(700):
            p = maxpp_branch(exps)
            word.append(p)
            xs.append(sum(e * log2(q) for q, e in exps.items() if e))
            fire(exps, p)
        T0 = max([i for i, p in enumerate(word) if p >= 5] or [-1]) + 1
        # entry into the invariant interval
        e = dict(factor(x0))
        f_vals = []
        for p in word:
            f_vals.append(e.get(2, 0) * log(2) - e.get(3, 0) * log(3))
            fire(e, p)
        T1 = next(i for i in range(T0, 700) if -log(18) < f_vals[i] < log(48))
        assert all(-log(18) < f_vals[i] < log(48) for i in range(T1, 700))
        for n in range(0, 700 - T1):
            dev = abs(xs[T1 + n] - xs[T1] - gamma * n)
            worst = max(worst, dev)
            assert dev < log2(32 / 27) + 1e-9
        n2 = 0
        for n, p in enumerate(word[T1:], 1):
            n2 += p == 2
            assert abs(n2 - theta * n) < 1
    exps = {2: 1, 3: 1}
    w = []
    for _ in range(6000):
        p = maxpp_branch(exps)
        w.append(p)
        fire(exps, p)
    tail = w[200:]
    for k in range(1, 31):
        assert len({tuple(tail[i:i + k]) for i in range(len(tail) - k + 1)}) == k + 1
    return (f"200 starts x 700 steps; |dev|<{worst:.4f} (bound {log2(32 / 27):.4f}); "
            "p(k)=k+1 for k<=30 on 5800 tail letters")


@check("S-16", "selector contrast sigma=1")
def trivial():
    x = 7
    for t in range(50):
        assert x == 7 * 4 ** t
        x = T(1, x)
    return "x_t = 4^t x_0"


@check("S-17", "ADJ4 return gain: factorisation arithmetic only (certificate NOT_RERUN)")
def adj4():
    assert Fraction(151, 49) * Fraction(38, 2) * Fraction(2, 2) == Fraction(2869, 49)
    return "151/49 * 38/2 * 2/2 = 2869/49"
