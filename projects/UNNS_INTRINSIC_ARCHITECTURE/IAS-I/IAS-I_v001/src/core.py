"""IAS-I core routines. Standard library only; exact integer and rational arithmetic."""
from fractions import Fraction
from math import gcd, lcm, isqrt
from functools import lru_cache


def ratio(N, k=2):
    """Ratio of label N in the grammar G_k: (N+1)^k / N^(k-1)."""
    return Fraction((N + 1) ** k, N ** (k - 1))


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def is_prime(n):
    return n > 1 and all(n % p for p in range(2, isqrt(n) + 1))


def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def kroot(n, k):
    """Integer k-th root of n if n is a perfect k-th power, else None."""
    if n < 1:
        return None
    r = int(round(n ** (1.0 / k)))
    for c in range(max(r - 2, 1), r + 3):
        if c ** k == n:
            return c
    return None


# ---------------------------------------------------------------- G_k
def gk_successors(x, k=2):
    """All one-step images of x in G_k: labels a with a^(k-1) | x."""
    for a in divisors(x):
        m = a ** (k - 1)
        if x % m == 0:
            yield a, x // m * (a + 1) ** k


@lru_cache(maxsize=None)
def gk_predecessors(y, k=2):
    """All (a, x) with a single G_k step x -> y."""
    ds = [1]
    for p, e in factor(y).items():
        ds = [d * p ** i for d in ds for i in range(e // k + 1)]
    out = []
    for d in ds:
        if d >= 2:
            a = d - 1
            x = y // d ** k * a ** (k - 1)
            out.append((a, x))
    return tuple(out)


def gk_histories(source, target, k=2):
    """All label words of length >= 1 leading from source to target in G_k."""
    out = []

    def back(y, suffix):
        for a, x in gk_predecessors(y, k):
            if x == source:
                out.append([a] + suffix)
            if x > source:
                back(x, [a] + suffix)

    back(target, [])
    return out


def gk_edge(x, y, k=2):
    """True if {x, y} is a one-step pair of G_k in either direction."""
    for lo, hi in ((x, y), (y, x)):
        q = Fraction(hi, lo)
        a = kroot(q.denominator, k - 1) if k > 1 else None
        if a is not None and q.numerator == (a + 1) ** k and q.denominator == a ** (k - 1):
            return True
    return False


# ---------------------------------------------------- general ratio sets
def reach_pairs(ratios, Y):
    """Reachability (non-empty paths) among 1..Y for a finite ratio set. succ[x] is a set."""
    succ = [set() for _ in range(Y + 1)]
    for x in range(Y, 0, -1):
        for r in ratios:
            z = r * x
            if z.denominator == 1 and z.numerator <= Y:
                n = z.numerator
                succ[x].add(n)
                succ[x] |= succ[n]
    return succ


def covering_pairs(succ):
    cov = set()
    for x in range(1, len(succ)):
        through = set()
        for w in succ[x]:
            through |= succ[w]
        for y in succ[x] - through:
            cov.add((x, y))
    return cov


def primitive_and_closure(succ):
    """Prim and Cl restricted to numerators <= Y."""
    cov = covering_pairs(succ)
    prim = {Fraction(y, x) for x, y in cov if gcd(x, y) == 1}
    cl = {Fraction(y, x) for x in range(1, len(succ)) for y in succ[x] if gcd(x, y) == 1}
    return prim, cl, cov


def anchor(word):
    """Least source of a word of ratios: lcm of denominators of the partial products."""
    q, K = Fraction(1), 1
    for r in word:
        q *= r
        K = lcm(K, q.denominator)
    return K, q


def words_with_product(ratios, R):
    """All words over the finite ratio set (all > 1) whose product is R."""
    out = []

    def go(rem, word):
        for r in ratios:
            if r == rem:
                out.append(word + [r])
            elif r < rem:
                go(rem / r, word + [r])

    go(R, [])
    return out


def word_sets(ratios, Y):
    """W(y) as a set of ratio words (all depths, including the empty word) for y <= Y."""
    W = [None] + [{()} for _ in range(Y)]
    for x in range(1, Y + 1):          # increasing order: all steps go upward
        for r in ratios:
            z = r * x
            if z.denominator == 1 and z.numerator <= Y:
                n = z.numerator
                W[n] |= {w + (r,) for w in W[x]}
    return W


def ancestry_core(wordset):
    """rho = lcm of the least endpoints of the words in the set."""
    out = 1
    for w in wordset:
        if w:
            K, Q = anchor(w)
            E = K * Q
            out = lcm(out, E.numerator)
    return out


# ------------------------------------------------------- analytic numerics
def B_nesting(a, M=400000):
    """Sum over N>=1 of r_N^-a : lower and upper bounds (integral estimate of the tail)."""
    head = sum((N / (N + 1) ** 2) ** a for N in range(1, M + 1))
    # r_N = N+2+1/N, so (N+3)^-a <= r_N^-a <= (N+2)^-a for N >= 1; compare with integrals
    lo = (M + 4) ** (1 - a) / (a - 1)
    hi = (M + 2) ** (1 - a) / (a - 1)
    return head + lo, head + hi


def root_B(extra=(), M=400000, tol=1e-7):
    """Bracket of the root of B_nesting(a) + sum extra^-a = 1 (floating point)."""
    def val(a, i):
        return B_nesting(a, M)[i] + sum(float(r) ** (-a) for r in extra)

    out = []
    for i in (0, 1):
        lo, hi = 1.3, 2.5
        while hi - lo > tol:
            m = (lo + hi) / 2
            if val(m, i) > 1:
                lo = m
            else:
                hi = m
        out.append((lo + hi) / 2)
    return tuple(out)
