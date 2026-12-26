#!/usr/bin/env python3
"""ASCI-I v003 verification: exact finite controls (integer and rational arithmetic) and one numerical control.
Needs Python 3 and numpy. Run:  python asci_i_v003_verify.py   (writes the .json beside it)."""
import json, math, os, itertools, random, collections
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


# ------------------------------------------------------------ polygons from edge vectors
def wedge(u, v): return u[0]*v[1]-u[1]*v[0]
def vertices(e):
    x = y = 0; out = []
    for dx, dy in e:
        out.append((x, y)); x += dx; y += dy
    assert (x, y) == (0, 0), "polygon does not close"
    return out
def areas(e): return [wedge(e[i], e[(i+1) % len(e)]) for i in range(len(e))]
def turns(e):
    up = lambda v: v[1] > 0 or (v[1] == 0 and v[0] > 0)
    return sum(not up(e[i]) and up(e[(i+1) % len(e)]) for i in range(len(e)))
def edges_of(v): return [(v[(i+1) % len(v)][0]-v[i][0], v[(i+1) % len(v)][1]-v[i][1]) for i in range(len(v))]
def opposite_pairs(e):
    n = len(e); where = {(e[i], e[(i+1) % n]): i for i in range(n)}
    return [(i, where[k]) for i in range(n)
            for k in [((-e[i][0], -e[i][1]), (-e[(i+1) % n][0], -e[(i+1) % n][1]))] if k in where]
def paired_insert(e, i, j):
    """insert e_i+e_{i+1} after e_i and the opposite vector after e_j"""
    n = len(e); w = (e[i][0]+e[(i+1) % n][0], e[i][1]+e[(i+1) % n][1])
    out = []
    for k, v in enumerate(e):
        out.append(v)
        if k == i: out.append(w)
        if k == j: out.append((-w[0], -w[1]))
    return out

SQUARE = [(1,0),(0,1),(-1,0),(0,-1)]
TRIANGLE = [(1,0),(0,1),(-1,-1)]
NINE = edges_of([(0,0),(1,0),(2,1),(2,2),(1,3),(-1,4),(-2,4),(-2,3),(-1,1)])
THIRTEEN = [(1,0),(4,1),(3,1),(2,1),(1,1),(0,1),(-1,1),(-1,0),(-3,-1),(-2,-1),(-3,-2),(-1,-1),(0,-1)]
SEVEN = edges_of([(0,21),(3,30),(18,35),(24,29),(24,9),(18,0),(8,5)][::-1])
ELEVEN = [(1,0),(-2,2),(-4,3),(-2,1),(-4,1),(-2,0),(-2,-1),(0,-1),(2,-1),(6,-2),(7,-2)]

def family(nmax):
    out = {3: TRIANGLE, 4: SQUARE, 7: SEVEN, 9: NINE, 11: ELEVEN, 13: THIRTEEN}
    for seed in (SQUARE, THIRTEEN):
        e = seed
        while len(e)+2 <= nmax:
            i, j = opposite_pairs(e)[0]
            e = paired_insert(e, i, j); out[len(e)] = e
    return out

# V1. a bounded strictly convex lattice sector for every n in 3..60 except 5
fam = family(60); bad = []
delta = {}
for n, e in sorted(fam.items()):
    V = vertices(e); A = set(areas(e)); delta[n] = min(A)
    ok = len(e) == n and len(A) == 1 and min(A) > 0 and turns(e) == 1 and gen_pos(V)
    if n >= 4: ok = ok and all(t[0] == 1 for t in two_edges(V))
    if not ok: bad.append(n)
want = [n for n in range(3, 61) if n != 5]
rec("V1_bounded_lattice_polygons_n_3_to_60", not bad and sorted(fam) == want,
    {"cardinalities": len(fam), "failed": bad, "area_constant_not_1": {str(n): d for n, d in delta.items() if d != 1}})

# V2. unit area: all smooth complete fans with n rays, as blow-ups of the Hirzebruch fans F_a, a in Z
def fans(n):
    """rays are (x0,y0,x1,y1) = (x0+a*x1, y0+a*y1); one representative per cyclic insertion pattern"""
    cur = {((1,0,0,0),(0,1,0,0),(-1,0,0,1),(0,-1,0,0))}
    for _ in range(4, n):
        new = set()
        for e in cur:
            for i in range(len(e)):
                f = e[:i+1] + (tuple(p+q for p, q in zip(e[i], e[(i+1) % len(e)])),) + e[i+1:]
                new.add(min(f[j:]+f[:j] for j in range(len(f))))
        cur = new
    return cur
info = {}
for n in range(4, 12):
    pats = fans(n); zero = 0
    for e in pats:
        x0, y0, x1, y1 = (sum(c) for c in zip(*e))
        if x1 == 0 and y1 == 0: zero += (x0 == 0 and y0 == 0)
        else:
            a = F(-x0, x1) if x1 else F(-y0, y1)
            zero += (a.denominator == 1 and x0+a*x1 == 0 and y0+a*y1 == 0)
    info[str(n)] = {"patterns": len(pats), "with_zero_ray_sum": zero}
rec("V2_unit_area_exists_exactly_when_n_not_5_7_11_up_to_11",
    all((v["with_zero_ray_sum"] == 0) == (int(n) in (5, 7, 11)) for n, v in info.items()), info)

# V3. convex polygons: bounded (all two-edges parallel) exactly when all vertex triangles are equal
rng = random.Random(20261224)
def agree(V):
    return (len(set(areas(edges_of(V)))) == 1) == all(t[0] == 1 for t in two_edges(V))
bad = tried = equal = 0
def sheared(e):
    a, b, c, d = rng.choice([(1,1,0,1),(1,0,2,1),(2,1,1,1),(3,2,1,1),(1,0,0,1)]); s = rng.randint(1, 3)
    return [(s*(a*x+b*y), c*x+d*y) for x, y in e]
for n, e in fam.items():
    if 4 <= n <= 13:
        for _ in range(20):
            V = vertices(sheared(e)); tried += 1; equal += 1; bad += not agree(V)
            k = rng.randrange(n); W = [(10*x, 10*y) for x, y in V]; W[k] = (W[k][0]+rng.choice((-1,1)), W[k][1])
            H = hull(W)
            if len(H) == n: tried += 1; bad += not agree(H)
for _ in range(4000):
    H = hull(list({(rng.randint(-9, 9), rng.randint(-9, 9)) for _ in range(rng.randint(4, 12))}))
    if len(H) >= 4: tried += 1; equal += len(set(areas(edges_of(H)))) == 1; bad += not agree(H)
rec("V3_bounded_iff_equal_vertex_triangles", bad == 0, {"polygons": tried, "with_equal_triangles": equal, "discrepancies": bad})

# V4. repeated paired insertion at random admissible places
bad = 0; steps = 0
for trial in range(200):
    e = rng.choice([SQUARE, THIRTEEN, fam[6], fam[8]]); A = areas(e)[0]
    for _ in range(rng.randint(1, 8)):
        i, j = rng.choice(opposite_pairs(e)); e = paired_insert(e, i, j); steps += 1
        V = vertices(e)
        bad += not (set(areas(e)) == {A} and turns(e) == 1 and all(t[0] == 1 for t in two_edges(V)))
rec("V4_random_paired_insertions", bad == 0, {"insertions": steps, "discrepancies": bad})

# V5. all five-label lattice sectors on three grids: the bounded ones are exactly the listed families
def family_of(w):
    triples = [T for T in itertools.combinations(range(5), 3) if det(*[w[t] for t in T]) == 0]
    if len(triples) == 0: return None
    if len(triples) >= 4: return "four_collinear"
    if len(triples) == 2:
        (o,) = set(triples[0]) & set(triples[1])
        ok = all(w[a][0]+w[b][0] == 2*w[o][0] and w[a][1]+w[b][1] == 2*w[o][1]
                 for a, b in [tuple(set(T)-{o}) for T in triples])
        return "parallelogram_with_centre" if ok else None
    if len(triples) == 1:
        A, M, B = sorted(w[t] for t in triples[0]); C, D = [w[i] for i in range(5) if i not in triples[0]]
        ab = (B[0]-A[0], B[1]-A[1]); cd = (D[0]-C[0], D[1]-C[1])
        ok = (A[0]+B[0] == 2*M[0] and A[1]+B[1] == 2*M[1] and wedge(ab, cd) == 0
              and (abs(2*cd[0]), abs(2*cd[1])) == (abs(ab[0]), abs(ab[1])) and det(A, B, C)*det(A, B, D) > 0)
        return "half_base_trapezoid_with_midpoint" if ok else None
    return None
info = {}; bad = 0
for m in (4, 5, 6):
    cnt = collections.Counter(); total = 0
    for w in itertools.combinations([(x, y) for x in range(m) for y in range(m)], 5):
        if all(det(w[0], w[1], p) == 0 for p in w): continue
        total += 1
        bounded = newton_qstar(list(w))[0] is None
        kind = family_of(w)
        bad += bounded != (kind is not None)
        if bounded: cnt[kind or "UNEXPECTED"] += 1
    info["grid_%dx%d" % (m, m)] = {"sectors": total, **cnt}
rec("V5_five_label_classification", bad == 0, {**info, "discrepancies": bad})

# V6. interior labels added to a bounded octagon
octagon = [(200*x, 200*y) for x, y in [(1,0),(2,0),(3,1),(3,2),(2,3),(1,3),(0,2),(0,1)]]
base_te = sorted((e[0], e[1], e[2], frozenset(e[3:])) for e in two_edges(octagon))
W = list(octagon)
while len(W) < 40:
    p = (300+rng.randint(-80, 80), 300+rng.randint(-80, 80))
    if gen_pos(W+[p]): W.append(p)
te = sorted((e[0], e[1], e[2], frozenset(e[3:])) for e in two_edges(W))
pred, hv, ks = total_predicted(W)
rec("V6_interior_labels", te == base_te and fan_exact(W)[0] <= 0 and hv == 8 and ks == [1]*8 and abs(pred+2*math.pi) < 1e-12,
    {"labels": len(W), "hull_vertices": hv, "two_edges_unchanged": te == base_te, "total_curvature_over_pi_predicted": pred/math.pi})

# V7. total curvature by quadrature for a unit-area nonagon and an octagon with two interior labels
for name, w, h, want in (("nonagon", vertices(NINE), 0.08, -2.5),
                         ("octagon_two_inside", [(1,0),(2,0),(3,1),(3,2),(2,3),(1,3),(0,2),(0,1),(1,1),(2,2)], 0.12, -2.0),):
    if name == "octagon_two_inside":
        w = [(5*x, 5*y) for x, y in w[:8]] + [(6,6), (7,8)]
        w = [(x, y) for x, y in w]; h = h/5
    assert gen_pos(w)
    val, av, area = Sector(w).total_curvature(h)
    rec("V7_total_curvature_"+name, abs(val/math.pi-want) < 5e-4,
        {"predicted_over_pi": want, "quadrature_over_pi": val/math.pi, "area": area})

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asci_i_v003_verification.json")
json.dump(R, open(out, "w"), indent=1)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
