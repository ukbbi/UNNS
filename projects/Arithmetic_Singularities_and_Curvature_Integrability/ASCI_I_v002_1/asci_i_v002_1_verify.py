#!/usr/bin/env python3
"""ASCI-I v002.1 verification: exact finite controls and numerical controls.
Needs Python 3 and numpy. Run:  python asci_i_v002_1_verify.py   (writes the .json beside it)."""
import json, math, os, itertools, random
from fractions import Fraction as F
import numpy as np

R = {}
def rec(key, ok, info):
    R[key] = {"pass": bool(ok), "info": info}
    print(key, "PASS" if ok else "FAIL", json.dumps(info)[:420], flush=True)

# ------------------------------------------------------------ exact geometry
def det(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
def gen_pos(w): return len(set(w)) == len(w) and all(det(*t) != 0 for t in itertools.combinations(w, 3))
def dot(u, p): return u[0]*p[0] + u[1]*p[1]

def two_edges(w):
    """(eta, z, l, near, far) for every line through two labels with exactly two labels on a side."""
    out = []
    for z, l in itertools.combinations(range(len(w)), 2):
        for sg in (1, -1):
            h = [(sg*det(w[z], w[l], w[t]), t) for t in range(len(w)) if t not in (z, l)]
            h = sorted(x for x in h if x[0] > 0)
            if len(h) == 2:
                out.append((F(h[0][0], h[1][0]), z, l, h[0][1], h[1][1]))
    return out

def q_of(eta): return None if eta == 1 else (2-eta)/(2*(1-eta))

def pair_normals(w):
    rays = set()
    for p, r in itertools.combinations(w, 2):
        dx, dy = r[0]-p[0], r[1]-p[1]
        g = math.gcd(dx, dy)
        rays.add((-dy//g, dx//g)); rays.add((dy//g, -dx//g))
    return sorted(rays, key=lambda u: math.atan2(u[1], u[0]))

def rho_L(w, u):
    s = sorted((dot(u, p) for p in w), reverse=True)
    return s[0]-s[1]-s[2]+s[3], s[0]-s[3]

def fan_exact(w):
    """(max of rho/L, True if a whole arc attains it), by exact evaluation on the ordering fan."""
    rays = pair_normals(w)
    val = [F(*rho_L(w, u)) for u in rays]
    best = max(val); arc = False
    for i, u in enumerate(rays):
        j = (i+1) % len(rays); v = rays[j]
        if val[i] == best == val[j]:
            mid = (u[0]+v[0], u[1]+v[1])
            if F(*rho_L(w, mid)) == best: arc = True
    return best, arc

def log_pair(w, te, eta):
    """Two minimal 2-edges cd, bd with outer points {a,b}, {a,c}, a the farther one."""
    crit = [e for e in te if e[0] == eta]
    for e1, e2 in itertools.combinations(crit, 2):
        _, z1, l1, b1, a1 = e1; _, z2, l2, b2, a2 = e2
        if a1 != a2: continue
        d = {z1, l1} & {z2, l2}
        if len(d) != 1: continue
        d = d.pop(); c1 = ({z1, l1}-{d}).pop(); c2 = ({z2, l2}-{d}).pop()
        if b1 == c2 and b2 == c1: return True
    return False

# ------------------------------------------------------------ exact controls
def run_general(name, cfgs):
    n = {"sectors": 0, "bounded": 0, "log_type": 0}; bad = 0
    for w in cfgs:
        if not gen_pos(w): continue
        n["sectors"] += 1
        te = two_edges(w); eta = min(e[0] for e in te)
        best, arc = fan_exact(w)
        if best != 1-eta: bad += 1
        if eta == 1:
            n["bounded"] += 1; continue
        lg = log_pair(w, te, eta)
        n["log_type"] += lg
        if arc != lg: bad += 1
    rec(name, bad == 0, {**n, "discrepancies": bad})

rng = random.Random(20261224)
def rand_cfg(n, m):
    while True:
        w = [(rng.randint(-m, m), rng.randint(-m, m)) for _ in range(n)]
        if gen_pos(w): return w

grid5 = [(x, y) for x in range(5) for y in range(5)]
grid4 = [(x, y) for x in range(4) for y in range(4)]
run_general("B1_exponent_and_log_5_labels_exhaustive_5x5", itertools.combinations(grid5, 5))
run_general("B2_exponent_and_log_6_labels_exhaustive_5x5", itertools.combinations(grid5, 6))
run_general("B3_exponent_and_log_random_5_to_10_labels", [rand_cfg(5+i % 6, 40) for i in range(3000)])
run_general("B4_exponent_and_log_small_coordinates", [rand_cfg(5+i % 3, 3) for i in range(6000)])

# five labels: no bounded lattice sector in general position
grid6 = [(x, y) for x in range(6) for y in range(6)]
cnt = bnd = 0
for w in itertools.combinations(grid6, 5):
    if gen_pos(w):
        cnt += 1
        if all(e[0] == 1 for e in two_edges(w)): bnd += 1
rec("C1_no_bounded_five_label_sector_6x6", bnd == 0, {"sectors": cnt, "bounded": bnd})

lattice_bounded = {
    "parallelogram_4": [(0,0),(1,0),(0,1),(1,1)],
    "hexagon_6": [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)],
    "heptagon_7": [(0,21),(3,30),(18,35),(24,29),(24,9),(18,0),(8,5)],
    "octagon_8": [(1,0),(2,0),(3,1),(3,2),(2,3),(1,3),(0,2),(0,1)],
}
info = {}; ok = True
for k, w in lattice_bounded.items():
    good = gen_pos(w) and all(e[0] == 1 for e in two_edges(w)) and fan_exact(w)[0] == 0
    info[k] = good; ok &= good
rec("C2_bounded_lattice_examples", ok, info)

def regular_rho(n, m=20000):
    a = 2*math.pi*np.arange(n)/n; W = np.c_[np.cos(a), np.sin(a)]
    t = 2*math.pi*(np.arange(m)+0.318)/m
    s = np.sort(np.c_[np.cos(t), np.sin(t)] @ W.T, axis=1)
    return float((s[:, -1]-s[:, -2]-s[:, -3]+s[:, -4]).max())
vals = {n: regular_rho(n) for n in range(4, 14)}
rec("C3_regular_polygons_rho_nonpositive", max(vals.values()) < 1e-12, {str(k): v for k, v in vals.items()})

# screening: the sector is never more singular than its worst four-label sub-sector
bad = 0; strict = 0; N = 4000
for i in range(N):
    w = rand_cfg(5+i % 3, 12)
    eta = min(e[0] for e in two_edges(w))
    sub = min(min(e[0] for e in two_edges([w[t] for t in J])) for J in itertools.combinations(range(len(w)), 4))
    if eta < sub: bad += 1
    strict += eta > sub
rec("C4_screening_inequality", bad == 0, {"sectors": N, "strictly_screened": strict, "discrepancies": bad})

# deep labels (never among the four highest) do not change the exponent
def never_top4(w, k):
    for u in pair_normals(w):
        h = dot(u, w[k])
        if sum(dot(u, p) > h for p in w) < 4: return False
    return True
bad = found = 0
ring = [(9,0),(8,5),(4,8),(-1,9),(-6,7),(-9,2),(-8,-4),(-4,-8),(2,-9),(7,-6)]
for x in range(-3, 4):
    for y in range(-3, 4):
        w = ring + [(x, y)]
        if not gen_pos(w) or not never_top4(w, len(ring)): continue
        found += 1
        if fan_exact(w) != fan_exact(ring): bad += 1
rec("C5_deep_labels_invisible", bad == 0 and found > 0, {"ring": len(ring), "deep_points_tested": found, "discrepancies": bad})

# ------------------------------------------------------------ Newton polygons (any configuration)
def circuits(w):
    """(J, coefficient) with coefficient = product of the signed triple areas of J (nonzero only)."""
    out = []
    for J in itertools.combinations(range(len(w)), 4):
        a = [(-1)**m*det(*[w[J[t]] for t in range(4) if t != m]) for m in range(4)]
        if all(a): out.append((J, math.prod(a)))
    return out
def bases(w):
    out = []
    for T in itertools.combinations(range(len(w)), 3):
        d = det(*[w[t] for t in T])
        if d: out.append((T, d*d))
    return out
def vsum(w, J): return (sum(w[j][0] for j in J), sum(w[j][1] for j in J))

def newton(w, kappa):
    P = list(w)
    B = sorted({vsum(w, T) for T, _ in bases(w)})
    coef = {}
    for J, pr in circuits(w):
        v = vsum(w, J)
        coef[v] = coef.get(v, 0) + F(-pr, 4)*math.prod(kappa[j] for j in J)
    Q = sorted(v for v, c in coef.items() if c != 0)
    return P, B, Q

def newton_data(P, B, Q, u):
    h = lambda S: max(dot(u, p) for p in S)
    return h(Q)+2*h(P)-2*h(B), F(3*h(P)-h(B), 2)

def newton_qstar(w, kappa=None):
    kappa = kappa or [1]*len(w)
    P, B, Q = newton(w, kappa)
    if not Q: return None, False, []
    rays = sorted(set(pair_normals(P)) | set(pair_normals(B)) | (set(pair_normals(Q)) if len(Q) > 1 else set()),
                  key=lambda u: math.atan2(u[1], u[0]))
    d = [newton_data(P, B, Q, u) for u in rays]
    vals = [b/r for r, b in d if r > 0]
    if not vals: return None, False, []
    q = min(vals)
    crit = [u for u, (r, b) in zip(rays, d) if r > 0 and b/r == q]
    arcs = []
    for i, u in enumerate(rays):
        j = (i+1) % len(rays); v = rays[j]
        if u in crit and v in crit:
            r, b = newton_data(P, B, Q, (u[0]+v[0], u[1]+v[1]))
            if r > 0 and b/r == q: arcs.append((u, v))
    return q, bool(arcs), (crit, arcs)

bad = 0; N = 2000
for i in range(N):
    w = rand_cfg(4+i % 5, 8)
    eta = min(e[0] for e in two_edges(w)); best, arc = fan_exact(w)
    q, narc, _ = newton_qstar(w, [rng.randint(1, 9) for _ in w])
    if q != q_of(eta) or (q is not None and narc != arc): bad += 1
rec("D1_newton_equals_2edge_formula_general_position", bad == 0, {"sectors": N, "discrepancies": bad})

info = {}
for name, grid, n in (("5_labels_4x4", grid4, 5), ("6_labels_4x3", [(x, y) for x in range(4) for y in range(3)], 6)):
    cnt = low = unb = 0; qmin = None
    for w in itertools.combinations(grid, n):
        if all(det(w[0], w[1], p) == 0 for p in w): continue
        q = newton_qstar(list(w))[0]; cnt += 1
        if q is None: continue
        unb += 1; qmin = q if qmin is None else min(qmin, q); low += q <= 1
    info[name] = {"sectors": cnt, "unbounded": unb, "q_star_le_1": low, "min_q_star": str(qmin)}
rec("D2_all_configurations_q_star_above_1", all(v["q_star_le_1"] == 0 for v in info.values()), info)

# ------------------------------------------------------------ numerics
class Sector:
    def __init__(self, w, kappa=None):
        self.wi = list(w); self.kappa = list(kappa or [1]*len(w))
        self.w = np.array(w, float); self.lk = np.log(np.array(self.kappa, float))
        C = circuits(self.wi); Bs = bases(self.wi)
        self.J = np.array([J for J, _ in C]); self.c = np.array([-pr/4 for _, pr in C], float)
        self.T = np.array([T for T, _ in Bs]); self.d2 = np.array([d for _, d in Bs], float)

    def parts(self, x, y):
        """(K - 1/4 as sign and log-modulus, area density) at theta = (x, y)"""
        z = x[..., None]*self.w[:, 0] + y[..., None]*self.w[:, 1] + self.lk
        zm = z.max(-1); z = z - zm[..., None]
        lZ = np.log(np.exp(z).sum(-1))
        t = z[..., self.T].sum(-1) + np.log(self.d2); tm = t.max(-1)
        lD = tm + np.log(np.exp(t - tm[..., None]).sum(-1))
        s = z[..., self.J].sum(-1) + np.log(np.abs(self.c)); sm = s.max(-1)
        val = (np.sign(self.c)*np.exp(s - sm[..., None])).sum(-1)
        lk = sm + np.log(np.abs(val) + 1e-300) + 2*lZ - 2*lD
        ldA = 0.5*lD - 1.5*lZ
        return np.sign(val), lk, np.exp(ldA), ldA

    def support(self, m=4001):
        t = np.linspace(0, 2*math.pi, m)
        U = np.c_[np.cos(t), np.sin(t)]
        P, B, Q = newton(self.wi, self.kappa)
        hP = (U @ np.array(P, float).T).max(1); hB = (U @ np.array(B, float).T).max(1)
        hQ = (U @ np.array(Q, float).T).max(1) if Q else hP*0 - 1e9
        return (3*hP-hB)/2, hQ+2*hP-2*hB

    def total_curvature(self, h):
        beta, rho = self.support()
        Rm = 34/float((beta - np.maximum(rho, 0)).min())
        n = int(math.ceil(Rm/h)); g = h*np.arange(-n, n+1)
        tot = area = absK = 0.0
        for i in range(0, len(g), 200):
            X, Y = np.meshgrid(g[i:i+200], g, indexing="ij")
            sg, lk, dA, ldA = self.parts(X, Y)
            kd = 0.25*dA + sg*np.exp(lk + ldA)      # K dA, formed in logarithms
            tot += float(kd.sum()); absK += float(np.abs(kd).sum()); area += float(dA.sum())
        return tot*h*h, absK*h*h, area*h*h

    def logK(self, x, y):
        sg, lk, dA, _ = self.parts(x, y)
        big = lk > 40
        v = sg*np.exp(np.minimum(lk, 40))
        return np.where(big, lk, np.log(np.abs(0.25+v) + 1e-300)), dA

    def tail(self, T, qstar, nang=1500, nr=1600, ncoarse=6000, NS=40):
        """F(T) = area{|K|>T} by quadrature in polar coordinates."""
        gx, gw = np.polynomial.legendre.leggauss(8)
        beta, _ = self.support()
        lT = math.log(T); Rmax = (qstar*lT + 34)/float(beta.min())
        r = np.linspace(0, Rmax, nr)
        def scan(ph):
            c, s = np.cos(ph)[:, None], np.sin(ph)[:, None]
            return self.logK(c*r, s*r)[0] - lT
        coarse = np.linspace(0, 2*math.pi, ncoarse+1)[:-1]
        hit = np.concatenate([(scan(coarse[i:i+300]) > 0).any(1) for i in range(0, ncoarse, 300)])
        step = 2*math.pi/ncoarse
        if not hit.any(): return 0.0
        start = int(np.argmin(hit))
        idx = np.flatnonzero(np.roll(hit, -start))
        blocks = np.split(idx, np.flatnonzero(np.diff(idx) > 1)+1)
        total = 0.0
        for bl in blocks:
            lo = coarse[start] + (bl[0]-1)*step; hi = coarse[start] + (bl[-1]+1)*step
            ph = lo + (np.arange(nang)+0.5)*(hi-lo)/nang
            H = np.concatenate([scan(ph[i:i+300]) for i in range(0, nang, 300)])
            pos = H > 0
            flips = np.argwhere(pos[:, 1:] != pos[:, :-1])
            A, K = flips[:, 0], flips[:, 1]
            left, right = r[K].copy(), r[K+1].copy(); sl = pos[A, K]
            for _ in range(42):
                mid = 0.5*(left+right)
                hm = self.logK(np.cos(ph[A])*mid, np.sin(ph[A])*mid)[0] - lT > 0
                same = hm == sl
                left = np.where(same, mid, left); right = np.where(same, right, mid)
            root = 0.5*(left+right)
            ia, lr, hr = [], [], []
            for i in np.flatnonzero(pos.any(1)):
                pts = list(root[A == i])
                if pos[i, 0]: pts.insert(0, 0.0)
                if pos[i, -1]: pts.append(Rmax)
                for k in range(0, len(pts), 2):
                    ia.append(i); lr.append(pts[k]); hr.append(pts[k+1])
            ia = np.array(ia); lr = np.array(lr); hr = np.array(hr)
            e = (np.linspace(0, 1, NS+1))**2
            for c0 in range(0, len(ia), 300):
                I, a0, b0 = ia[c0:c0+300], lr[c0:c0+300], hr[c0:c0+300]
                pa = a0[:, None] + (b0-a0)[:, None]*e[:-1]; pb = a0[:, None] + (b0-a0)[:, None]*e[1:]
                rr = 0.5*(pa+pb)[..., None] + 0.5*(pb-pa)[..., None]*gx
                ww = 0.5*(pb-pa)[..., None]*gw
                ang = ph[I][:, None, None]
                dA = self.parts(np.cos(ang)*rr, np.sin(ang)*rr)[2]
                total += float((dA*rr*ww).sum())*(hi-lo)/nang
        return total

# A. circuit formula against the Gauss equation of the relation surface
def K_gauss(w, p):
    W = np.array(w, float); x = W - p @ W
    V = np.c_[np.ones(len(w)), x]; G = V.T @ (p[:, None]*V)
    perp = lambda f: f - V @ np.linalg.solve(G, V.T @ (p*f))
    a, b, c = perp(x[:, 0]**2), perp(x[:, 1]**2), perp(x[:, 0]*x[:, 1])
    return 0.25 + (np.sum(p*a*b) - np.sum(p*c*c))/(4*np.linalg.det(G))
npr = np.random.default_rng(20261224); err = 0.0; done = col = 0
while done < 1500:
    n = 4 + done % 5
    w = [(rng.randint(-4, 4), rng.randint(-4, 4)) for _ in range(n)]
    if len(set(w)) < n or not bases(w) or not circuits(w): continue
    done += 1; col += not gen_pos(w)
    S = Sector(w, [rng.randint(1, 5) for _ in w]); th = npr.normal(size=2)*0.4
    z = S.w @ th + S.lk; p = np.exp(z - z.max()); p /= p.sum()
    sg, lk = S.parts(np.array(th[0]), np.array(th[1]))[:2]
    k1 = K_gauss(w, p); k2 = 0.25 + float(sg*np.exp(lk))
    err = max(err, abs(k1-k2)/(1+abs(k1)))
rec("A1_circuit_formula_vs_gauss_equation", err < 1e-8, {"sectors": done, "with_collinear_triples": col, "max_rel_error": err})

# E. total curvature
def hull(pts):
    pts = sorted(pts)
    def half(ps):
        h = []
        for p in ps:
            while len(h) >= 2 and det(h[-2], h[-1], p) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    return half(pts) + half(pts[::-1])
def total_predicted(w):
    H = hull(w); ks = []
    for o in H:
        rest = hull([p for p in w if p != o])
        ks.append(sum(det(a, b, o) < 0 for a, b in zip(rest, rest[1:]+rest[:1])))
    return math.pi/2*(4 - 2*len(H) + sum(ks)), len(H), ks

tc = {
    "triangle_centroid": ([(0,0),(3,0),(0,3),(1,1)], None, 0.12),
    "convex_pentagon": ([(0,0),(2,0),(3,2),(1,3),(-1,1)], (1,2,1,3,1), 0.12),
    "hexagon": (lattice_bounded["hexagon_6"], (2,1,1,3,1,1), 0.14),
    "triangle_two_inside": ([(0,0),(5,0),(0,5),(1,2),(2,1)], (1,1,2,1,1), 0.1),
    "quadrilateral_one_inside": ([(0,0),(4,0),(5,4),(0,3),(2,1)], (1,1,1,2,1), 0.1),
    "triangle_three_inside": ([(0,0),(7,0),(0,7),(1,1),(1,2),(2,1)], None, 0.09),
}
for name, (w, kap, h) in tc.items():
    assert gen_pos(w), name
    pred, hv, ks = total_predicted(w)
    val, av, area = Sector(w, kap).total_curvature(h)
    rec("E_total_curvature_"+name, abs(val-pred) < 2e-4,
        {"hull_vertices": hv, "k": ks, "predicted_over_pi": pred/math.pi, "quadrature_over_pi": val/math.pi,
         "integral_abs_K_over_pi": av/math.pi, "area": area})

# F. tail law
def logsum(a):
    m = a.max(-1); return m + np.log(np.exp(a - m[..., None]).sum(-1))

def constant(S, q, crit, arcs):
    """(C, m): F(T) ~ C T^{-q} (log T)^m, from the initial forms."""
    P, B, Q = newton(S.wi, S.kappa); q = float(q)
    coef = {}
    for J, pr in circuits(S.wi):
        v = vsum(S.wi, J); coef[v] = coef.get(v, 0) - pr/4*math.prod(S.kappa[j] for j in J)
    Bc = {}
    for T, d2 in bases(S.wi):
        v = vsum(S.wi, T); Bc[v] = Bc.get(v, 0) + d2*math.prod(S.kappa[j] for j in T)
    def face(pts, u):
        h = max(dot(u, p) for p in pts); return [p for p in pts if dot(u, p) == h]
    def forms(u):
        fZ = [(p, S.kappa[i]) for i, p in enumerate(S.wi) if p in face(P, u)]
        fD = [(v, Bc[v]) for v in face(B, u)]
        fN = [(v, coef[v]) for v in face(Q, u)]
        return fZ, fD, fN
    if arcs:
        total = 0.0
        for u, v in arcs:
            mid = (u[0]+v[0], u[1]+v[1]); fZ, fD, fN = forms(mid)
            assert len(fZ) == len(fD) == len(fN) == 1
            # area of {theta in the cone : rho(theta) <= 1}
            ru = float(newton_data(P, B, Q, u)[0]); rv = float(newton_data(P, B, Q, v)[0])
            area = 0.5*abs(u[0]*v[1]-u[1]*v[0])/(ru*rv)
            g = fD[0][1]**0.5/fZ[0][1]**1.5
            f = abs(fN[0][1])*fZ[0][1]**2/fD[0][1]**2
            total += 2*area*g*f**q/q
        return total, 1
    total = 0.0
    for u in crit:
        un = math.hypot(*u); e = (u[0]/un, u[1]/un); v = (-e[1], e[0])
        beta = float(newton_data(P, B, Q, u)[1])/un
        fZ, fD, fN = forms(u)
        def integrand(t):
            ev = lambda fm: np.stack([t*dot(v, p) + math.log(abs(c)) for p, c in fm], -1)
            lZ = logsum(ev(fZ)); lD = logsum(ev(fD))
            a = ev(fN); m = a.max(-1)
            val = (np.array([math.copysign(1, c) for _, c in fN])*np.exp(a - m[..., None])).sum(-1)
            lN = m + np.log(np.abs(val) + 1e-300)
            return np.exp((0.5-2*q)*lD + q*lN + (2*q-1.5)*lZ)
        L = 40.0
        while True:
            t = np.linspace(-L, L, 400001); y = integrand(t)
            if max(y[0], y[-1]) < 1e-13*y.max(): break
            L *= 2
        total += float(y.sum()*(t[1]-t[0]))/beta
    return total, 0

def beta_formula(S, eta):
    """closed constant in general position, without logarithm: sum over the minimal 2-edges"""
    w, k = S.wi, S.kappa; q = float(q_of(eta)); total = 0.0
    for e, z, l, b, a in two_edges(w):
        if e != eta: continue
        J = sorted((z, l, a, b))
        pr = next(p for j, p in circuits([w[i] for i in J]))
        c = abs(pr)/4
        ex, ey = w[l][0]-w[z][0], w[l][1]-w[z][1]; ell = math.hypot(ex, ey)
        da = abs(det(w[z], w[l], w[a]))/ell
        betav = da*(2-float(eta))/2
        mid = ((w[z][0]+w[l][0])/2, (w[z][1]+w[l][1])/2)
        coord = lambda p: -((p[0]-mid[0])*ex + (p[1]-mid[1])*ey)/(ell*ell/2)   # +1 at z, -1 at l
        A = det(w[a], w[b], w[z])**2*k[z]; Bc = det(w[a], w[b], w[l])**2*k[l]
        nu = 2*q-0.5; kap = (q-1)*coord(w[a]) - (q-0.5)*coord(w[b])
        x, y = (nu+kap)/2, (nu-kap)/2
        total += (c**q * k[a]**(q-1) * k[b]**(0.5-q) * (k[z]*k[l])**q * A**(-x) * Bc**(-y)
                  * math.exp(math.lgamma(x)+math.lgamma(y)-math.lgamma(x+y)) / (betav*ell))
    return total

tails = {
    "pentagon":            ([(0,0),(2,0),(3,2),(1,3),(-1,1)], None),
    "pentagon_weights":    ([(0,0),(2,0),(3,2),(1,3),(-1,1)], (2,1,3,1,2)),
    "triangle_two_inside": ([(0,0),(5,0),(0,5),(1,2),(2,1)], (1,1,2,1,1)),
    "six_labels":          ([(0,0),(4,0),(5,3),(3,5),(0,3),(2,1)], None),
    "five_labels_log":     ([(5,0),(-1,0),(0,1),(0,-1),(-3,-1)], None),
    "collinear_five":      ([(0,0),(1,0),(2,0),(0,1),(3,2)], None),
    "collinear_six":       ([(0,0),(1,0),(2,0),(0,1),(1,1),(3,2)], (1,2,1,1,3,1)),
}
for name, (w, kap) in tails.items():
    if name == "five_labels_log":
        assert gen_pos(w) and log_pair(w, two_edges(w), min(e[0] for e in two_edges(w)))
    S = Sector(w, kap)
    q, arc, (crit, arcs) = newton_qstar(S.wi, S.kappa)
    C, m = constant(S, q, crit, arcs)
    # the next-order term decays like a small power of T when q is close to 1, so T must then be large
    Ts = [1e8, 1e12, 1e16] if q > 2 or name == "collinear_five" else [1e40, 1e80, 1e120]
    G = [S.tail(T, float(q))*T**float(q) for T in Ts]
    info = {"labels": w, "weights": S.kappa, "q_star": str(q), "log_power": m, "C": C, "T": Ts, "F_times_T^q": G}
    if m == 0:
        errs = [abs(g/C-1) for g in G]; info["rel_errors"] = errs
        ok = errs[-1] < 3e-3
    else:
        slope = (G[2]-G[1])/math.log(Ts[2]/Ts[1]); info["slope_in_logT"] = slope
        info["rel_error"] = abs(slope/C-1); ok = info["rel_error"] < 3e-3
    if gen_pos(w) and m == 0:
        eta = min(e[0] for e in two_edges(w))
        info["C_beta_formula"] = beta_formula(S, eta)
        ok = ok and abs(info["C_beta_formula"]/C - 1) < 1e-6 and q == q_of(eta)
    rec("F_tail_"+name, ok, info)

# K. mesh convergence of the tail quadrature: angular scan, angular nodes, radial scan and radial panels refined together
info = {}; ok = True
levels = [dict(ncoarse=3000, nang=750, nr=800, NS=20), dict(), dict(ncoarse=12000, nang=3000, nr=3200, NS=80)]
for name, (w, kap) in tails.items():
    S = Sector(w, kap); q = float(newton_qstar(S.wi, S.kappa)[0])
    T = 1e12 if q > 2 or name == "collinear_five" else 1e80
    v = [S.tail(T, q, **lv)*T**q for lv in levels]
    d1, d2 = abs(v[0]/v[2]-1), abs(v[1]/v[2]-1)
    info[name] = {"T": T, "F_times_T^q_coarse_default_fine": v, "coarse_vs_fine": d1, "default_vs_fine": d2}
    ok &= d2 < 1e-4
rec("K_tail_quadrature_mesh_convergence", ok, info)

# G. the four-label constants of v001 are reproduced
info = {}; ok = True
for name, w, want, mw in (
        ("labels_1_2_3_8", [(0,0),(1,0),(0,1),(3,2)], 3*math.sqrt(2)*math.pi/10*(3/32)**1.25, 0),
        ("interior_centroid", [(0,0),(3,0),(0,3),(1,1)], 1.2*0.75**1.25, 0),
        ("trapezoid_1_2", [(2,0),(-1,0),(0,2),(0,-1)], 1/9, 0),
        ("kite", [(-3,0),(1,0),(0,1),(0,-1)], 2*27**-1.5, 1)):
    S = Sector(w); q, arc, (crit, arcs) = newton_qstar(S.wi); C, m = constant(S, q, crit, arcs)
    info[name] = {"C": C, "v001": want, "log_power": m}; ok &= m == mw and abs(C/want-1) < 1e-6
rec("G_reproduces_v001_constants", ok, info)

# H. the examples quoted in the text
def qw(w): return q_of(min(e[0] for e in two_edges(w)))
quad = [(0,0),(1,0),(0,1),(3,2)]; square = [(0,0),(1,0),(0,1),(1,1)]
oct_ = lattice_bounded["octagon_8"]
oct_q = sorted({qw(list(c)) for c in itertools.combinations(oct_, 4) if gen_pos(c) and qw(list(c)) is not None})
fifth = [(x, y) for x in range(-6, 8) for y in range(-6, 8) if gen_pos(square+[(x, y)])]
ok = (qw(quad) == F(5, 4) and qw(quad+[(2,2)]) == 2 and qw(quad+[(4,-4)]) == F(37, 36)
      and all(qw(square+[p]) is not None for p in fifth)
      and oct_q == [F(7,6), F(5,4), F(4,3), F(3,2), F(7,4), F(2)])
rec("H_quoted_examples", ok, {"octagon_subset_exponents": [str(x) for x in oct_q], "fifth_points_on_square": len(fifth)})

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asci_i_v002_1_verification.json")
json.dump(R, open(out, "w"), indent=1)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
