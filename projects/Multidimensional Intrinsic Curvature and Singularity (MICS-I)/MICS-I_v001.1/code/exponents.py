"""Exponents of one-relation configurations.

Three independent routes:
  * mics_core.RankOne.exponents : enumeration of all rays of the level-ordering arrangement;
  * two_level                   : the nested two-level profiles (two-level theorem);
  * q_from_relation, gamma_formula : formulas in the relation alone.
"""
import itertools, math
from fractions import Fraction as F
from mics_core import greedy_basis

def gamma_formula(a):
    """2 max(1, S/tau) for a relation with at least four non-zero entries."""
    S = sum(x for x in a if x > 0); best = F(1)
    for sg in (1, -1):
        C = sorted(sg * x for x in a if sg * x > 0)
        if len(C) >= 4: best = max(best, F(S, sum(C[:3])))
    return 2 * best

def profiles(a):
    """nested two-level level profiles satisfying sum a_i d_i = 0 and min d = 0."""
    m = len(a); s = [0] * (1 << m)
    for S in range(1, 1 << m): s[S] = s[S & (S - 1)] + a[(S & -S).bit_length() - 1]
    for B in range(1, (1 << m) - 1):
        if s[B] == 0: yield [(B >> i) & 1 for i in range(m)]
        A = (B - 1) & B
        while A:
            if s[A] * s[B] < 0:
                yield [abs(s[B]) * ((A >> i) & 1) + abs(s[A]) * ((B >> i) & 1) for i in range(m)]
            A = (A - 1) & B

def evaluate(R, d):
    """(rho, V, delta_boundary) of a level profile for a RankOne configuration."""
    W = R.W; m = len(W)
    B = tuple(greedy_basis(W, sorted(range(m), key=lambda i: (d[i], i)))); db = [d[b] for b in B]
    mins = R.minors(B); rho = None
    if mins:
        rho = (max(F(db[k] + db[l] + db[n] + db[p], 2) for (k, l), (n, p) in mins)
               - max(d[j] for j in range(m) if R.a[j]))
    V = F(sum(db[1:]), 2)
    ds = max(min(d[j] for j in range(m) if j not in G) for G in R.facets)
    return rho, V, ds

def two_level(R):
    q = None; G = F(0)
    for d in profiles(R.a):
        rho, V, ds = evaluate(R, d)
        if rho is None or rho <= 0: continue
        if q is None or V / rho < q: q = V / rho
        G = max(G, F(2) * rho / ds)
    return q, G

def q_from_relation(a):
    """integrability threshold of a circuit (all a_i non-zero) from the relation alone."""
    m = len(a); best = None
    for d in profiles(a):
        o = sorted(d, reverse=True); D, x, z, w = o[:4]
        gen = x + z - D
        if gen <= 0 and x + F(z + w, 2) - D <= 0: continue
        cand = [i for i in range(m) if d[i] >= z]
        nz = any(sorted((d[i], d[j], d[k]), reverse=True) == [D, x, z] and a[i] + a[j] + a[k] != 0
                 for i, j, k in itertools.combinations(cand, 3))
        rho = F(gen) if nz else x + F(z + w, 2) - D
        if rho > 0:
            q = F(sum(d) - D, 2) / rho
            if best is None or q < best: best = q
    return best

def four_label_witness(a):
    """is there a set Q of four labels and v in Q with 0 <= a(Q)/a_v < 1 ?"""
    for Q in itertools.combinations(range(len(a)), 4):
        s = sum(a[i] for i in Q)
        if any(0 <= s * (1 if a[v] > 0 else -1) < abs(a[v]) for v in Q): return True
    return False

def exceptional(a):
    """a proportional to (2 (k times), -1 (2k times)), k >= 2, up to order."""
    pos = sorted(x for x in a if x > 0); neg = sorted(-x for x in a if x < 0)
    for P, N in ((pos, neg), (neg, pos)):
        if len(set(P)) == 1 and len(set(N)) == 1 and P[0] == 2 * N[0] and len(N) == 2 * len(P) >= 4:
            return True
    return False

def factor(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def displacement(N, primes):
    """exponent vector of r_N = (N+1)^2 / N over the given primes."""
    a = factor(N + 1); b = factor(N)
    return [2 * a.get(p, 0) - b.get(p, 0) for p in primes]

def lattice_coordinates(D):
    """integer coordinates of the differences D[i]-D[0] in a basis of the lattice they generate."""
    n = len(D[0])
    V = [[D[i][k] - D[0][k] for k in range(n)] for i in range(len(D))]
    gens = [v[:] for v in V[1:]]; basis = []
    for c in range(n):
        while True:
            nz = [g for g in gens if g[c] != 0]
            if len(nz) <= 1: break
            piv = min(nz, key=lambda g: abs(g[c]))
            for g in nz:
                if g is not piv:
                    q = g[c] // piv[c]
                    for k in range(n): g[k] -= q * piv[k]
        nz = [g for g in gens if g[c] != 0]
        if nz: basis.append((c, nz[0])); gens.remove(nz[0])
    W = []
    for v in V:
        v = v[:]; co = []
        for c, b in basis:
            q = F(v[c], b[c]); assert q.denominator == 1; co.append(int(q))
            v = [x - int(q) * y for x, y in zip(v, b)]
        assert not any(v); W.append(tuple(co))
    return W
