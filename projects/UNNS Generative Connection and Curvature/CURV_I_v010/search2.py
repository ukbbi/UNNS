import sys, itertools, numpy as np, sympy as sp
from search import smooth_pairs, vec
def run(P, bound):
    labs = smooth_pairs(P, bound); V = np.array([vec(N, P) for N in labs], dtype=np.int64); n = len(labs)
    # collinear triples
    def gram_det(X, Y, Z):   # det of Gram of rows (batch) X,Y,Z : shape (m,k)
        g = lambda A, B: (A * B).sum(1)
        a, b, c, d, e, f = g(X, X), g(X, Y), g(X, Z), g(Y, Y), g(Y, Z), g(Z, Z)
        return a * (d * f - e * e) - b * (b * f - c * e) + c * (b * e - c * d)
    def gram2(X, Y):
        return (X * X).sum(1) * (Y * Y).sum(1) - ((X * Y).sum(1)) ** 2
    col = set()
    for i, j, l in itertools.combinations(range(n), 3):
        u = V[j] - V[i]; w = V[l] - V[i]
        if (u @ u) * (w @ w) - (u @ w) ** 2 == 0: col.add((i, j, l))
    found = []
    for i, j, l in itertools.combinations(range(n), 3):
        if (i, j, l) in col: continue
        ds = np.arange(l + 1, n)
        if len(ds) == 0: continue
        X = np.tile(V[j] - V[i], (len(ds), 1)); Y = np.tile(V[l] - V[i], (len(ds), 1)); Z = V[ds] - V[i]
        hit = ds[gram_det(X, Y, Z) == 0]
        for d in hit:
            quad = (i, j, l, int(d))
            if any(t in col for t in itertools.combinations(quad, 3)): continue
            found.append(quad)
    out = []
    for q in found:
        A = sp.Matrix([[1] * 4] + [[int(V[k][r]) for k in q] for r in range(V.shape[1])])
        ns = A.nullspace(); assert len(ns) == 1
        c = ns[0]; den = sp.ilcm(*[x.q for x in c]); c = [int(x * den) for x in c]
        g = np.gcd.reduce(np.abs(c)); c = [int(x // g) for x in c]
        out.append(([labs[k] for k in q], c))
    return labs, [[labs[k] for k in t] for t in col], out
if __name__ == "__main__":
    P = [int(x) for x in sys.argv[1].split(',')]; b = int(float(sys.argv[2]))
    labs, col, out = run(P, b)
    cvx = [o for o in out if np.prod(o[1]) > 0]; ins = [o for o in out if np.prod(o[1]) < 0]
    par = [o for o in out if len(set(abs(x) for x in o[1])) == 1]
    print("primes<=%d labels %d collinear triples %d circuits %d convex %d interior %d parallelogram %d" % (P[-1], len(labs), len(col), len(out), len(cvx), len(ins), len(par)))
    print("collinear:", col[:10]); print("interior:", ins[:10]); print("parallelogram:", par[:10])
