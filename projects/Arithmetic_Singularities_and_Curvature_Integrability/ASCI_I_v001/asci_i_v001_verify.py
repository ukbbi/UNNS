#!/usr/bin/env python3
"""ASCI-I v001 verification: exact finite controls and a numerical tail control.
Needs Python 3 and numpy. Run:  python asci_i_v001_verify.py   (writes the .json beside it)."""
import json, math, os, itertools, random
from fractions import Fraction as F
import numpy as np

R = {}
def rec(key, ok, info):
    R[key] = {"pass": bool(ok), "info": info}
    print(key, "PASS" if ok else "FAIL", json.dumps(info)[:400], flush=True)

# ---------------------------------------------------------------- exact data
def det(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

def relation(w):
    """Primitive affine relation of four planar integer points; lattice index kappa."""
    a = []
    for i in range(4):
        t = [w[j] for j in range(4) if j != i]
        a.append((-1)**i * det(*t))
    g = math.gcd(*[abs(x) for x in a])
    return ([x//g for x in a], g) if g else (a, 0)

def eta_of(a):
    return min(F(abs(a[i]), abs(a[j])) for i in range(4) for j in range(4) if a[i]*a[j] < 0)

def kite_type(a):
    """relation is (b,d,-c,-c) up to order and sign, with b != d"""
    pos = [x for x in a if x > 0]; neg = [-x for x in a if x < 0]
    if len(pos) != 2: return False
    return (pos[0] == pos[1]) != (neg[0] == neg[1])

def fan_control(w):
    """max of rho/L and min of beta/rho over the extreme rays of the ordering fan, exactly.
    Returns (max rho/L, min beta/rho or None, True if a whole 2-cone attains the max)."""
    rays = set()
    for i, j in itertools.combinations(range(4), 2):
        dx, dy = w[j][0]-w[i][0], w[j][1]-w[i][1]
        g = math.gcd(dx, dy); n = (-dy//g, dx//g)
        rays.add(n); rays.add((-n[0], -n[1]))
    def data(u):
        s = sorted(u[0]*x + u[1]*y for x, y in w)
        M, m, B = s[3], s[0], sum(s)
        return 2*M+2*m-B, M-m, F(3*M+m-B, 2)
    d = {u: data(u) for u in rays}
    best = max(F(r, L) for r, L, _ in d.values())
    q = min((b/r for r, _, b in d.values() if r > 0), default=None)
    order = sorted(rays, key=lambda u: math.atan2(u[1], u[0]))
    cone = False
    for u, v in zip(order, order[1:]+order[:1]):
        if F(d[u][0], d[u][1]) == best == F(d[v][0], d[v][1]):
            # interior direction of the cone between the two adjacent rays
            L1, L2 = d[u][1], d[v][1]
            mid = (u[0]*L2 + v[0]*L1, u[1]*L2 + v[1]*L1)
            r, L, _ = data(mid)
            if L and F(r, L) == best: cone = True
    return best, q, cone

def run_fan(name, configs):
    n = {"convex": 0, "interior": 0, "parallelogram": 0, "kite_type": 0, "collinear_triple": 0}
    bad = 0
    for w in configs:
        a, g = relation(w)
        if g == 0: continue                       # all four on a line: not planar
        if 0 in a:
            n["collinear_triple"] += 1; continue
        eta = eta_of(a); best, q, cone = fan_control(w)
        interior = a[0]*a[1]*a[2]*a[3] < 0
        if best != 1-eta: bad += 1
        if eta == 1:
            n["parallelogram"] += 1
            if q is not None: bad += 1
            continue
        n["interior" if interior else "convex"] += 1
        n["kite_type"] += kite_type(a)
        if q != (2-eta)/(2*(1-eta)): bad += 1
        if cone != kite_type(a): bad += 1
        if interior and not (1 < q <= F(5, 4)): bad += 1
    rec(name, bad == 0, {"counts": n, "discrepancies": bad})

grid = [(x, y) for x in range(6) for y in range(6)]
run_fan("A1_fan_exhaustive_6x6_grid", itertools.combinations(grid, 4))
rng = random.Random(20261224)
def rand_cfg():
    while True:
        w = [(rng.randint(-60, 60), rng.randint(-60, 60)) for _ in range(4)]
        if len(set(w)) == 4: return w
run_fan("A2_fan_random_10000_seed_20261224", [rand_cfg() for _ in range(10000)])

# realization of prescribed rational exponents
bad = 0; tested = 0
for den in range(1, 30):
    for num in range(den+1, 6*den+1):
        Q = F(num, den); eta = 2*(Q-1)/(2*Q-1)
        p, s = eta.numerator, eta.denominator
        w = [(s, 0), (-p, 0), (0, s), (0, -p)]
        a, _ = relation(w); tested += 1
        best, q, _ = fan_control(w)
        if q != Q: bad += 1
rec("A3_trapezoid_realizes_Q", bad == 0, {"rationals_tested": tested, "discrepancies": bad})

# ---------------------------------------------------------------- numerical tail control
class Sector:
    def __init__(self, w, c=(1, 1, 1, 1)):
        self.w = np.array(w, float); self.c = np.array(c, float)
        self.a, g = relation(w); self.kappa = g
        self.eta = float(eta_of(self.a)); self.q = (2-self.eta)/(2*(1-self.eta))
        a = np.array(self.a, float)
        self.la = 2*np.log(np.abs(a)); self.lPi = np.log(np.abs(a)).sum()
        self.sgn = np.sign(np.prod(a))

    def eval(self, x, y):
        """log|K| and area density at theta=(x,y)"""
        z = x[..., None]*self.w[:, 0] + y[..., None]*self.w[:, 1] + np.log(self.c)
        m = z.max(-1, keepdims=True)
        lp = z - m - np.log(np.exp(z-m).sum(-1, keepdims=True))
        lP = lp.sum(-1)
        t = self.la - lp
        tm = t.max(-1, keepdims=True)
        lS = tm[..., 0] + np.log(np.exp(t-tm).sum(-1))
        lX = self.lPi - math.log(4) - lP - 2*lS
        X = self.sgn*np.exp(np.minimum(lX, 690.0))
        logK = np.where(lX > 40, lX, np.log(np.abs(0.25 - X) + 1e-300))
        dA = self.kappa*np.exp(0.5*(lP + lS))
        return logK, dA

    def beta_min(self):
        ph = np.linspace(0, 2*math.pi, 4001)
        s = np.cos(ph)[:, None]*self.w[:, 0] + np.sin(ph)[:, None]*self.w[:, 1]
        return float(((3*s.max(1) + s.min(1) - s.sum(1))/2).min())

    def tail(self, Ts, nang=1500, nr=1600):
        """F(T) = area{|K|>T} by quadrature in polar coordinates."""
        gx, gw = np.polynomial.legendre.leggauss(8)
        out = []
        for T in Ts:
            lT = math.log(T)
            Rmax = (self.q*lT + 34)/self.beta_min()
            r = np.linspace(0, Rmax, nr)
            def scan(ph):
                c, s = np.cos(ph)[:, None], np.sin(ph)[:, None]
                return self.eval(c*r, s*r)[0] - lT
            # coarse pass: angular support
            coarse = np.linspace(0, 2*math.pi, 6001)[:-1]
            hit = np.concatenate([(scan(coarse[i:i+500]) > 0).any(1) for i in range(0, 6000, 500)])
            step = 2*math.pi/6000
            if not hit.any(): out.append(0.0); continue
            start = int(np.argmin(hit))           # a direction outside the support
            h = np.roll(hit, -start); idx = np.flatnonzero(h)
            blocks = np.split(idx, np.flatnonzero(np.diff(idx) > 1)+1)
            total = 0.0
            for bl in blocks:
                lo = coarse[start] + (bl[0]-1)*step; hi = coarse[start] + (bl[-1]+1)*step
                ph = lo + (np.arange(nang)+0.5)*(hi-lo)/nang
                H = scan(ph)
                pos = H > 0
                flips = np.argwhere(pos[:, 1:] != pos[:, :-1])
                A, K = flips[:, 0], flips[:, 1]
                left, right = r[K].copy(), r[K+1].copy()
                sl = pos[A, K]
                for _ in range(45):
                    mid = 0.5*(left+right)
                    hm = self.eval(np.cos(ph[A])*mid, np.sin(ph[A])*mid)[0] - lT > 0
                    same = hm == sl
                    left = np.where(same, mid, left); right = np.where(same, right, mid)
                root = 0.5*(left+right)
                # intervals {H>0} on each angle
                ia, lo_r, hi_r = [], [], []
                for i in np.flatnonzero(pos.any(1)):
                    pts = list(root[A == i])
                    if pos[i, 0]: pts.insert(0, 0.0)
                    if pos[i, -1]: pts.append(Rmax)
                    for k in range(0, len(pts), 2):
                        ia.append(i); lo_r.append(pts[k]); hi_r.append(pts[k+1])
                ia = np.array(ia); lo_r = np.array(lo_r); hi_r = np.array(hi_r)
                NS = 48
                for c0 in range(0, len(ia), 400):
                    I, a0, b0 = ia[c0:c0+400], lo_r[c0:c0+400], hi_r[c0:c0+400]
                    # quadratically graded panels: finest at the threshold radius
                    e = (np.linspace(0, 1, NS+1))**2
                    pa = a0[:, None] + (b0-a0)[:, None]*e[:-1]; pb = a0[:, None] + (b0-a0)[:, None]*e[1:]
                    rr = 0.5*(pa+pb)[..., None] + 0.5*(pb-pa)[..., None]*gx
                    ww = 0.5*(pb-pa)[..., None]*gw
                    ang = ph[I][:, None, None]
                    dA = self.eval(np.cos(ang)*rr, np.sin(ang)*rr)[1]
                    total += float((dA*rr*ww).sum())*(hi-lo)/nang
            out.append(total)
        return out

def lbeta(x, y): return math.lgamma(x)+math.lgamma(y)-math.lgamma(x+y)

def constant(sec):
    """the closed constant: (C, log_power). F(T) ~ C T^{-q} (log T)^log_power."""
    a, c, eta, q = sec.a, [float(v) for v in sec.c], eta_of(sec.a), sec.q
    et = float(eta)
    if kite_type(a):
        j = next(j for j in range(4) for k in range(4)
                 if a[j]*a[k] < 0 and F(abs(a[j]), abs(a[k])) == eta)
        k, l = [i for i in range(4) if a[i]*a[j] < 0]
        z = next(i for i in range(4) if i not in (j, k, l))
        C0 = c[k]*c[l]*c[j]**(-et)*c[z]**(et-2)
        B = et/(4*(2-et)**3)*C0**(-1/(2-et))
        return 2*et/(1-et)*B**q, 1
    total = 0.0
    for j in range(4):
        for k in range(4):
            if a[j]*a[k] < 0 and F(abs(a[j]), abs(a[k])) == eta:
                l, z = [i for i in range(4) if i not in (j, k)]
                al, ga = -a[l]/a[k], -a[z]/a[k]
                C0 = (c[k]*c[j]**(-et)*c[l]**(-al)*c[z]**(-ga)
                      * abs(a[z])**(-2*al) * abs(a[l])**(-2*ga))
                total += (2/((2-et)*abs(a[k]))
                          * (abs(a[j]*a[k])/(4*abs(a[l]*a[z])))**q
                          * C0**(-1/(2*(1-et)))
                          * math.exp(lbeta((1+ga)/(2*(1-et)), (1+al)/(2*(1-et)))))
    return total, 0

cases = {
 "1238_unit":        ([(0,0),(1,0),(0,1),(3,2)], (1,1,1,1)),
 "1238_weights":     ([(0,0),(1,0),(0,1),(3,2)], (2,1,3,0.5)),
 "interior_centroid":([(0,0),(3,0),(0,3),(1,1)], (1,1,1,1)),
 "interior_generic": ([(0,0),(4,0),(0,4),(1,2)], (1,2,1,3)),
 "trapezoid_1_2":    ([(2,0),(-1,0),(0,2),(0,-1)], (1,1,1,1)),
 "trapezoid_3_4":    ([(4,0),(-3,0),(0,4),(0,-3)], (1,1,1,1)),
 "kite_unit":        ([(-3,0),(1,0),(0,1),(0,-1)], (1,1,1,1)),
 "kite_weights":     ([(-3,0),(1,0),(0,1),(0,-1)], (2,1,3,1)),
}
for name, (w, c) in cases.items():
    s = Sector(w, c); C, lp = constant(s)
    Ts = [1e8, 1e12, 1e16]
    Fv = s.tail(Ts)
    G = [f*T**s.q for f, T in zip(Fv, Ts)]
    if lp == 0:
        err = abs(G[-1]/C - 1)
        errs = [abs(g/C - 1) for g in G]
        rec("B_tail_"+name, err < 2e-3 and errs[0] >= errs[-1] - 1e-7,
            {"a": s.a, "q": str((2-eta_of(s.a))/(2*(1-eta_of(s.a)))), "log_power": 0,
             "C_closed": C, "F_times_T^q": G, "rel_errors": errs})
    else:
        slope = (G[2]-G[1])/math.log(Ts[2]/Ts[1])
        err = abs(slope/C - 1)
        rec("B_tail_"+name, err < 2e-3,
            {"a": s.a, "q": str((2-eta_of(s.a))/(2*(1-eta_of(s.a)))), "log_power": 1,
             "C_closed": C, "F_times_T^q": G, "slope_in_logT": slope, "rel_error": err})

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asci_i_v001_verification.json")
json.dump(R, open(out, "w"), indent=1)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
