"""Independent verification for ICA-I v003. Shares no code with the research engine.

Arithmetic (Gaussian integers as integer pairs) is used only to produce the graph and the
ground truth; every reconstruction formula below reads the graph through S (successors) and
P (predecessors) alone.

    python verify.py            full ranges
    python verify.py --quick    reduced ranges
"""
import hashlib, json, math, os, sys, time
from collections import Counter
from fractions import Fraction as F

QUICK = "--quick" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs")
NMAX = 150 if QUICK else 1000
UNITS = ((1, 0), (0, 1), (-1, 0), (0, -1))
PI = (1, 1)

def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def add(a, b): return (a[0]+b[0], a[1]+b[1])
def sub(a, b): return (a[0]-b[0], a[1]-b[1])
def nm(a): return a[0]*a[0]+a[1]*a[1]
def conj(a): return (a[0], -a[1])
def quo(a, b):
    n = nm(b); t = mul(a, conj(b))
    return None if (t[0] % n or t[1] % n) else (t[0]//n, t[1]//n)

# ---- own factorisation and divisors ------------------------------------------------
_fac = {}
def _rat(n):
    f, d = {}, 2
    while d*d <= n:
        while n % d == 0: f[d] = f.get(d, 0)+1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0)+1
    return f
def _prime_above(p):
    for a in range(1, math.isqrt(p)+1):
        b2 = p-a*a; b = math.isqrt(b2)
        if b*b == b2: return (a, b)
def factor(z):
    if z in _fac: return _fac[z]
    res = {}; w = z
    for p in _rat(nm(z)):
        if p == 2: cands = [PI]
        elif p % 4 == 3: cands = [(p, 0)]
        else:
            a, b = _prime_above(p); cands = [(a, b), (a, -b)]
        for q in cands:
            while True:
                t = quo(w, q)
                if t is None: break
                w = t; res[q] = res.get(q, 0)+1
    _fac[z] = res
    return res
_div = {}
def divs(z):
    if z in _div: return _div[z]
    ds = [(1, 0)]
    for q, e in factor(z).items():
        pw = [(1, 0)]
        for _ in range(e): pw.append(mul(pw[-1], q))
        ds = [mul(d, p) for d in ds for p in pw]
    r = frozenset(mul(u, d) for u in UNITS for d in ds)
    _div[z] = r
    return r
_S, _P = {}, {}
def S(z):
    if z not in _S:
        out = set()
        for N in divs(z):
            if N != (-1, 0):
                out.add(mul(quo(z, N), mul(add(N, (1, 0)), add(N, (1, 0)))))
        _S[z] = frozenset(out)
    return _S[z]
def P(z):
    if z not in _P:
        out = set()
        for d in divs(z):
            if d != (1, 0):
                t = quo(z, mul(d, d))
                if t is not None: out.add(mul(t, sub(d, (1, 0))))
        _P[z] = frozenset(out)
    return _P[z]
def edge(a, b):
    """a -> b, decided from the divisors of the smaller-norm endpoint."""
    return (b in S(a)) if nm(a) <= nm(b) else (a in P(b))
def vpi(x):
    return factor(x).get(PI, 0)

# ---- relational formulas, written afresh: graph lookups only ------------------------
def cyc(x):
    Px = P(x)
    return [(y, z) for y in S(x) for z in Px if edge(y, z)]
_c = {}
def cnt(x):
    if x not in _c: _c[x] = len(cyc(x))
    return _c[x]
def E3(a, b):
    return edge(a, b) and any(edge(b, t) for t in P(a))
def F4r(x):
    k = Counter(y for y, _ in cyc(x))
    return {y for y, m in k.items() if m == 1 and cnt(y) == 9}
def F2r(x):
    w4 = F4r(x)
    return {y for y in S(x) if E3(x, y) and any(E3(y, w) for w in w4)}
_p2 = {}
def pre2r(x):
    if x not in _p2: _p2[x] = {y for y in P(x) if x in F2r(y)}
    return _p2[x]
def Fm2r(x):
    return {z for w in F4r(x) for z in P(x) if edge(w, z)}
def Fnegr(x):
    return {u for t in Fm2r(x) for u in pre2r(t)}
def Pr(x):
    return {y for w in F2r(x) for y in P(x) if edge(w, y)}
def Jr(x):
    tw = {y2 for z in Pr(x) for y2 in Pr(z)} - F2r(x)
    return {u for t in tw for u in pre2r(t)}
def geq(x, k):
    m, odd = divmod(k, 2)
    layer = {x}
    for _ in range(m):
        layer = {y for u in layer for y in pre2r(u)}
        if not layer: return False
    return any(cnt(y) >= 5 for y in layer) if odd else True
def valr(x):
    n = 0
    while geq(x, n+1): n += 1
    return n
def cmpv(x, y):
    while True:
        hx, hy = pre2r(x), pre2r(y)
        if not hx or not hy: break
        assert len(hx) == 1 and len(hy) == 1
        x, y = next(iter(hx)), next(iter(hy))
    cl = lambda z: 0 if cnt(z) < 5 else 1 if cnt(z) < 8 else 2
    a, b = cl(x), cl(y)
    return (a > b)-(a < b)

results = []
def check(name, ok, detail):
    results.append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})
    print("%-4s %-40s %s" % ("PASS" if ok else "FAIL", name, detail), flush=True)

def reps(M):
    pts = []
    for a in range(1, math.isqrt(M)+1):
        for b in range(0, a+1):
            if 0 < a*a+b*b <= M: pts.append((a, b))
    return sorted(pts, key=lambda z: (nm(z), z))
def allpts(M):
    r = math.isqrt(M)
    return [(a, b) for a in range(-r, r+1) for b in range(-r, r+1) if 0 < a*a+b*b <= M]

def main():
    t0 = time.time()
    # X01 classification of 3-cycles
    labs = [(a-1, b) for a, b in allpts(40)]
    labs = [N for N in labs if N not in ((0, 0), (-1, 0))]
    A = [(add(N, (1, 0)), N) for N in labs]
    sols = set()
    for A1, N1 in A:
        for A2, N2 in A:
            p = mul(mul(A1, A1), mul(A2, A2)); q = mul(N1, N2)
            for A3, N3 in A:
                if mul(p, mul(A3, A3)) == mul(q, N3): sols.add(tuple(sorted((N1, N2, N3))))
    want = {((-2, 0), (-2, 0), (1, 0)), ((-1, -1), (-1, 1), (0, -1)), ((-1, -1), (-1, 1), (0, 1))}
    check("X01 T23 classification", sols == want, "norm of N+1 at most 40, exact")
    # X02 baseline: cycle counts and thresholds
    R = reps(NMAX); bad = 0
    for x in R:
        s = vpi(x); c = cnt(x)
        bad += c != (3 if s == 0 else 5 if s == 1 else 8 if s < 4 else 9)
    full = allpts(NMAX); orbit_ok = all(cnt(x) == cnt(mul((0, 1), x)) == cnt(conj(x)) for x in allpts(min(NMAX, 120)))
    check("X02 baseline cycle counts", bad == 0 and orbit_ok,
          "%d states of norm <= %d (%d orbit representatives), D4-invariance checked unreduced to 120" % (len(full), NMAX, len(R)))
    # X03 formulas T29-T35
    bad = Counter()
    for x in R:
        for name, got, want in (
                ("F4", F4r(x), {mul(x, (4, 0))}), ("F2", F2r(x), {mul(x, (2, 0))}),
                ("Fneg2", Fm2r(x), {mul(x, (-2, 0))}), ("Fneg", Fnegr(x), {mul(x, (-1, 0))}),
                ("Ppair", Pr(x), {mul(x, (1, 1)), mul(x, (1, -1))}),
                ("J", Jr(x), {mul(x, (0, 1)), mul(x, (0, -1))})):
            if got != want: bad[name] += 1
        if {x} | Fnegr(x) | Jr(x) != {mul(u, x) for u in UNITS}: bad["assoc"] += 1
        if valr(x) != vpi(x): bad["V"] += 1
    check("X03 T29-T35 relational formulas", not bad, "orbit representatives, norm <= %d, exceptions %s" % (NMAX, dict(bad)))
    # X04 stress with large valuations
    cores = [(1, 0), (2, 1), (3, 0), (1, 2), (4, 1)]
    top = 9 if QUICK else 14
    bad = 0; tested = 0
    for a in cores:
        for n in range(0, top+1, 1 if not QUICK else 3):
            x = a
            for _ in range(n): x = mul(x, PI)
            tested += 1
            bad += F4r(x) != {mul(x, (4, 0))} or F2r(x) != {mul(x, (2, 0))} or valr(x) != n
    check("X04 valuation stress", bad == 0, "%d states pi^n a, valuations up to %d" % (tested, top))
    # X05 correction audit: ambiguity of the v002 filtered rule
    amb = {}
    for n in range(0, 10):
        x = (1, 0)
        for _ in range(n): x = mul(x, PI)
        k = Counter(y for y, _ in cyc(x))
        cand = [y for y, m in k.items() if m == 2 and cnt(y) == 9]
        amb[n] = len(cand)
    ok = amb[0] == 0 and amb[1] == 0 and all(amb[n] == 1 for n in (2, 3, 4)) and amb[5] == 3 and all(amb[n] == 4 for n in (6, 7, 8, 9))
    check("X05 filtered-rule ambiguity (v002 T26)", ok, "states with second-vertex multiplicity 2 and c=9, by valuation: %s" % amb)
    # X06 dyadic components: cores preserved (T36) and the coordinate law in (u, n) (T37)
    bad = 0; checked = 0
    def coords(x):
        n = 0
        while quo(x, PI) is not None: x = quo(x, PI); n += 1
        a = max(mul(u, x) for u in UNITS)
        y = a
        for _ in range(n): y = mul(y, PI)
        k = [mul(u, y) for u in UNITS].index(x0) if False else None
        return a, n
    def coords_full(x0):
        a, n = coords(x0)
        y = a
        for _ in range(n): y = mul(y, PI)
        return a, n, [mul(u, y) for u in UNITS].index(x0)
    LAW = (((2, 0), 1, 3, 2), ((4, 0), 1, 2, 4), ((-1, 0), 2, 3, -2), ((1, 1), 2, 1, -1), ((1, -1), 2, 0, -1))
    for x in allpts(min(NMAX, 600)):
        a, n, k = coords_full(x)
        for y in S(x):
            if not E3(x, y): continue
            checked += 1
            b_, m, k2 = coords_full(y)
            if b_ != a: bad += 1; continue
            hit = [(dk, dn) for r_, sc, dk, dn in LAW if mul(y, (sc, 0)) == mul(x, r_)]
            if len(hit) != 1 or hit[0] != ((k2 - k) % 4, m - n): bad += 1
    check("X06 T36 cores preserved, T37 coordinate law", bad == 0, "%d triangular edges, norm <= %d" % (checked, min(NMAX, 600)))
    # degrees in the triangular subgraph by level
    cls = {}
    for x in allpts(min(NMAX, 600)):
        _, n = coords(x)
        o = sum(1 for y in S(x) if E3(x, y))
        i = sum(1 for y in P(x) if E3(y, x))
        cls.setdefault(min(n, 4), set()).add((o, i))
    exp = {0: {(2, 3)}, 1: {(4, 3)}, 2: {(5, 4)}, 3: {(5, 4)}, 4: {(5, 5)}}
    check("X07 triangular degrees by level", cls == exp, "levels 0,1,2-3,>=4: %s" % {k: sorted(v) for k, v in sorted(cls.items())})
    # X08 automorphisms of the abstract component (level-preserving), independent search
    from itertools import permutations
    L = 8
    model = [((-1) % 4, 2, 0), (2, 4, 0), ((-1) % 4, -2, 2), (1, -1, 1), (0, -1, 1)]
    edges = set()
    for n in range(L):
        for k in range(4):
            for dk, dn, nmin in model:
                if n >= nmin and 0 <= n+dn < L: edges.add(((k, n), ((k+dk) % 4, n+dn)))
    count = 0
    def rec(n, psi):
        nonlocal count
        if n == L: count += 1; return
        for p in permutations(range(4)):
            psi[n] = p
            if all(((psi[a[1]][a[0]], a[1]), (psi[b[1]][b[0]], b[1])) in edges
                   for a, b in edges if a[1] in psi and b[1] in psi):
                rec(n+1, psi)
            del psi[n]
    rec(0, {})
    check("X08 C04 level-preserving automorphisms of the component", count == 8, "levels 0..%d: %d" % (L-1, count))
    # X09 valuation comparison by deterministic descent
    pool = []
    for a in ((1, 0), (2, 1), (3, 0), (1, 2)):
        for n in range(0, 7 if QUICK else 11):
            x = a
            for _ in range(n): x = mul(x, PI)
            pool.append((x, n))
    bad = 0
    for x, m in pool:
        for y, n in pool:
            bad += cmpv(x, y) != ((m > n)-(m < n))
    check("X09 T44 comparison via descent", bad == 0, "%d ordered pairs" % (len(pool)**2))
    # X10 inherited releases untouched
    ok = True; nfiles = 0
    for rel in ("ICA-I_v001", "ICA-I_v002"):
        base = os.path.join(HERE, "..", "..", rel)
        if not os.path.exists(os.path.join(base, "CHECKSUMS.sha256")): base = os.path.join(HERE, "..", "..", "..", rel)
        for line in open(os.path.join(base, "CHECKSUMS.sha256")):
            h, f = line.split(None, 1); f = f.strip()
            p = os.path.join(base, f)
            ok &= os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == h; nfiles += 1
    check("X10 v001 and v002 checksums", ok, "%d files" % nfiles)
    failed = sum(r["status"] == "FAIL" for r in results)
    rep = {"mode": "quick" if QUICK else "full", "failed": failed, "seconds": round(time.time()-t0, 1), "checks": results}
    with open(os.path.join(OUT, "verify_quick.json" if QUICK else "verify_full.json"), "w") as f: json.dump(rep, f, indent=1)
    print("%d checks, %d failed, %.1fs" % (len(results), failed, time.time()-t0))
    return 1 if failed else 0

def n_small(a): return True

if __name__ == "__main__":
    sys.exit(main())
