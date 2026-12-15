"""AXA-I v012 shared helpers (generator side).  UNNS Research Collective.
Exact integer / Fraction arithmetic only; floats appear only in reported ratios."""
import math, random
from fractions import Fraction

# ---------- elementary number theory ----------
def v_p(n, p):
    c = 0
    while n % p == 0:
        n //= p; c += 1
    return c

def factorize(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1; n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

def iroot(n, k):
    if n < 2: return n
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid ** k <= n: lo = mid
        else: hi = mid - 1
    return lo

def is_kth_power(n, k):
    return iroot(n, k) ** k == n

# ---------- nesting step, admissibility ----------
def admissible(k, x, N):
    return x % (N ** (k - 1)) == 0

def apply_label(k, x, N):
    assert admissible(k, x, N), (k, x, N)
    return x // (N ** (k - 1)) * (N + 1) ** k

# ---------- dyadic schedules: exponent lists a_j, N_j = 2^{a_j} ----------
def sched_c(cseq, M):
    """N_1=2, N_{m+1}=A_m^{c_m}: a_1=1, a_{m+1}=c_m*s_m.  cseq(m) -> c_m (m>=1)."""
    a = [1]; s = [1]
    for m in range(1, M):
        a.append(cseq(m) * s[-1]); s.append(s[-1] + a[-1])
    return a, s

def partial(a, m):
    """(B_m, s_m): Q_m = B_m / 2^{s_m}, B_m = prod (2^{a_j}+1) is odd."""
    B = 1; s = 0
    for j in range(m):
        B *= (1 << a[j]) + 1; s += a[j]
    return B, s

def diff_pair(a, m, J):
    """Q_J - Q_m = num / 2^{s_J} (exact integers)."""
    Bm, sm = partial(a, m); BJ, sJ = partial(a, J)
    return BJ - Bm * (1 << (sJ - sm)), sJ

def neglog2(num, sJ):
    """-log2(num/2^sJ)"""
    return sJ - math.log2(num)

# ---------- constants (integer arithmetic) ----------
def atan_inv(n, one):
    x = one // n; s = x; n2 = n * n; k = 1; sign = -1
    while x:
        x //= n2; k += 2; s += sign * (x // k); sign = -sign
    return s

def pi_fixed(bits):
    one = 1 << (bits + 16)
    p = 4 * (4 * atan_inv(5, one) - atan_inv(239, one))
    return Fraction(p, one)

def e_fixed(bits):
    s = Fraction(0); t = Fraction(1); n = 0
    eps = Fraction(1, 1 << (bits + 8))
    while t > eps:
        s += t; n += 1; t /= n
    return s

def sqrt_fixed(n, bits):
    return Fraction(math.isqrt(n << (2 * bits)), 1 << bits)

# ---------- greedy dyadic product expansion (T78) ----------
def greedy(x, nterms, maxa):
    """x: Fraction > 1.  returns list a_1.. (stops at nterms or when a > maxa)."""
    r = x; a = []
    for _ in range(nterms):
        if r == 1: break
        y = 1 / (r - 1)
        t = -((-y.numerator) // y.denominator)          # ceil(y)
        aj = max(1, (t - 1).bit_length())
        if aj > maxa: break
        a.append(aj)
        r = r / (1 + Fraction(1, 1 << aj))
    return a

# ---------- divisibility preparation (T85) ----------
def prep(k, x, D):
    """Return (x', labels): an admissible word from x to a multiple of D."""
    if D == 1 or x % D == 0:
        return x, []
    f = factorize(D)
    p = max(f); b = f[p]
    labels = []
    while v_p(x, p) < b:
        t = -(-(b - v_p(x, p)) // k)                    # applications still needed
        x, w = prep(k, x, (p - 1) ** ((k - 1) * t))
        labels += w
        for _ in range(t):
            x = apply_label(k, x, p - 1); labels.append(p - 1)
    Dp = D // p ** b
    x, w = prep(k, x, Dp)
    labels += w
    assert x % D == 0
    return x, labels

# ---------- q-series (T84), integer coefficient lists truncated at order n ----------
def smul(A, B, n):
    C = [0] * (n + 1)
    for i, ai in enumerate(A):
        if ai == 0: continue
        for j, bj in enumerate(B):
            if i + j > n: break
            C[i + j] += ai * bj
    return C

def spow(A, e, n):
    R = [1] + [0] * n
    for _ in range(e): R = smul(R, A, n)
    return R

def sinv(A, n):          # A[0] == 1
    R = [0] * (n + 1); R[0] = 1
    for i in range(1, n + 1):
        R[i] = -sum(A[j] * R[i - j] for j in range(1, i + 1))
    return R

def prod_series(sign, n):
    P = [1] + [0] * n
    for m in range(1, n + 1):
        F = [0] * (n + 1); F[0] = 1; F[m] += sign
        P = smul(P, F, n)
    return P

def sigma3(m):
    return sum(d ** 3 for d in range(1, m + 1) if m % d == 0)

# ---------- two-degree reconstruction (T87): fields Q, Q(i), Q(sqrt2) ----------
class QF:
    """a + b*sqrt(d) over Q (d=1 means plain Q with b=0)."""
    def __init__(self, a, b=0, d=1):
        self.a = Fraction(a); self.b = Fraction(b); self.d = d
    def __add__(s, o): return QF(s.a + o.a, s.b + o.b, s.d)
    def __sub__(s, o): return QF(s.a - o.a, s.b - o.b, s.d)
    def __mul__(s, o): return QF(s.a * o.a + s.d * s.b * o.b, s.a * o.b + s.b * o.a, s.d)
    def inv(s):
        n = s.a * s.a - s.d * s.b * s.b
        return QF(s.a / n, -s.b / n, s.d)
    def __truediv__(s, o): return s * o.inv()
    def __eq__(s, o): return s.a == o.a and s.b == o.b
    def iszero(s): return s.a == 0 and s.b == 0
    def pw(s, n):
        r = QF(1, 0, s.d)
        for _ in range(n): r = r * s
        return r

def rand_elt(rng, d):
    def r(): return Fraction(rng.randint(-9, 9), rng.randint(1, 6))
    if d == 1: return QF(r(), 0, 1)
    return QF(r(), r(), d)
