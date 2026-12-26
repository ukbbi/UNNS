#!/usr/bin/env python3
"""ASCI-I v014.2 verification (groups V1-V8). Run from this folder:  python3 asci_i_v014_2_verify.py
Recomputes the exact and cheap items; reads ./logs for the lattice sums produced by the C programs there
and for the Monte Carlo / scan data of v014 and v014.1.  V1c (all faces of the slab polytopes) takes a few minutes.
Writes asci_i_v014_2_verify.json."""
import json, math, os, re, sys, random
from fractions import Fraction as F
import numpy as np
from scipy.special import gamma as G, gammaln, beta as Be
from scipy import integrate
from mpmath import hyp3f2, mp
HERE = os.path.dirname(os.path.abspath(__file__)); LOG = os.path.join(HERE, 'logs'); sys.path.insert(0, LOG)
R = {}
def ok(name, cond, info=''):
    R[name] = dict(ok=bool(cond), info=str(info)); print(('PASS ' if cond else 'FAIL ') + name + ('  ' + str(info) if info else ''), flush=True)

# ---- V1 faces of the fibre polytope P and of the slab polytopes K (exact)
import collections, faces_exact as fe, slab_faces
rng = random.Random(1); vals = collections.Counter(); mism = 0; lbm = 0
P = frozenset(range(12))
for E, vs in fe.faces.items():
    if E == P: continue
    dim = fe.rank([[a - b for a, b in zip(fe.V[i], fe.V[vs[0]])] for i in vs]) if len(vs) > 1 else 0
    v, c = fe.cycle_data(E); m = fe.order(vs, rng); N = 12 - len(E)
    val = (6 - dim) + m - N
    mism += val != v + m - 2 - c
    W = [rng.randint(1, 10**6) for _ in vs]
    x0 = [sum(F(wi * fe.V[i][k]) for wi, i in zip(W, vs)) / sum(W) for k in range(12)]   # random, not the centroid
    rk = fe.rank([x0[0:3], x0[3:6], x0[6:9]]); lbm += m < 3 - rk
    vals[val] += 1
ok('V1a 15 vertices, 438 proper faces; c+m-|N| = v+m-2-comps on every face; m >= 3-rank',
   len(fe.V) == 15 and sum(vals.values()) == 438 and mism == 0 and lbm == 0, dict(vals))
ok('V1b counts: 402 faces at 0, 24 at +1 (threshold -1/4), 12 at -1 (threshold 1/8)', dict(vals) == {0: 402, 1: 24, -1: 12})
for s1, s2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
    r = slab_faces.check(s1, s2)
    ok('V1c exponents on all faces of K(%d,%d)' % (s1, s2), r['violations'] == 0, r)

# ---- V2 the affine rescaling and the side-frame identity (exact rationals)
def det2(u, v): return u[0] * v[1] - u[1] * v[0]
def det3(a, b, c): return fe.det3(a + b + c)
bad = 0
for _ in range(500):
    def pt():
        w = [F(rng.randint(1, 50)) for _ in range(3)]; return [x / sum(w) for x in w]
    A, B, C = pt(), pt(), pt(); s = F(rng.randint(-20, 20), 100); t = F(rng.randint(-20, 20), 100)
    lam = (1 + s + t, 1 + s, 1 + t, F(1))
    D = [-lam[0] * a + lam[1] * b + lam[2] * c for a, b, c in zip(A, B, C)]
    Y = [[l * x for x in X] for l, X in zip(lam, (A, B, C, D))]
    bad += any(Y[0][k] + Y[3][k] != Y[1][k] + Y[2][k] for k in range(3)) or sum(Y[3]) != 1 or sum(Y[1]) - 1 != s or sum(Y[2]) - 1 != t
    u = (B[0] - A[0], B[2] - A[2]); v = (C[0] - A[0], C[2] - A[2])
    bad += abs(det3(*Y[:3])) != abs(det2(u, v)) * lam[0] * lam[1] * lam[2]
    z = [F(rng.randint(1, 99), 100) for _ in range(3)]; p = [F(rng.randint(1, 60), 100) for _ in range(3)]
    X = [[(1 - q) * zz, (1 - q) * (1 - zz), q] for zz, q in zip(z, p)]; w = [q / (1 - q) for q in p]
    rhs = math.prod(1 - q for q in p) * det3(*[[zz, 1 - zz, ww] for zz, ww in zip(z, w)])
    z1, z2, z3 = z
    if z3 != z1:
        tt = (z2 - z1) / (z3 - z1); Dw = w[1] - (1 - tt) * w[0] - tt * w[2]
        bad += abs(det3(*X)) != abs(math.prod(1 - q for q in p) * (z3 - z1) * Dw)
    bad += det3(*X) != rhs
ok('V2 Y-rescaling relations, det(Y_A,Y_B,Y_C), side-frame identity (500 random rational cases)', bad == 0)

# ---- V3 amplitudes of T88
import amp
a, al = 0.2, 0.07
def q(f, lo, hi): return integrate.quad(f, lo, hi, limit=400)[0]
lhs = q(lambda c: c**(a - 1) * (c + 0.7)**(a - 1), 0, 1) + q(lambda c: c**(a - 1) * (c + 0.7)**(a - 1), 1, np.inf)
ok('V3a int c^{a-1}(c+x)^{a-1} = B(a,1-2a) x^{2a-1}', abs(lhs - Be(a, 1 - 2 * a) * 0.7**(2 * a - 1)) < 1e-7)
f = lambda u: u**(6 * al - 1) * abs(u - 1)**(2 * al - 1)
lhs = q(f, 0, .5) + q(f, .5, 1) + q(f, 1, 2) + q(f, 2, np.inf)
ok('V3b int u^{6a-1}|u-1|^{2a-1} = B(6a,2a)+B(1-8a,2a)', abs(lhs - Be(6 * al, 2 * al) - Be(1 - 8 * al, 2 * al)) < 1e-4, (lhs, Be(6 * al, 2 * al) + Be(1 - 8 * al, 2 * al)))
fits = json.load(open(os.path.join(LOG, 'v014_1_qscan_fits.json')))
tab = {}
for al in (0.03, 0.05, 0.08):
    th = amp.coef(al, n=80); c1 = fits[str(al)]['fixed']['c1']; tab[al] = (th, c1)
    ok('V3c 36 k^4 L(%g) vs v014.1 two-term fit (within 12%%)' % al, abs(c1 / th - 1) < 0.12, '%.5f vs %.5f' % (th, c1))
lim = amp.coef(0.1249, n=80) * (1 - 8 * 0.1249)
ok('V3d (1-8a) 36k^4 L(a) -> 36k^4 Omega ~ 0.0063', abs(lim - 0.00627) < 0.00008, '%.6f' % lim)

# ---- V4 strong singularities
import cstrong, kappa_ts
scan = json.load(open(os.path.join(LOG, 'cfit.json')))
for al, ref in ((0.1, 4.75289), (0.2, 8.89917), (0.25, 15.25374)):
    c, e = cstrong.c_of(al, n=10**6, reps=10, seed=7)
    ok('V4a c(%g) recomputed' % al, abs(c - ref) < 0.004 * ref, '%.4f (paper %.4f)' % (c, ref))
    fit = list(scan[str(al)]['fits'].values())
    ok('V4b c(%g) vs extrapolated v014 scan (within 2.5%%)' % al, all(abs(x / ref - 1) < 0.025 for x in fit), fit)
k1, k2 = kappa_ts.run(121), kappa_ts.run(181)
ok('V4c kappa(1/3) by tanh-sinh', abs(k2 - 4.5495) < 3e-4 and abs(k1 - k2) < 6e-4, (round(k1, 5), round(k2, 5)))
t, al = 0.3, 0.2
def Jside(sign):   # int_0^1 dD int u^{a-1}w^{a-1}(u+w+sign D)^{a-1}, reduced to one dimension in r=u+w
    mp.dps = 30
    import mpmath as m
    inner = lambda D: m.quad(lambda r: r**(2 * al - 1) * (r + sign * D)**(al - 1), [0 if sign > 0 else D, 2 * D, m.inf])
    return float(m.quad(inner, [0, 1]))
Mp = Be(2 * al, 1 - 3 * al) / (3 * al); Mm = Be(al, 1 - 3 * al) / (3 * al)
ok('V4d scaling integrals M+ and M-', abs(Jside(1) / Mp - 1) < 1e-2 and abs(Jside(-1) / Mm - 1) < 1e-2, (Jside(1) / Mp, Jside(-1) / Mm))

# ---- V5 Dixon
mp.dps = 30
import mpmath as m
err = max(abs(hyp3f2(a, a, a, 1, 1, 1) - m.gamma(1 + a / 2) * m.gamma(1 - 3 * a / 2) / (m.gamma(1 + a) * m.gamma(1 - a / 2)**2 * m.gamma(1 - a))) for a in map(m.mpf, ('0.1', '0.25', '0.4', '0.5')))
ok('V5 Dixon identity', err < 1e-10, float(err))

# ---- V6 lattice sums (C logs)
def read(name):
    out = []
    for l in open(os.path.join(LOG, name)):
        mm = re.search(r'B=(\d+) .*rows\*B\^\{3a\}=([\d.]+) P3\*B\^\{3a\}=([\d.]+)', l)
        if mm: out.append((int(mm.group(1)), float(mm.group(2)), float(mm.group(3))))
    return out
def lb(b, n): return gammaln(n + b) - gammaln(b) - gammaln(n + 1)
def rows(a, B):
    j = np.arange(B + 1); lp = lb(a, j) + lb(2 * a, B - j) - lb(3 * a, B); w = 0.0
    la = lb(a, j); l3 = lb(3 * a, B)
    for i in range(B + 1): w += np.sum(np.exp(3 * (la[i] + la[:B + 1 - i] + la[:B + 1 - i][::-1] - l3)))
    return (3 * np.sum(np.exp(3 * lp)) - 2 * w) * B**(3 * a)
def coinc(a, B):
    n = np.arange(B + 1); la = lb(a, n); l3 = lb(3 * a, B); marg = np.exp(lb(a, n) + lb(2 * a, B - n) - l3); s = 0.0
    for i in range(B + 1):
        k = B - i - n[:B + 1 - i]; w = np.exp(la[i] + la[:B + 1 - i] + la[k] - l3)
        s += np.sum(w * w * (1 - marg[i] - marg[:B + 1 - i] - marg[k] + 2 * w))
    return 3 * s * B**(3 * a)
for al in (0.1, 0.25, 0.5):
    d = read('collin_rows_%g.txt' % al); B, rw, p3 = d[-1]
    crow = 3 * (G(3 * al) / G(2 * al))**3 * float(hyp3f2(al, al, al, 1, 1, 1))
    ok('V6a rows: exact formula = lattice sum, approaching c_row (a=%g)' % al, abs(rows(al, B) - rw) < 2e-4 and abs(rw / crow - 1) < 0.05, (B, rw, round(rows(al, B), 5), round(crow, 5)))
    if al < 0.5:
        T = [p - r - coinc(al, b) for b, r, p in d]
        ok('V6b P3 - rows - coincidences positive and decreasing (a=%g)' % al, all(x > 0 for x in T) and all(x > y for x, y in zip(T, T[1:])), [round(x, 6) for x in T])
def sw2(a, B):
    n = np.arange(B + 1); la = lb(a, n); l3 = lb(3 * a, B)
    return sum(np.sum(np.exp(2 * (la[i] + la[:B + 1 - i] + la[:B + 1 - i][::-1] - l3))) for i in range(B + 1)) * B**(4 * a)
for al in (0.1, 0.25):
    lim = 3 * (G(3 * al) / G(al))**2 * (G(1 - 2 * al) / G(1 - al)**2)**2
    ok('V6c sum w^2 B^{4a} -> corner constant (a=%g)' % al, abs(sw2(al, 4000) / lim - 1) < 1e-3, (sw2(al, 4000), lim))
d = read('collin_rows_u_0.5_1_1.5.txt') or []
cu = (G(3.0) / G(2.5))**3 * float(hyp3f2(.5, .5, .5, 1, 1, 1))
ok('V6d unequal (.5,1,1.5): rows approach the constant', len(d) == 4 and d[-1][1] < cu and cu - d[-1][1] < cu - d[0][1], (d[-1] if d else None, round(cu, 4)))

# ---- V7 the v014 value 4.44
txt = open(os.path.join(LOG, 'kappa_v014_diag.txt')).read()
v = [float(x) for x in re.findall(r':\s+(\d\.\d{4})', txt)]
ok('V7 v014 quadrature: 4.436 as printed, 4.548 after repairing the failed node and endpoint', len(v) == 3 and abs(v[0] - 4.4361) < 1e-3 and abs(v[2] - 4.548) < 2e-3, v)

json.dump(R, open(os.path.join(HERE, 'asci_i_v014_2_verify.json'), 'w'), indent=1)
print('%d checks, %d failed' % (len(R), sum(not r['ok'] for r in R.values())))
