"""IAS-I v002 core routines. Standard library only; exact integer and rational arithmetic."""
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm


def ratio(N, k=2):
    """Ratio of label N in the grammar G_k: (N+1)^k / N^(k-1)."""
    return Fraction((N + 1) ** k, N ** (k - 1))


@lru_cache(maxsize=None)
def factor(n):
    f, p = [], 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            f.append((p, e))
        p += 1 if p == 2 else 2
    if n > 1:
        f.append((n, 1))
    return tuple(f)


def vp(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def is_prime(n):
    return n > 1 and factor(n) == ((n, 1),)


def divisors_of_root(n, m=1):
    """All d with d^m | n, increasing."""
    ds = [1]
    for p, e in factor(n):
        ds = [d * p ** i for d in ds for i in range(e // m + 1)]
    return sorted(ds)


def labels(x, k=2):
    """Labels admissible at x: N with N^(k-1) | x."""
    return divisors_of_root(x, k - 1)


def step(x, N, k=2):
    m = N ** (k - 1)
    assert x % m == 0, (x, N, k)
    return x // m * (N + 1) ** k


@lru_cache(maxsize=None)
def upper(x, k=2):
    return tuple(step(x, N, k) for N in labels(x, k))


@lru_cache(maxsize=None)
def lower(y, k=2):
    out = []
    for d in divisors_of_root(y, k):
        if d >= 2:
            N = d - 1
            out.append(y // d ** k * N ** (k - 1))
    return tuple(out)


def out_degree(x, k=2):
    n = 1
    for _, e in factor(x):
        n *= e // (k - 1) + 1
    return n


def one_step(a, b, k=2):
    """True if b is obtained from a by one step."""
    q = Fraction(b, a)
    if q <= 1:
        return False
    r = round(q.numerator ** (1.0 / k))
    for d in range(max(r - 3, 2), r + 4):
        N = d - 1
        if q.numerator == d ** k and q.denominator == N ** (k - 1):
            return True
    return False


# ------------------------------------------------ connectivity certificates (T1)
def remove_prime(s, p, k, memo=None):
    """A path (list of states, consecutive ones joined by one step in some direction) from s to s//p."""
    assert s % p == 0
    h = s // p

    def two_pow_k(t):          # t*2^k -> t           (label 1, traversed downwards)
        return [t * 2 ** k, t]

    def remove(t, n):          # path from t to t//n, n composed of smaller primes
        path = [t]
        for q, e in factor(n):
            for _ in range(e):
                path += remove_prime(path[-1], q, k)[1:]
        return path

    def B(t):                  # t*3^(k-1) -> t       (label 3, then label 1 twice)
        return [t * 3 ** (k - 1), t * 4 ** k, t * 2 ** k, t]

    def C(t):                  # t*2^(k-1) -> t*3     (label 2, then B)
        return [t * 2 ** (k - 1)] + B(3 * t)

    if p == 2:
        path = [s]
        for _ in range(k - 2):                       # append k-2 factors 2^k
            path.append(path[-1] * 2 ** k)
        state = path[-1]
        assert state == h * 2 ** ((k - 1) ** 2)
        for i in range(k - 1):                       # replace 2^(k-1) by 3
            path += C(state // 2 ** (k - 1))[1:]
            state = path[-1]
        assert state == h * 3 ** (k - 1)
        path += B(h)[1:]
        return path
    if p == 3:
        down = C(h)                                  # h*2^(k-1) -> h*3
        path = down[::-1]                            # h*3 -> h*2^(k-1)
        return path + remove(path[-1], 2 ** (k - 1))[1:]

    def removeK1(t):           # t*p^(k-1) -> t       (label p)
        up = t * (p + 1) ** k
        return [t * p ** (k - 1)] + remove(up, (p + 1) ** k)

    def removeK(t):            # t*p^k -> t           (label p-1)
        low = t * (p - 1) ** (k - 1)
        return [t * p ** k] + remove(low, (p - 1) ** (k - 1))

    first = removeK1(s)[::-1]                        # s -> s*p^(k-1) = h*p^k
    return first + removeK(h)[1:]


# ------------------------------------------------ diamonds above one state
def common_upper(x, a, b, k=2):
    """True if the covers of x with labels a and b have a common upper cover."""
    u, v = step(x, a, k), step(x, b, k)
    return bool(set(upper(u, k)) & set(upper(v, k)))


def universal_covers(x, k=2):
    """Labels of upper covers of x sharing a common upper cover with every other upper cover."""
    L = labels(x, k)
    up = {a: set(upper(step(x, a, k), k)) for a in L}
    return [a for a in L if all(up[a] & up[b] for b in L if b != a)]
