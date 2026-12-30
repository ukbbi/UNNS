"""Cross-check of the exponents of the integer examples, computed from the definition of curvature.

Shares no code with verify_mics_i_v001_1.py. For parameters theta = t u with t large it computes the metric and the
third cumulants of the step law, the curvature operator of the Hessian metric, and measures
rho = log|R - 1/4| / t, V = -log sqrt(det g) / t and delta = -2 log(d) / t, where d^2 is the smallest mass off a facet.
On explicit extremal level profiles of all five alphabets these are measured as difference quotients between two values
of t, which removes the bounded term.  Random directions must satisfy V/rho >= q* and 2 rho/delta <= Gamma* (up to the error of order 1/t).
"""
import itertools, json, random
from fractions import Fraction
from mpmath import mp, mpf, matrix, exp, log, sqrt, cholesky, eigsy

mp.dps = 700

def vec(n, primes):
    out = []
    for p in primes:
        k = 0
        while n % p == 0:
            n //= p; k += 1
        out.append(k)
    assert n == 1
    return out

def points(labels, primes):
    return [[2*a - b for a, b in zip(vec(N+1, primes), vec(N, primes))] for N in labels]

def basis_columns(W):
    """Coordinates of the points in a basis of their affine span (exact)."""
    D = [[Fraction(x - y) for x, y in zip(w, W[0])] for w in W]
    rows, piv = [r[:] for r in D], []
    cols = len(D[0]); used = 0
    for c in range(cols):
        r = next((i for i in range(used, len(rows)) if rows[i][c]), None)
        if r is None: continue
        rows[used], rows[r] = rows[r], rows[used]
        for i in range(used+1, len(rows)):
            f = rows[i][c] / rows[used][c]
            rows[i] = [a - f*b for a, b in zip(rows[i], rows[used])]
        used += 1; piv.append(c)
    return [[int(D[i][c]) for c in piv] for i in range(len(W))]

def facets(X):
    """Label sets of the facets of conv(X), found exactly."""
    r = len(X[0]); out = set()
    def det(M):
        M = [[Fraction(a) for a in row] for row in M]; d = Fraction(1); n = len(M)
        for c in range(n):
            p = next((i for i in range(c, n) if M[i][c]), None)
            if p is None: return Fraction(0)
            if p != c: M[c], M[p] = M[p], M[c]; d = -d
            d *= M[c][c]
            for i in range(c+1, n):
                f = M[i][c] / M[c][c]; M[i] = [a - f*b for a, b in zip(M[i], M[c])]
        return d
    for S in itertools.combinations(range(len(X)), r):
        base = X[S[0]]
        E = [[a-b for a, b in zip(X[i], base)] for i in S[1:]]
        side = [det(E + [[a-b for a, b in zip(x, base)]]) for x in X]
        if any(side) and (all(s >= 0 for s in side) or all(s <= 0 for s in side)):
            out.add(frozenset(i for i, s in enumerate(side) if s == 0))
    return list(out)

def measure(X, F, u, t):
    r, m = len(X[0]), len(X)
    h = [t*sum(mpf(a)*b for a, b in zip(x, u)) for x in X]
    top = max(h); e = [exp(v-top) for v in h]; Z = sum(e); p = [v/Z for v in e]
    mean = [sum(p[i]*X[i][a] for i in range(m)) for a in range(r)]
    c = [[X[i][a]-mean[a] for a in range(r)] for i in range(m)]
    g = matrix(r, r)
    for a in range(r):
        for b in range(r): g[a, b] = sum(p[i]*c[i][a]*c[i][b] for i in range(m))
    L = cholesky(g); Li = L**-1
    z = [[sum(Li[a, b]*c[i][b] for b in range(r)) for a in range(r)] for i in range(m)]   # g-orthonormal frame
    T = [[[sum(p[i]*z[i][a]*z[i][b]*z[i][k] for i in range(m)) for k in range(r)] for b in range(r)] for a in range(r)]
    pairs = list(itertools.combinations(range(r), 2))
    M = matrix(len(pairs), len(pairs))
    for I, (a, b) in enumerate(pairs):
        for J, (cc, d) in enumerate(pairs):
            M[I, J] = -sum(T[a][cc][k]*T[b][d][k] - T[a][d][k]*T[b][cc][k] for k in range(r))/4   # R
        M[I, I] -= mpf(1)/4                                                                       # R - 1/4
    with mp.workdps(60):
        nrm = max(abs(v) for v in eigsy(+M, eigvals_only=True))
    logdet = sum(log(L[a, a]) for a in range(r))
    d2 = min(sum(p[i] for i in range(m) if i not in f) for f in F)
    return log(nrm)/t, -logdet/t, -log(d2)/t

def direction(X, levels):
    """u with <x_i,u> = -level_i + const."""
    r = len(X[0])
    for S in itertools.combinations(range(1, len(X)), r):
        A = matrix([[X[i][a]-X[0][a] for a in range(r)] for i in S])
        try: u = mp.lu_solve(A, matrix([levels[0]-levels[i] for i in S]))
        except ZeroDivisionError: continue
        for i in range(len(X)):
            assert abs(sum((X[i][a]-X[0][a])*u[a] for a in range(r)) - (levels[0]-levels[i])) < mpf(10)**-100
        return [u[a] for a in range(r)]

CASES = [  # labels, primes, q*, Gamma*, level profile for q*, level profile for Gamma*
    ([3,4,5,6,7,8], [2,3,5,7], Fraction(19,18), Fraction(5), [0,9,1,0,9,9], [2,5,0,5,5,2]),
    ([1,5,7,9,20,125], [2,3,5,7], Fraction(7,4), Fraction(8,3), [2,2,1,2,2,0], [0,4,3,4,3,4]),
    ([1,2,5,7,8,35], [2,3,5,7], Fraction(3,2), Fraction(2), [2,0,1,2,1,2], [2,0,1,2,1,2]),
    ([1,2,3,4,5], [2,3,5], Fraction(11,10), Fraction(2), [1,0,5,5,5], [0,3,3,8,8]),
    ([1,2,3,5,8], [2,3,5], Fraction(5,4), Fraction(2), [3,2,3,0,0], [1,1,1,0,1]),
]

def rates(X, F, u, t0=mpf(120), t1=mpf(150)):
    """difference quotients of (log|R-1/4|, -log sqrt(det g), -log d^2)."""
    a, b = measure(X, F, u, t0), measure(X, F, u, t1)
    return [(y*t1 - x*t0)/(t1 - t0) for x, y in zip(a, b)]

random.seed(20261228)
result, ok = [], True
for labels, primes, q, G, prof_q, prof_G in CASES:
    X = basis_columns(points(labels, primes)); F = facets(X); r = len(X[0])
    t = mpf(150)
    rec = dict(labels=labels, rank=r, facets=len(F), q_star=str(q), Gamma_star=str(G))
    rho, V, _ = rates(X, F, direction(X, prof_q))
    rec["V_over_rho_on_profile"] = float(V/rho); ok &= abs(V/rho - mpf(q.numerator)/q.denominator) < mpf(10)**-6
    rho, _, delta = rates(X, F, direction(X, prof_G))
    rec["2rho_over_delta_on_profile"] = float(2*rho/delta); ok &= abs(2*rho/delta - mpf(G.numerator)/G.denominator) < mpf(10)**-6
    lo, hi, used = mpf(10**9), mpf(0), 0
    for _ in range(150):
        u = [mpf(random.gauss(0, 1)) for _ in range(r)]
        n = sqrt(sum(a*a for a in u)); u = [a/n for a in u]
        rho, V, delta = measure(X, F, u, t)
        if rho*t > 15: lo = min(lo, V/rho); hi = max(hi, 2*rho/delta); used += 1
    rec.update(random_directions_with_growth=used, smallest_V_over_rho=float(lo), largest_2rho_over_delta=float(hi))
    ok &= lo > mpf(q.numerator)/q.denominator - 0.1 and hi < mpf(G.numerator)/G.denominator + 0.25
    result.append(rec); print(rec, flush=True)
json.dump(dict(all_consistent=bool(ok), cases=result), open("crosscheck_mics_i_v001_1.json", "w"), indent=1)
print("all_consistent", bool(ok))
