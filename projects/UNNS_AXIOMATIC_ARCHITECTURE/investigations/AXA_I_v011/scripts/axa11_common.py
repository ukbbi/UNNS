"""AXA-I v011 shared routines (generator side). Standard library only."""
from fractions import Fraction as F
import math, random, cmath


def arctan_inv(n, D):
    """floor(10^D * arctan(1/n)) up to a few units, integer arithmetic."""
    one = 10 ** (D + 10)
    term = one // n
    s = term
    n2 = n * n
    k = 1
    while term:
        term //= n2
        k += 2
        s += term // k if (k // 2) % 2 == 0 else -(term // k)
    return s // 10 ** 10


def pi_frac(D=330):
    p = 16 * arctan_inv(5, D) - 4 * arctan_inv(239, D)
    return F(p, 10 ** D)


def e_frac(D=330):
    one = 10 ** (D + 10)
    s, t, n = 0, one, 0
    while t:
        s += t
        n += 1
        t //= n
    return F(s // 10 ** 10, 10 ** D)


def sqrt_frac(m, D=330):
    return F(math.isqrt(m * 10 ** (2 * D)), 10 ** D)


def iroot(n, k):
    """exact floor k-th root of n >= 0 by integer Newton."""
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + k - 1) // k)
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def is_kth_power(n, k):
    if n < 0:
        return k % 2 == 1 and is_kth_power(-n, k)
    r = iroot(n, k)
    return r ** k == n


def v2(n):
    return (n & -n).bit_length() - 1


def build_history(k, exps):
    """Admissible positive-integer history from x0=1 with active labels 2^a (a in exps), padded by label-1 steps.
    returns list of dicts per active step: s (padding steps so far), x (state)."""
    x, s, out = 1, 0, []
    for a in exps:
        need = (k - 1) * a
        while v2(x) < need:                      # label 1: N^(k-1)=1 divides x; multiplies by 2^k
            x <<= k
            s += 1
        N = 1 << a
        num = x * (N + 1) ** k
        assert num % (N ** (k - 1)) == 0
        x = num // (N ** (k - 1))                # admissible active step
        out.append({"s": s, "x": x})
    return out


def liouville_exps(m):
    a, s, out = 1, 1, [1]
    for j in range(1, m):
        a = (j + 3) * s
        s += a
        out.append(a)
    return out


def greedy_dyadic(x, terms):
    """x>1 rational approximation (Fraction). a_j = min{a>=1 : 1+2^-a <= r}; r <- r/(1+2^-a)."""
    r, out = x, []
    for _ in range(terms):
        if r == 1:
            break
        a = 1
        while 1 + F(1, 1 << a) > r:
            a += 1
        out.append(a)
        r = r / (1 + F(1, 1 << a))
    return out, r


def durand_kerner(coeffs, iters=500):
    n = len(coeffs) - 1
    roots = [(0.4 + 0.9j) ** i for i in range(n)]
    for _ in range(iters):
        new = []
        for i, z in enumerate(roots):
            p = 0
            for c in coeffs:
                p = p * z + c
            q = 1
            for j, w in enumerate(roots):
                if j != i:
                    q *= (z - w)
            new.append(z - p / q if q != 0 else z + 1e-6)
        roots = new
    return roots


def mult_real(N, k):
    return (N + 1) ** k / N ** (k - 1)


def bisect(f, lo, hi, it=200):
    flo = f(lo)
    for _ in range(it):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2
