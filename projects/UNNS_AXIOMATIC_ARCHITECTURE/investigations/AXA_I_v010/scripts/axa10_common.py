"""AXA-I v010 shared routines (standard library only, exact integer arithmetic).
Degree-k nesting: r_N = (N+1)^k / N^(k-1); a step with label N is admissible from x iff N^(k-1) | x, and then
y = x * r_N.  Local rings are handled through finite quotients (digit lifting / exhaustive enumeration)."""
import math, random
from fractions import Fraction


def egcd(a, b):
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


class Lattice:
    """Integer row lattice in sparse form with coefficient tracking: rows are dicts coordinate->integer;
    `combo` records the integer combination of the added generators that gives each pivot row."""

    def __init__(self, track=False):
        self.piv = {}
        self.track = track
        self.n = 0

    def add(self, r, tag=None):
        r = {c: v for c, v in r.items() if v}
        cb = {self.n: 1} if self.track else None
        self.n += 1
        while r:
            c = min(r)
            if c not in self.piv:
                if r[c] < 0:
                    r = {cc: -vv for cc, vv in r.items()}
                    if self.track:
                        cb = {i: -v for i, v in cb.items()}
                self.piv[c] = (r, cb)
                return
            p, pc = self.piv[c]
            a, b = r[c], p[c]
            if a % b == 0:
                f = a // b
                for cc, vv in p.items():
                    nv = r.get(cc, 0) - f * vv
                    if nv:
                        r[cc] = nv
                    else:
                        r.pop(cc, None)
                if self.track:
                    for i, v in pc.items():
                        nv = cb.get(i, 0) - f * v
                        if nv:
                            cb[i] = nv
                        else:
                            cb.pop(i, None)
            else:
                g, x, y = egcd(b, a)
                newp, oth = {}, {}
                for cc in set(p) | set(r):
                    v1 = x * p.get(cc, 0) + y * r.get(cc, 0)
                    if v1:
                        newp[cc] = v1
                    v2 = (a // g) * p.get(cc, 0) - (b // g) * r.get(cc, 0)
                    if v2:
                        oth[cc] = v2
                if self.track:
                    ncb, ocb = {}, {}
                    for i in set(pc) | set(cb):
                        v1 = x * pc.get(i, 0) + y * cb.get(i, 0)
                        if v1:
                            ncb[i] = v1
                        v2 = (a // g) * pc.get(i, 0) - (b // g) * cb.get(i, 0)
                        if v2:
                            ocb[i] = v2
                    self.piv[c] = (newp, ncb)
                    cb = ocb
                else:
                    self.piv[c] = (newp, None)
                r = oth

    def reduce(self, v):
        """Return (remainder vector, combination of generators used)."""
        v = {c: x for c, x in v.items() if x}
        used = {}
        while v:
            c = min(v)
            if c not in self.piv or v[c] % self.piv[c][0][c]:
                return v, used
            p, pc = self.piv[c]
            f = v[c] // p[c]
            for cc, vv in p.items():
                nv = v.get(cc, 0) - f * vv
                if nv:
                    v[cc] = nv
                else:
                    v.pop(cc, None)
            if self.track:
                for i, w in pc.items():
                    nv = used.get(i, 0) + f * w
                    if nv:
                        used[i] = nv
                    else:
                        used.pop(i, None)
        return {}, used

    def contains(self, v):
        return not self.reduce(v)[0]


# ---------------------------------------------------------------- T69 algebraic certificate
def local_relations(k):
    """Relations (rows over the 12 generators below) used in the proof of AXA-T69 for a generic label N (all classes
    invertible).  Generators: a=[N] b=[N+1] c=[2N] d=[2N+1] e=[2N+2] f=[-N-1] g=[-N] h=[-2N-1] i=[-2N] j=[-2N-2]
    t=[2] m=[-1]."""
    names = "a b c d e f g h i j t m".split()
    ix = {nm: n for n, nm in enumerate(names)}

    def vec(**kw):
        return {ix[n]: v for n, v in kw.items() if v}

    rels = [vec(a=k - 1, b=-k),     # label N:        (k-1)[N]      = k[N+1]
            vec(f=k - 1, g=-k),     # label -N-1:     (k-1)[-N-1]   = k[-N]
            vec(c=k - 1, d=-k),     # label 2N
            vec(h=k - 1, i=-k),     # label -2N-1
            vec(d=k - 1, e=-k),     # label 2N+1
            vec(j=k - 1, h=-k),     # label -2N-2
            vec(c=1, t=-1, a=-1),   # [2N]    = [2]  + [N]
            vec(e=1, t=-1, b=-1),   # [2N+2]  = [2]  + [N+1]
            vec(f=1, m=-1, b=-1),   # [-N-1]  = [-1] + [N+1]
            vec(g=1, m=-1, a=-1),   # [-N]    = [-1] + [N]
            vec(h=1, m=-1, d=-1),   # [-2N-1] = [-1] + [2N+1]
            vec(i=1, m=-1, c=-1),   # [-2N]   = [-1] + [2N]
            vec(j=1, m=-1, e=-1),   # [-2N-2] = [-1] + [2N+2]
            vec(t=1),               # [2] = 0   (inherited integer connectivity, IAS-I v002 T1)
            vec(m=1)]               # [-1] = 0  (label -2)
    return rels, ix


def local_certificate(k):
    """Return (coefficients c_i with  sum c_i * rel_i = e_a, i.e. [N] = 0 in the group presented by the relations)."""
    rels, ix = local_relations(k)
    L = Lattice(track=True)
    for r in rels:
        L.add(r)
    rem, used = L.reduce({ix["a"]: 1})
    return (None if rem else used), rels


# ---------------------------------------------------------------- quadratic rings Z[theta]/(p^M)
class QRing:
    """O = Z[theta], theta^2 = s*theta + t, modulo p^M.  Elements are pairs (a, b) = a + b*theta."""

    def __init__(self, p, s, t, M):
        self.p, self.s, self.t, self.M = p, s, t, M
        self.P = p ** M

    def mul(self, x, y):
        a, b = x
        c, d = y
        return ((a * c + b * d * self.t) % self.P, (a * d + b * c + self.s * b * d) % self.P)

    def add(self, x, y):
        return ((x[0] + y[0]) % self.P, (x[1] + y[1]) % self.P)

    def sub(self, x, y):
        return ((x[0] - y[0]) % self.P, (x[1] - y[1]) % self.P)

    def scal(self, n, x):
        return ((n * x[0]) % self.P, (n * x[1]) % self.P)

    def pw(self, x, e):
        r, b = (1, 0), x
        while e:
            if e & 1:
                r = self.mul(r, b)
            b = self.mul(b, b)
            e >>= 1
        return r

    def norm(self, x):
        a, b = x
        return a * a + self.s * a * b - self.t * b * b

    def is_unit(self, x):
        return self.norm(x) % self.p != 0

    def inv(self, x):
        a, b = x
        n = self.norm(x) % self.P
        ni = pow(n, -1, self.P)
        conj = ((a + self.s * b) % self.P, (-b) % self.P)
        return (conj[0] * ni % self.P, conj[1] * ni % self.P)

    def units(self):
        return [(a, b) for a in range(self.P) for b in range(self.P) if self.is_unit((a, b))]


def unit_index(p, s, t, M, k):
    """[U : U^k] computed modulo p^M (valid once the principal units of level p^M lie in U^k)."""
    R = QRing(p, s, t, M)
    U = R.units()
    pw = {R.pw(u, k) for u in U}
    assert len(U) % len(pw) == 0
    return len(U) // len(pw)


def vp(n, p):
    if n == 0:
        return 10 ** 9
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def roots_of_unity_order(p, f, e):
    """|mu(K)| for the quadratic fields used here is supplied by the caller table; helper for the formula."""
    return (p ** f - 1) * p ** e


def predicted_index(k, m, p, a, d):
    return math.gcd(k, m) * p ** (a * d)


# ---------------------------------------------------------------- Gaussian translation-ratio subgroup
GPRIMES = [(1, 1), (2, 1), (2, -1), (3, 0), (3, 2), (3, -2), (4, 1), (4, -1), (5, 2), (5, -2), (5, 4), (5, -4),
           (6, 1), (6, -1), (7, 2), (7, -2), (6, 5), (6, -5)]   # Gaussian primes of norm 2,5,9,13,17,29,41,37,53,61


def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gdivexact(z, pr):
    """z / pr if exact else None."""
    n = pr[0] ** 2 + pr[1] ** 2
    w = gmul(z, (pr[0], -pr[1]))
    if w[0] % n == 0 and w[1] % n == 0:
        return (w[0] // n, w[1] // n)
    return None


GUNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def gcoords(z, primes=GPRIMES):
    """z = i^u * prod pi^e  ->  (e_1..e_P, u mod 4) or None if z has a prime factor outside the list."""
    if z == (0, 0):
        return None
    e = []
    for pr in primes:
        c = 0
        while True:
            q = gdivexact(z, pr)
            if q is None:
                break
            z = q
            c += 1
        e.append(c)
    if z in GUNITS:
        return e + [GUNITS.index(z)]
    return None
