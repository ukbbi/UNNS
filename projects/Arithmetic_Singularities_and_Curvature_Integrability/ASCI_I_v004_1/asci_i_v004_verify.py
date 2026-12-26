#!/usr/bin/env python3
"""ASCI-I v004 verification. Needs Python 3, numpy and gcc. Run:  python asci_i_v004_verify.py
(writes the .json beside it; a few minutes on two cores)."""
import json, math, os, itertools, random, collections, subprocess, re, tempfile
from fractions import Fraction as F
from math import isqrt, gcd
import numpy as np
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
R = {}
def rec(key, ok, info):
    R[key] = {"pass": bool(ok), "info": info}
    print(key, "PASS" if ok else "FAIL", json.dumps(info)[:400], flush=True)
HEPT = [(0,21),(3,30),(18,35),(24,29),(24,9),(18,0),(8,5)]
BASES = {4:[(0,0),(1,0),(1,1),(0,1)], 6:[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)], 7:HEPT,
         8:[(1,0),(2,0),(3,1),(3,2),(2,3),(1,3),(0,2),(0,1)],
         9:[(0,0),(1,0),(2,1),(2,2),(1,3),(-1,4),(-2,4),(-2,3),(-1,1)]}

# ---- shared routines (from version 003)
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

def family(nmax):
    out = {3: TRIANGLE, 4: SQUARE, 7: SEVEN, 9: NINE, 11: ELEVEN, 13: THIRTEEN}
    for seed in (SQUARE, THIRTEEN):
        e = seed
        while len(e)+2 <= nmax:
            i, j = opposite_pairs(e)[0]
            e = paired_insert(e, i, j); out[len(e)] = e
    return out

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

def agree(V):
    return (len(set(areas(edges_of(V)))) == 1) == all(t[0] == 1 for t in two_edges(V))

def sheared(e):
    a, b, c, d = rng.choice([(1,1,0,1),(1,0,2,1),(2,1,1,1),(3,2,1,1),(1,0,0,1)]); s = rng.randint(1, 3)
    return [(s*(a*x+b*y), c*x+d*y) for x, y in e]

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

# ---- V1. classification in general position against the direct two-edge test
def two_edge_bounded(W):
    for z, l in itertools.combinations(W, 2):
        for sg in (1, -1):
            up = [x for x in (sg*det(z, l, w) for w in W if w != z and w != l) if x > 0]
            if len(up) == 2 and up[0] != up[1]: return False
    return True
def beyond_second_diagonals(V, p):
    h = len(V); return h >= 7 and all(det(V[i], V[(i+3) % h], p) > 0 for i in range(h))
def equal_area(V):
    h = len(V)
    return len({det(V[i], V[(i+1) % h], V[(i+2) % h]) for i in range(h)}) == 1
def in_core_def(V, p):
    """at least three vertices strictly above p in every direction (check the critical directions)"""
    for v in V:
        dx, dy = v[0]-p[0], v[1]-p[1]
        for u in ((-dy, dx), (dy, -dx)):
            if sum(1 for w in V if u[0]*(w[0]-p[0]) + u[1]*(w[1]-p[1]) > 0) < 3: return False
    return True
def affine(P, s):
    M = random.choice([((1,0),(0,1)), ((1,1),(0,1)), ((1,0),(1,1)), ((2,1),(1,1)), ((0,-1),(1,0))])
    return [(s*(M[0][0]*x+M[0][1]*y), s*(M[1][0]*x+M[1][1]*y)) for x, y in P]

random.seed(4); n = bad = nb = ni = d3n = d3bad = 0
while n < 30000:
    if random.random() < 0.3:
        W = list({(random.randrange(-6,7), random.randrange(-6,7)) for _ in range(random.randrange(4,11))})
    else:
        h = random.choice(list(BASES)); V = affine(BASES[h], 40 if h != 7 else 8)
        if random.random() < 0.15:
            i = random.randrange(h); V[i] = (V[i][0]+random.choice([-1,1]), V[i][1])
        xs = [v[0] for v in V]; ys = [v[1] for v in V]; cx = sum(xs)//h; cy = sum(ys)//h
        k = random.randrange(0,4); w = random.choice([0.08,0.2,0.6])
        rx = int((max(xs)-min(xs))*w)+1; ry = int((max(ys)-min(ys))*w)+1
        W = V + list({(cx+random.randrange(-rx,rx+1), cy+random.randrange(-ry,ry+1)) for _ in range(k)} - set(V))
    if len(W) < 4 or not gen_pos(W): continue
    n += 1; V = hull(W); I = [p for p in W if p not in V]; h = len(V)
    direct = two_edge_bounded(W)
    thm = (h == 3 or equal_area(V)) and all(in_core_def(V, p) for p in I)
    bad += direct != thm
    if I: ni += 1; nb += direct
    for p in I:
        if h >= 4: d3n += 1; d3bad += in_core_def(V, p) != beyond_second_diagonals(V, p)
rec("V1_classification", bad == 0, {"configurations": n, "with_interior": ni, "bounded_with_interior": nb, "discrepancies": bad})

# ---- V2. core: half-plane description at sample points, and emptiness exactly for h <= 6
def clip(poly, a, b):
    """part of convex polygon strictly left of a->b (closure), exact rationals"""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i+1) % len(poly)]; dp = det(a, b, p); dq = det(a, b, q)
        if dp >= 0: out.append(p)
        if dp*dq < 0:
            t = F(dp, 1)/(dp-dq); out.append((p[0]+t*(q[0]-p[0]), p[1]+t*(q[1]-p[1])))
    return out
def area2(P): return sum(det((0,0), P[i], P[(i+1) % len(P)]) for i in range(len(P))) if len(P) > 2 else 0
def core_by_definition(V):
    P = list(V)
    for S in itertools.combinations(range(len(V)), 2):
        Q = hull([v for i, v in enumerate(V) if i not in S])
        if len(Q) < 3: return []
        for i in range(len(Q)):
            P = clip(P, Q[i], Q[(i+1) % len(Q)])
            if area2(P) == 0: return []
    return P
def random_convex(h):
    while True:
        H = hull(list({(random.randrange(-1000,1001), random.randrange(-1000,1001)) for _ in range(3*h)}))
        if len(H) >= h:
            V = [H[i] for i in sorted(random.sample(range(len(H)), h))]
            if len(hull(V)) == h: return hull(V)
random.seed(8); polys = 0; wrong = 0
for h in range(4, 13):
    for _ in range(40):
        V = random_convex(h); polys += 1
        A = core_by_definition(V); nonempty = area2(A) > 0 if A else False
        wrong += nonempty != (h >= 7)
        if h >= 7 and nonempty:
            B = list(V)
            for i in range(h): B = clip(B, V[i], V[(i+3) % h])   # half-plane left of v_i -> v_{i+3} is away from v_{i+1}, v_{i+2}
            wrong += area2(B) != area2(A)
rec("V2_core", wrong == 0 and d3bad == 0, {"random_polygons": polys, "failures": wrong, "point_tests": d3n, "point_discrepancies": d3bad})
p = (12,16)
rec("V3_heptagon_core_point", gen_pos(HEPT+[p]) and in_core_def(HEPT, p) and two_edge_bounded(HEPT+[p]) and len(hull(HEPT+[p])) == 7,
    {"point": p})

# ---- V4. the two heptagons quoted in the paper, and the lemma's recursion on them
def check_edges(e, D):
    d = lambda a, b: a[0]*b[1]-a[1]*b[0]
    ok = sum(x for x, _ in e) == 0 and sum(y for _, y in e) == 0 and all(d(e[i], e[(i+1) % 7]) == D for i in range(7))
    a = [F(d(e[i-1], e[(i+1) % 7]), D) for i in range(7)]
    ok = ok and min(a) > 0
    for i in range(7):
        ok = ok and a[(i+2) % 7] == a[i]*(1+a[i-1])/((a[i]*a[(i+1) % 7]-1)*(1+a[i-1])+1)
        g = gcd(*e[i]); ok = ok and D % (g*gcd(*e[(i+1) % 7])) == 0 and (a[i]*g).denominator == 1 and a[i]*g < 2*D
    return bool(ok)
E120 = [(6,0),(0,20),(-6,15),(-10,5),(-8,-8),(3,-12),(15,-20)]
E385 = [(55,-6),(0,7),(-55,10),(-99,11),(-350,35),(9,-2),(440,-55)]
rec("V4_quoted_heptagons", check_edges(E120, 120) and check_edges(E385, 385), {"area_constants": [120, 385]})

# ---- V5. the complete search (C), D <= 1200
with tempfile.TemporaryDirectory() as tmp:
    exe = os.path.join(tmp, "hs")
    subprocess.run(["gcc", "-O3", "-o", exe, os.path.join(HERE, "asci_i_v004_heptagon_search.c"), "-lm"], check=True)
    def chunk(lo):
        return subprocess.run([exe, str(lo), str(min(lo+39, 1200))], capture_output=True, text=True, check=True).stdout
    with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        out = "".join(pool.map(chunk, range(1, 1201, 40)))
    prim = sorted(int(x) for x in re.findall(r"PRIM (\d+)", out))
    rec("V5_search_1200", prim == [120, 240, 385, 840], {"index_values": prim})
    exe2 = os.path.join(tmp, "ew")
    subprocess.run(["gcc", "-O3", "-o", exe2, os.path.join(HERE, "asci_i_v004_edge_walk.c")], check=True)
    a = subprocess.run([exe2, "1", "60"], capture_output=True, text=True, check=True).stdout
    b = subprocess.run([exe2, "120", "120"], capture_output=True, text=True, check=True).stdout
    za = [int(x) for x in re.findall(r"solutions=(\d+)", a)]; zb = [int(x) for x in re.findall(r"solutions=(\d+)", b)]
    rec("V6_edge_walk", len(za) == 60 and sum(za) == 0 and zb[0] > 0, {"solutions_D_le_60": sum(za), "solutions_D_120": zb[0]})

# ---- V7. second implementation: unbounded-precision rationals, no pruning, D <= 125
def index_of(e):
    N = 1
    for x, y in e:
        for c in (x, y): N = N*c.denominator//gcd(N, c.denominator)
    E = [(int(x*N), int(y*N)) for x, y in e]; G = 0
    for i, j in itertools.combinations(range(7), 2): G = gcd(G, E[i][0]*E[j][1]-E[i][1]*E[j][0])
    return F(N*N, G)
def shapes(u, g, v, h):
    Dn = u*(v+h)*g*h; A = v*(u+g)*(u*v-g*h); B = Dn-A-u*h*v*(u+g)
    if A == 0: roots = [F(Dn, B)] if B else []
    else:
        d = B*B+4*A*Dn
        if d < 0 or isqrt(d)**2 != d: return
        roots = [F(-B+isqrt(d), 2*A), F(-B-isqrt(d), 2*A)]
    p, q = F(u, g), F(v, h)
    for S in roots:
        T = S*F(v*(u+g), u*(v+h))
        if S <= 1 or T <= 1: continue
        s, t = S-1, T-1
        e = [(F(1),F(0)), (F(0),F(1)), (F(-1),q), (-s,s*q-1), None, (t*p-1,-t), (p,F(-1))]
        e[4] = tuple(-sum(e[i][k] for i in range(7) if i != 4) for k in (0, 1))
        d = lambda a, b: a[0]*b[1]-a[1]*b[0]
        if all(d(e[i], e[(i+1) % 7]) == 1 and d(e[i-1], e[(i+1) % 7]) > 0 for i in range(7)): yield e
best = set()
for D in range(1, 126):
    for g in range(1, D+1):
        if D % g: continue
        for h in range(1, D//g+1):
            if (D//g) % h: continue
            for u in range(1, 2*D):
                for v in range(1, 2*D):
                    for e in shapes(u, g, v, h):
                        I = index_of(e)
                        if I.denominator == 1 and I <= 125: best.add(int(I))
rec("V7_exact_python_125", sorted(best) == [120], {"index_values_up_to_125": sorted(best)})

# ---- V8. total curvature of the heptagon with one interior label: (4-7) pi/2
W = HEPT + [(12,16)]
vals = []
for h in (0.014, 0.011):
    val, av, area = Sector(W).total_curvature(h); vals.append(val/math.pi)
rec("V8_total_curvature", all(abs(v+1.5) < 5e-4 for v in vals), {"over_pi": vals, "predicted": -1.5})

json.dump(R, open(os.path.join(HERE, "asci_i_v004_verification.json"), "w"), indent=1)
print("ALL PASS" if all(v["pass"] for v in R.values()) else "SOME FAIL")
