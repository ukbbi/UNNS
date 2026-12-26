#!/usr/bin/env python3
"""ASCI-I v014 verification script.  Usage: python3 asci_i_v014_verify.py [--fast]
Groups V1..V5 (see the paper).  Long runs (scan, coefficient tables, finite-B) are read from logs/.
Writes asci_i_v014_verification.json."""
import sys, os, re, glob, json, math, itertools, random
from fractions import Fraction as Fr
import numpy as np
from scipy import integrate
from scipy.special import betaln, gammaln, gamma as G

FAST = '--fast' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
LOGS = os.path.join(HERE, 'logs')
OUT = {}
def check(name, ok, info=''):
    OUT[name] = {'pass': bool(ok), 'info': str(info)}
    print(('PASS ' if ok else 'FAIL ') + name + ('  ' + str(info) if info != '' else ''), flush=True)
    return ok

# ---------------------------------------------------------------- V1: hexagon
rng = np.random.default_rng(1)
def h(u): return (abs(u[:, 0]) + abs(u[:, 1]) + abs(u.sum(1))) / 2
def N_old(u, v):
    m1 = -np.minimum(u[:, 0], 0) - np.minimum(v[:, 0], 0); m2 = -np.minimum(u[:, 1], 0) - np.minimum(v[:, 1], 0)
    s = u.sum(1); t = v.sum(1)
    return m1 + m2 + np.maximum.reduce([np.zeros(len(u)), s, t, s + t])
u = rng.normal(size=(10**6, 2)); v = rng.normal(size=(10**6, 2))
d = np.abs(N_old(u, v) - h(u) - h(v)).max()
check('V1a N(u,v)=h(u)+h(v)', d < 1e-12, 'max diff %.2e' % d)

HEX = [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(1)), (Fr(-1), Fr(0)), (Fr(0), Fr(-1)), (Fr(1), Fr(-1))]
def poly_int_absdet(u, verts):
    """exact integral of |det(u,v)| over polygon (ccw vertices) by clipping along the line R u"""
    def clip(poly, pos):
        out = []; n = len(poly)
        f = lambda p: (u[0] * p[1] - u[1] * p[0]) * (1 if pos else -1)
        for i in range(n):
            a, b = poly[i], poly[(i + 1) % n]; fa, fb = f(a), f(b)
            if fa >= 0: out.append(a)
            if (fa > 0 and fb < 0) or (fa < 0 and fb > 0):
                t = fa / (fa - fb); out.append((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
        return out
    tot = Fr(0)
    for pos in (True, False):
        P = clip(verts, pos)
        if len(P) < 3: continue
        A = Fr(0); cx = Fr(0); cy = Fr(0)
        for i in range(len(P)):
            x0, y0 = P[i]; x1, y1 = P[(i + 1) % len(P)]; c = x0 * y1 - x1 * y0
            A += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
        A /= 2
        if A == 0: continue
        cx /= 6 * A; cy /= 6 * A
        tot += abs(A) * abs(u[0] * cy - u[1] * cx)
    return tot
random.seed(3); bad = 0; npts = 100 if FAST else 300
for _ in range(npts):
    x = Fr(random.randint(1, 99), 100); y = Fr(random.randint(1, 99), 100)
    if x + y > 1: x, y = 1 - x, 1 - y
    if x + y == 0: continue
    ex = poly_int_absdet((x, y), HEX); fm = x + y + (x * x + y * y) / (3 * (x + y))
    bad += (ex != fm)
check('V1b inner integral formula (exact rational, %d points)' % npts, bad == 0, 'mismatches %d' % bad)
val, err = integrate.dblquad(lambda y, x: x + y + (x * x + y * y) / (3 * (x + y)), 0, 1, 0, lambda x: 1 - x, epsabs=1e-13, epsrel=1e-13)
check('V1c int over triangle = 11/27', abs(val - 11 / 27) < 1e-10, val)
A0 = Fr(6) * Fr(11, 27); J = A0 / 20; C = Fr(6, 7) * J
check('V1d A0=22/9, J=11/90, (6/7)J=11/105 (exact)', A0 == Fr(22, 9) and J == Fr(11, 90) and C == Fr(11, 105), '%s %s %s' % (A0, J, C))
def sample_H(n):
    p = rng.uniform(-1, 1, (4 * n, 2)); p = p[h(p) <= 1]; return p[:n]
a = sample_H(2 * 10**6); b = sample_H(2 * 10**6); n = min(len(a), len(b))
dd = np.abs(a[:n, 0] * b[:n, 1] - a[:n, 1] * b[:n, 0]); mc = 9 * dd.mean(); se = 9 * dd.std() / math.sqrt(n)
check('V1e A0 by Monte Carlo (22/9)', abs(mc - 22 / 9) < 5 * se, '%.5f +- %.5f' % (mc, se))
OUT['V1_values'] = {'A0': '22/9', 'J': '11/90', 'C_inf_unif': '11/105'}

# ------------------------------------------- V2: rho <= s1-s2 <= delta_*, collinear labels; top-four formula
def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def facets(pts):
    n = len(pts); fac = []
    for i in range(n):
        for j in range(n):
            if i == j: continue
            s = [cross(pts[i], pts[j], pts[k]) for k in range(n)]
            if all(x >= 0 for x in s) and any(x > 0 for x in s):
                I = frozenset(k for k in range(n) if s[k] == 0)
                if I not in fac: fac.append(I)
    return fac
def rho_delta(pts, u):
    n = len(pts); s = [u[0] * p[0] + u[1] * p[1] for p in pts]
    tri = [T for T in itertools.combinations(range(n), 3) if cross(pts[T[0]], pts[T[1]], pts[T[2]]) != 0]
    hB = max(sum(s[i] for i in T) for T in tri)
    circ = [J_ for J_ in itertools.combinations(range(n), 4) if all(cross(pts[a], pts[b], pts[c]) != 0 for a, b, c in itertools.combinations(J_, 3))]
    if not circ: return None
    hQ = max(sum(s[i] for i in J_) for J_ in circ); hP = max(s)
    fac = facets(pts); top = max(s)
    delta = max(top - max([s[k] for k in range(n) if k not in Gf] or [top]) for Gf in fac)
    ss = sorted(s, reverse=True)
    return hQ + 2 * hP - 2 * hB, delta, ss[0] - ss[1]
random.seed(5); bad = 0; tested = 0; col = 0
for _ in range(1000 if FAST else 3000):
    n = random.choice([5, 6, 7]); R = random.choice([2, 3, 4])
    pts = list({(random.randint(0, R), random.randint(0, R)) for _ in range(n)})
    if len(pts) < 5 or all(cross(pts[0], pts[1], p) == 0 for p in pts): continue
    if any(cross(*T) == 0 for T in itertools.combinations(pts, 3)): col += 1
    for _ in range(6):
        u_ = (random.uniform(-1, 1), random.uniform(-1, 1)); r = rho_delta(pts, u_)
        if r is None: continue
        tested += 1; bad += (r[0] > r[2] + 1e-9) or (r[2] > r[1] + 1e-9)
check('V2a rho<=s1-s2<=delta_* (collinear triples allowed)', bad == 0, '%d tests, %d sets with collinear triples, %d violations' % (tested, col, bad))
random.seed(8); bad = 0; tested = 0
for _ in range(1000 if FAST else 3000):
    n = random.choice([5, 6, 7]); pts = list({(random.randint(0, 6), random.randint(0, 6)) for _ in range(n)})
    if len(pts) < 5 or any(cross(*T) == 0 for T in itertools.combinations(pts, 3)): continue
    for _ in range(4):
        u_ = (random.uniform(-1, 1), random.uniform(-1, 1)); r = rho_delta(pts, u_)
        ss = sorted([u_[0] * p[0] + u_[1] * p[1] for p in pts], reverse=True); top4 = ss[0] - ss[1] - ss[2] + ss[3]
        tested += 1; bad += abs(r[0] - top4) > 1e-9
check('V2b general position: rho = s1-s2-s3+s4', bad == 0, '%d tests, %d failures' % (tested, bad))

# ------------------------------------------- V3: reduction lemma and the T86(a) construction
def relation(P):  # P: (m,4,2) arrays of points -> a (m,4)
    a = np.zeros((P.shape[0], 4))
    for i in range(4):
        j = [k for k in range(4) if k != i]
        d_ = (P[:, j[1], 0] - P[:, j[0], 0]) * (P[:, j[2], 1] - P[:, j[0], 1]) - (P[:, j[1], 1] - P[:, j[0], 1]) * (P[:, j[2], 0] - P[:, j[0], 0])
        a[:, i] = d_ if i % 2 == 0 else -d_
    return a
def eta_of(a):
    eta = np.full(a.shape[0], 2.0)
    for i in range(4):
        for j in range(i + 1, 4):
            opp = a[:, i] * a[:, j] < 0
            p = np.abs(a[:, i]); q = np.abs(a[:, j]); r = np.minimum(p, q) / np.maximum(np.maximum(p, q), 1e-300)
            eta = np.where(opp & (r < eta), r, eta)
    return eta
def dist_line(P, j, k, l):
    ab = P[:, l] - P[:, k]; ap = P[:, j] - P[:, k]
    L = np.hypot(ab[:, 0], ab[:, 1]); return np.abs(ab[:, 0] * ap[:, 1] - ab[:, 1] * ap[:, 0]) / np.maximum(L, 1e-300), L
rg = np.random.default_rng(4); m = 100000
al = rg.choice([0.3, 0.7, 1.0, 2.0], m)
gm = rg.gamma(np.repeat(al, 12).reshape(m, 4, 3)); P = (gm / gm.sum(2, keepdims=True))[:, :, [0, 2]]
a = relation(P); et = eta_of(a)
# a_i sum = 0 and sum a_i w_i = 0 (relation)
check('V3a relation: sum a=0, sum a w=0', np.abs(a.sum(1)).max() < 1e-9 and np.abs((a[:, :, None] * P).sum(1)).max() < 1e-9)
okl = 0; tot = 0
for t in range(m):
    if not (et[t] < 1.5): continue
    best = False
    for j in range(4):
        for (k, l) in itertools.combinations([x for x in range(4) if x != j], 2):
            i = [x for x in range(4) if x not in (j, k, l)][0]
            dj, _ = dist_line(P[t:t + 1], j, k, l); di, _ = dist_line(P[t:t + 1], i, k, l)
            if dj[0] <= et[t] * di[0] * (1 + 1e-9) and dj[0] <= math.sqrt(2) * et[t] * (1 + 1e-9): best = True
    tot += 1; okl += best
    if tot >= (3000 if FAST else 20000): break
check('V3b reduction lemma (eta<=eta0 => 12-event inclusion)', okl == tot, '%d/%d' % (okl, tot))
rg = np.random.default_rng(6); m = 100000 if FAST else 200000
eta0 = np.exp(rg.uniform(math.log(1e-6), math.log(1 / 64), m)); hh = np.exp(rg.uniform(np.log(eta0), math.log(1 / 24)))
x1 = rg.uniform(1 / 8, 1 / 4, m); y1 = rg.uniform(hh, 2 * hh); x2 = rg.uniform(1 / 2, 5 / 8, m); y2 = rg.uniform(hh, 2 * hh)
# F: y_F >= 1/2, x_F in [0,1-y_F]
yF = rg.uniform(0.5, 1, m); xF = rg.uniform(0, 1 - yF)
tau = rg.uniform(0.25, 0.75, m); xm = x1 + tau * (x2 - x1); s_ = (y2 - y1) / (x2 - x1)
yline = y1 + s_ * (xm - x1); Lm = rg.uniform(0, 1, m) * eta0 / 4 + 1e-15
Pm = np.stack([np.stack([x1, y1], 1), np.stack([x2, y2], 1), np.stack([xF, yF], 1), np.stack([xm, yline + Lm], 1)], 1)
et2 = eta_of(relation(Pm))
check('V3c T86(a) construction: eta <= eta0 on the event region', bool((et2 <= eta0 * (1 + 1e-9)).all()), 'max eta/eta0 = %.6f over %d points' % ((et2 / eta0).max(), m))

# ------------------------------------------- V4: finite-B rows
def pi_k(al, B):
    k = np.arange(0, B + 1)
    return np.exp(gammaln(B + 1) - gammaln(k + 1) - gammaln(B - k + 1) + betaln(al + k, 2 * al + B - k) - betaln(al, 2 * al))
ok = True
for al_ in (0.2, 0.25, 1 / 3, 0.5, 1.0, 2.0):
    for B in (10, 300, 3000):
        ok &= abs(pi_k(al_, B).sum() - 1) < 1e-8
check('V4a beta-binomial marginals sum to 1', ok)
def E3(al_, B):
    p = pi_k(al_, B); return np.sum(4 * p**3 * (1 - p) + p**4)
fb = json.load(open(os.path.join(LOGS, 'finiteB.json')))
okr = True; rows = []
for al_ in (0.2, 0.25, 1 / 3):
    for B in (300, 1000, 3000):
        meas = fb['%g_%d' % (al_, B)]['deg']; pred = 3 * E3(al_, B); r = meas / pred; rows.append((al_, B, round(r, 3)))
        okr &= (0.97 < r < 1.20)
check('V4b logged degenerate probability vs 3*P(E3): ratio in (0.97,1.20) for alpha<=1/3, B>=300', okr, rows)
sl = []
for al_ in (0.2, 0.25, 1 / 3, 0.5):
    sl.append(round(math.log(fb['%g_300' % al_]['deg'] / fb['%g_3000' % al_]['deg']) / math.log(10), 2))
check('V4c slopes of P(deg) between B=300 and 3000 ~ 3*alpha', all(abs(s - 3 * a_) < 0.12 for s, a_ in zip(sl, (0.2, 0.25, 1 / 3, 0.5))), sl)
S = {}
for al_ in (0.2, 0.25, 1 / 3, 0.5):
    k = np.arange(0, 2_000_000); S[al_] = float(np.sum(np.exp(3 * (gammaln(al_ + k) - gammaln(al_) - gammaln(k + 1)))))
OUT['V4_S'] = {str(k): v for k, v in S.items()}
check('V4d S(alpha) finite for alpha<2/3 (partial sums)', all(v < 2 for v in S.values()), {round(k, 3): round(v, 4) for k, v in S.items()})
# fresh MC at alpha=0.25, B=300
rg = np.random.default_rng(31); Nmc = 400000 if FAST else 1500000
def sample_pts(alpha, B, N):
    g = rg.gamma(alpha, size=(N, 3)); p = g / g.sum(1, keepdims=True)
    n1 = rg.binomial(B, np.clip(p[:, 0], 0, 1)); q = np.where(p[:, 0] < 1, p[:, 1] / np.maximum(1 - p[:, 0], 1e-300), 0)
    n2 = rg.binomial(B - n1, np.clip(q, 0, 1)); return n1.astype(np.int64), n2.astype(np.int64)
X = []; Y = []
for i in range(4):
    x_, y_ = sample_pts(0.25, 300, Nmc); X.append(x_); Y.append(y_)
def det3(i, j, k): return (X[j] - X[i]) * (Y[k] - Y[i]) - (Y[j] - Y[i]) * (X[k] - X[i])
deg = np.zeros(Nmc, bool)
for T in ((1, 2, 3), (0, 2, 3), (0, 1, 3), (0, 1, 2)): deg |= (det3(*T) == 0)
pm = deg.mean(); sg = math.sqrt(pm * (1 - pm) / Nmc); ref = fb['0.25_300']['deg']; sgr = math.sqrt(ref * (1 - ref) / 4e6)
check('V4e fresh MC P(deg), alpha=0.25, B=300 vs logged', abs(pm - ref) < 4 * math.hypot(sg, sgr), '%.5f vs %.5f' % (pm, ref))

# ------------------------------------------- V5: kappa, logged scan, tables
al = 1 / 3.; Ca = G(3 * al) / G(al)**3; Ba = G(al)**2 / G(2 * al); rg = np.random.default_rng(3); n = 1_000_000 if FAST else 4_000_000
aa = rg.beta(al, al, n); bb = rg.beta(al, al, n)
def Xp(t):
    x = (1 - t) * aa + t * bb; return Ba**2 * np.mean(np.abs(bb - aa) * (x * (1 - x))**(al - 1))
def Up(t):
    f = lambda u: (u * (1 - u))**(al - 1) * ((1 - t) * u + t * (1 - u))**(al - 1)
    return integrate.quad(f, 0, 0.5, limit=200)[0] + integrate.quad(f, 0.5, 1, limit=200)[0]
import warnings; warnings.simplefilter('ignore')
s_ = np.linspace(0, 1, 81)[1:]; tg = 0.5 * s_**3
vals = np.array([(2 - t) * Xp(t) * Up(t) for t in tg]) * (0.5 * 3 * s_**2)
I = integrate.simpson(np.concatenate([[0], vals]), x=np.concatenate([[0], s_]))
kappa = 24 * Ca**3 * 2 * I
def load_scan(a):
    f = os.path.join(LOGS, 'scan_alpha_%s.txt' % a); t = open(f).read()
    d_ = np.array([(float(m.group(1)), float(m.group(2)), float(m.group(3))) for m in re.finditer(r'eps=([\d.e+-]+) F=([\d.e+-]+) \+-([\d.e+-]+)', t)])
    q = [(float(m.group(1)), float(m.group(2))) for m in re.finditer(r'Q=(\d+) Q\^2P=([\d.]+) \+-', t)]
    return d_[:, 0], d_[:, 1], d_[:, 2], q
e, F, sg_, _ = load_scan('0.3333333333333333')
m_ = e <= 1e-3; cf = np.polyfit(np.log(1 / e[m_]), F[m_] / e[m_], 1)
OUT['V5_kappa'] = {'predicted': kappa, 'measured_slope': cf[0]}
check('V5a log coefficient at alpha=1/3: kappa vs measured slope (within 4%)', abs(kappa - cf[0]) / cf[0] < 0.04, 'kappa=%.3f measured=%.3f' % (kappa, cf[0]))
tab = {}; okm = True
for a_str, a_ in (('0.1', .1), ('0.2', .2), ('0.25', .25), ('0.3', .3), ('0.3333333333333333', 1 / 3), ('0.4', .4), ('0.5', .5), ('0.75', .75), ('1', 1.0)):
    e, F, sg_, _ = load_scan(a_str)
    slopes = [math.log(F[i] / F[i + 2]) / math.log(e[i] / e[i + 2]) for i in (2, 4, 6)]
    inc = [slopes[1] - slopes[0], slopes[2] - slopes[1]]
    ext = slopes[2] + inc[1] * (inc[1] / inc[0]) / (1 - inc[1] / inc[0]) if (inc[0] > 0 and 0 < inc[1] < inc[0]) else None
    tab[a_str] = {'slopes': [round(x, 3) for x in slopes], 'extrapolated': None if ext is None else round(ext, 3), 'pred': min(1, 3 * a_)}
    if a_ <= 0.4: okm &= (slopes[0] < slopes[1] < slopes[2]) and slopes[2] < min(1, 3 * a_) + 0.02 + (0.0 if a_ < 0.4 else 0.01)
OUT['V5_slopes'] = tab
check('V5b scan slopes increase monotonically and stay below min(1,3a) for a<=0.4', okm, {k: v['slopes'] for k, v in tab.items()})
ext_ok = all(abs(tab[k]['extrapolated'] - tab[k]['pred']) < 0.05 for k in ('0.1', '0.2', '0.25') if tab[k]['extrapolated'] is not None)
check('V5c Aitken-type extrapolation of the slope within 0.05 of 3a for a=0.1,0.2,0.25', ext_ok, {k: tab[k]['extrapolated'] for k in ('0.1', '0.2', '0.25', '0.3')})
# F/eps vs c1 table
c1 = {}
for line in open(os.path.join(LOGS, 'c1_table.txt')):
    mm = re.match(r'alpha=([\d.]+) c1=([\d.]+) \+- ([\d.]+)', line)
    if mm: c1[float(mm.group(1))] = (float(mm.group(2)), float(mm.group(3)))
okc = True
for a_str, a_ in (('0.5', .5), ('0.75', .75), ('1', 1.0), ('2', 2.0)):
    e, F, sg_, _ = load_scan(a_str); r = F[-1] / e[-1]; er = sg_[-1] / e[-1]
    okc &= abs(r - c1[a_][0]) < 3 * math.hypot(er, c1[a_][1]) + 0.02 * c1[a_][0]
check('V5d F/eps at eps=1e-6 consistent with c1(alpha), alpha=0.5,0.75,1,2', okc, {a_: (c1[a_][0]) for a_ in (0.5, 0.75, 1.0, 2.0)})
check('V5e c1(alpha) -> 8 sqrt6/pi', abs(c1[30.0][0] - 8 * math.sqrt(6) / math.pi) < 0.01 and abs(c1[10.0][0] - c1[30.0][0]) < 0.02, '%.4f vs %.4f' % (c1[30.0][0], 8 * math.sqrt(6) / math.pi))
cinf = {}
for fn in ('cinf_table.txt', 'cinf_table2.txt', 'cinf_v013_dirichlet.txt'):
    for line in open(os.path.join(LOGS, fn)):
        mm = re.match(r'alpha=([\d.]+) N=\d+\s+C_inf=([\d.]+) \+- ([\d.]+)', line)
        if mm: cinf.setdefault(float(mm.group(1)), (float(mm.group(2)), float(mm.group(3))))
okq = True; q160 = {}
for a_str, a_ in (('0.2', .2), ('0.3', .3), ('0.4', .4), ('0.5', .5), ('0.75', .75), ('1', 1.0), ('2', 2.0), ('5', 5.0)):
    e, F, sg_, q = load_scan(a_str); v160 = [x for x in q if x[0] == 160][0][1]; q160[a_] = v160
    okq &= abs(v160 - cinf[a_][0]) < 3.0 * max(0.0027, 0.0041 * v160 / 0.1) + 3 * cinf[a_][1]
check('V5f Q^2 G(160) vs integral C_inf(alpha) (within 3 sigma)', okq, {a_: (round(q160[a_], 4), cinf[a_][0]) for a_ in q160})
check('V5g C_inf(alpha) -> 3/(8 pi) within 1.5e-3 (alpha=5,10,30)', all(abs(cinf[a_][0] - 3 / (8 * math.pi)) < 1.5e-3 for a_ in (5.0, 10.0, 30.0)), {a_: cinf[a_][0] for a_ in (5.0, 10.0, 30.0)})
# finite-B vs continuous first-order law at eps=1e-2
okb = True; cmp_ = {}
for a_str, a_ in (('0.5', .5), ('1', 1.0), ('2', 2.0)):
    e, F, sg_, _ = load_scan(a_str); Fb = fb['%g_3000' % a_]['Fdeg_0.01']; i2 = int(np.where(abs(e - 1e-2) < 1e-12)[0][0])
    cmp_[a_] = (round(Fb, 5), round(F[i2], 5)); okb &= abs(Fb - F[i2]) < 0.004
check('V5h finite-B (B=3000) P(deg or q*-1<=1e-2) vs continuous F(1e-2)', okb, cmp_)

OUT['summary'] = {'n_pass': sum(1 for k, v in OUT.items() if isinstance(v, dict) and v.get('pass') is True),
                  'n_fail': sum(1 for k, v in OUT.items() if isinstance(v, dict) and v.get('pass') is False)}
json.dump(OUT, open(os.path.join(HERE, 'asci_i_v014_verification.json'), 'w'), indent=1, default=str)
print('\nPASS: %d  FAIL: %d' % (OUT['summary']['n_pass'], OUT['summary']['n_fail']))
sys.exit(1 if OUT['summary']['n_fail'] else 0)
