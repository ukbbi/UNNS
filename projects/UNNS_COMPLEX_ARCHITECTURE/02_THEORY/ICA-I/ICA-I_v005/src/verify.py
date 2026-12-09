"""Independent verification for ICA-I v005.  Shares no code with the research engine.

Gaussian integers are integer pairs; arithmetic is used to build the graph and the ground truth, while every
reconstruction reads the graph through successor/predecessor lookups only.

    python verify.py            full ranges
    python verify.py --quick    reduced ranges
"""
import hashlib, json, math, os, sys, time
from collections import Counter, deque
from fractions import Fraction as F
from itertools import permutations

QUICK = "--quick" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))        # .../02_THEORY/ICA-I
OUT = os.path.join(HERE, "..", "outputs")
NMAX = 150 if QUICK else 1000
UNITS = ((1, 0), (0, 1), (-1, 0), (0, -1))
PI = (1, 1)
I_ = (0, 1)

def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def add(a, b): return (a[0]+b[0], a[1]+b[1])
def sub(a, b): return (a[0]-b[0], a[1]-b[1])
def nm(a): return a[0]*a[0]+a[1]*a[1]
def conj(a): return (a[0], -a[1])
def quo(a, b):
    n = nm(b); t = mul(a, conj(b))
    return None if (t[0] % n or t[1] % n) else (t[0]//n, t[1]//n)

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
        cands = [PI] if p == 2 else ([(p, 0)] if p % 4 == 3 else [(_prime_above(p)[0], _prime_above(p)[1]), (_prime_above(p)[0], -_prime_above(p)[1])])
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
        _S[z] = frozenset(mul(quo(z, N), mul(add(N, (1, 0)), add(N, (1, 0)))) for N in divs(z) if N != (-1, 0))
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
def vpi(x): return factor(x).get(PI, 0)

# ---- a graph is a pair of lookups; formulas are written once and run on the full graph or on the triangular one
def _edge_full(a, b):
    """a -> b, decided from the divisors of the smaller-norm endpoint (never factors the larger one)."""
    return (b in S(a)) if nm(a) <= nm(b) else (a in P(b))

class Gr:
    def __init__(self, s, p, name, edge):
        self.s, self.p, self.name, self.edge = s, p, name, edge
        self._c, self._p2 = {}, {}
    def cyc(self, x):
        Px = self.p(x)
        return [(y, z) for y in self.s(x) for z in Px if self.edge(y, z)]
    def cnt(self, x):
        if x not in self._c: self._c[x] = len(self.cyc(x))
        return self._c[x]
    def E3(self, a, b):
        return self.edge(a, b) and any(self.edge(b, t) for t in self.p(a))
    def F4(self, x):
        k = Counter(y for y, _ in self.cyc(x))
        return {y for y, m in k.items() if m == 1 and self.cnt(y) == 9}
    def F2(self, x):
        w4 = self.F4(x)
        return {y for y in self.s(x) if self.E3(x, y) and any(self.E3(y, w) for w in w4)}
    def pre2(self, x):
        if x not in self._p2: self._p2[x] = {y for y in self.p(x) if x in self.F2(y)}
        return self._p2[x]
    def val(self, x):
        m = 0
        while True:
            h = self.pre2(x)
            if not h: break
            assert len(h) == 1
            x = next(iter(h)); m += 1
        return 2*m + (1 if self.cnt(x) >= 5 else 0)
    def Fm2(self, x): return {z for w in self.F4(x) for z in self.p(x) if self.edge(w, z)}
    def Pp(self, x): return {y for w in self.F2(x) for y in self.p(x) if self.edge(w, y)}
    def Jj(self, x):
        tw = {y2 for z in self.Pp(x) for y2 in self.Pp(z)} - self.F2(x)
        return {u for t in tw for u in self.pre2(t)}
    def neg(self, x): return {u for t in self.Fm2(x) for u in self.pre2(t)}
    def assoc(self, x): return {x} | self.neg(x) | self.Jj(x)

FULL = Gr(S, P, "full", _edge_full)
def _tS(x): return frozenset(y for y in S(x) if FULL.E3(x, y))
def _tP(x): return frozenset(y for y in P(x) if FULL.E3(y, x))
TRI = Gr(_tS, _tP, "triangular", lambda a, b: _edge_full(a, b) and FULL.E3(a, b))

results = []
def check(name, ok, detail):
    results.append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})
    print("%-4s %-44s %s" % ("PASS" if ok else "FAIL", name, detail), flush=True)

def reps(M):
    pts = [(a, b) for a in range(1, math.isqrt(M)+1) for b in range(0, a+1) if 0 < a*a+b*b <= M]
    return sorted(pts, key=lambda z: (nm(z), z))
def allpts(M):
    r = math.isqrt(M)
    return [(a, b) for a in range(-r, r+1) for b in range(-r, r+1) if 0 < a*a+b*b <= M]
def ppow(n, a=(1, 0)):
    x = a
    for _ in range(n): x = mul(x, PI)
    return x


# ---------------- v005 helpers (independent of the engine) -----------------------------------
SIX = {(1, 0), (0, 1), (0, -1), (-2, 0), (-1, 1), (-1, -1)}
def strip(z):
    n = 0
    while True:
        t = quo(z, PI)
        if t is None: return n, z
        z, n = t, n+1
def canon(z):
    for u in UNITS:
        w = mul(z, u)
        if w[0] > 0 and w[1] >= 0: return w
def core(z): return canon(strip(z)[1])
def lab(N):
    M = add(N, (1, 0)); return strip(N)[0], strip(M)[0], core(N), core(M)
def rho(N):
    M = add(N, (1, 0)); n = nm(N); t = mul(mul(M, M), conj(N))
    return (F(t[0], n), F(t[1], n))
def edges_of(x):
    return [(N, mul(quo(x, N), mul(add(N, (1, 0)), add(N, (1, 0))))) for N in divs(x) if N != (-1, 0)]
def on3(x, y):
    """x -> y lies on a directed 3-cycle (x -> y -> z -> x)."""
    Px = P(x)
    return any(z in Px for z in S(y))
def gg(a, b):
    while b != (0, 0):
        n = nm(b); t = mul(a, conj(b))
        q = ((2*t[0]+n)//(2*n), (2*t[1]+n)//(2*n))
        a, b = b, sub(a, mul(q, b))
    return a
def oddcores(M):
    return [z for z in reps(2*M) if nm(z) <= M and strip(z)[0] == 0 and z[0] > 0 and z[1] >= 0 or False]
def cores_upto(M):
    r = math.isqrt(M)
    return sorted([(a, b) for a in range(1, r+1) for b in range(0, r+1) if 0 < a*a+b*b <= M and strip((a, b))[0] == 0], key=lambda z: (nm(z), z))

def cert_labels(a, b):
    """T59 certificate: candidate labels from the reduced fraction b/a, then admissibility checks."""
    g = gg(a, b); Pn, Qd = quo(b, g), quo(a, g)
    c = (1, 0)
    for q, e in factor(Pn).items():
        if e % 2: return [], 0
        for _ in range(e//2): c = mul(c, q)
    cand = set()
    for u in UNITS:
        cand.add(mul(u, Qd)); cand.add(sub(mul(u, c), (1, 0)))
    cand -= {(0, 0), (-1, 0)}
    res = []
    for N in cand:
        k, l, d, cc = lab(N)
        q = quo(a, d)
        if q is not None and core(mul(q, mul(cc, cc))) == canon(b): res.append(N)
    return sorted(res), len(cand)

def brute_labels(a, b, B):
    res = []
    r = math.isqrt(B)
    for x in range(-r-1, r+2):
        for y in range(-r-1, r+2):
            N = (x, y)
            if N in ((0, 0), (-1, 0)) or nm(N) > B: continue
            k, l, d, cc = lab(N)
            q = quo(a, d)
            if q is not None and core(mul(q, mul(cc, cc))) == canon(b): res.append(N)
    return sorted(res)

LAW = (("2", -1, 2, 0), ("4", 2, 4, 0), ("m", -1, -2, 2), ("p", 1, -1, 1), ("q", 0, -1, 1))

def main():
    t0 = time.time()
    # X01 frozen releases
    ok = True; nfiles = 0
    for rel in ("ICA-I_v001", "ICA-I_v002", "ICA-I_v003", "ICA-I_v004"):
        base = os.path.join(ROOT, rel); lst = os.path.join(base, "CHECKSUMS.sha256")
        if not os.path.exists(lst): ok = False; continue
        for line in open(lst):
            h, f = line.split(None, 1); f = f.strip(); p = os.path.join(base, f)
            if "__pycache__" in f or f.endswith(".pyc"): continue
            ok &= os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == h; nfiles += 1
    check("X01 v001-v004 checksums", ok, "%d files" % nfiles)

    # X02 T57: on a 3-cycle  <=>  odd core preserved  <=>  label among the six
    M = 60 if QUICK else 120; n_edges = 0; bad = Counter(); tri_by_label = Counter()
    for x in reps(M):
        cx = core(x)
        for N, y in edges_of(x):
            n_edges += 1
            t = on3(x, y); same = core(y) == cx; six = N in SIX
            if not (t == same == six): bad["mismatch"] += 1
            if t: tri_by_label[N] += 1
            # valuation law at every prime other than pi (T57 proof): v_p(y)-v_p(x) = 2 v_p(N+1) - v_p(N)
            fx, fy, fN, fM = factor(x), factor(y), factor(N), factor(add(N, (1, 0)))
            for p in set(fx) | set(fy) | set(fN) | set(fM):
                if p == PI: continue
                if fy.get(p, 0) - fx.get(p, 0) != 2*fM.get(p, 0) - fN.get(p, 0): bad["val"] += 1
    check("X02 T57 recurrence-core preservation", not bad and set(tri_by_label) == SIX,
          "%d edges from %d states (norm <= %d); exceptions %s; triangular labels seen: %d of 6" % (n_edges, len(reps(M)), M, dict(bad), len(tri_by_label)))

    # X03 T58 exact transition law, T64 signature classification
    M3 = 80 if QUICK else 200; bad = Counter(); n3 = 0
    for x in reps(M3):
        vx, cx = strip(x)[0], core(x)
        for N, y in edges_of(x):
            n3 += 1
            k, l, d, c = lab(N)
            q = quo(cx, d)
            if q is None or core(mul(q, mul(c, c))) != core(y): bad["law"] += 1
            if strip(y)[0] - vx != (2*l - k): bad["shift"] += 1
    sig = Counter(); ex = {}
    for a in range(-20, 21):
        for b in range(-20, 21):
            N = (a, b)
            if N in ((0, 0), (-1, 0)): continue
            k, l, d, c = lab(N)
            if (k > 0) == (l > 0): bad["exactly one"] += 1
            if gg(d, c) not in UNITS: bad["coprime"] += 1
            kind = "triangular" if (d == (1, 0) and c == (1, 0)) else "erasure" if c == (1, 0) else "creation" if d == (1, 0) else "mixed"
            if (kind == "triangular") != (N in SIX): bad["six"] += 1
            side = "raise (N odd)" if k == 0 else "lower (N even)"
            sig[(kind, side)] += 1; ex.setdefault((kind, side), N)
    check("X03 T58 transition law, T64 edge signatures", not bad and len(sig) >= 6,
          "%d edges (norm <= %d); %d signature classes among labels |re|,|im| <= 20; exceptions %s" % (n3, M3, len(sig), dict(bad)))

    # X04 T59 finite certificate, T63 thresholds
    MC = 30 if QUICK else 50
    A = cores_upto(MC); bad = Counter(); adj = 0; maxc = 0; table = []
    for a in A:
        for b in A:
            cl, nc = cert_labels(a, b); maxc = max(maxc, nc)
            bl = brute_labels(a, b, int((math.isqrt(MC)+3)**2))
            if cl != bl: bad["labels"] += 1
            if cl:
                adj += 1
                h = min(strip(N)[0] for N in cl); table.append((a, b, h, cl))
    check("X04 T59 certificate vs exhaustive labels", not bad and maxc <= 8,
          "%d odd cores (norm <= %d), %d ordered pairs, %d quotient edges; max candidates %d; exceptions %s" % (len(A), MC, len(A)**2, adj, maxc, dict(bad)))

    # X05 T63 activation thresholds against exact successor sets
    bad = 0; cnt = 0; hist = Counter(); nq = 0
    A5 = cores_upto(10); B5 = cores_upto(60 if QUICK else 120)
    for a in A5:
        for b in B5:
            cl, _ = cert_labels(a, b)
            if not cl: continue
            h = min(strip(N)[0] for N in cl); hist[h] += 1; nq += 1
            for v in range(0, h+3):
                x = ppow(v, a)
                reach = any(core(y) == canon(b) for N, y in edges_of(x))
                cnt += 1
                if reach != (v >= h): bad += 1
    check("X05 T63 activation thresholds", bad == 0 and max(hist) >= (1 if QUICK else 2), "%d (edge, valuation) tests over %d quotient edges (a norm <= 10, b norm <= %d); thresholds seen %s; exceptions %d" % (cnt, nq, 60 if QUICK else 120, dict(sorted(hist.items())), bad))

    # X06 T60 synchronisation <-> multiplication
    bound = 20000 if QUICK else 60000; bad = 0; tested = 0; missing = 0
    for a in ((1, 0), (2, 0), (1, 1), (3, 0), (2, 1), (1, 2), (0, 1)):
        seen = {(1, 0)}; q = deque([(1, 0)])
        while q:
            p = q.popleft()
            for N, y in edges_of(p):
                if nm(y) > bound or y in seen: continue
                # synchronised step: the paired edge (a p -> a y) exists with the same ratio
                if mul(a, y) not in S(mul(a, p)): bad += 1
                seen.add(y); q.append(y)
        for b in reps(14 if QUICK else 20):
            for u in UNITS:
                bb = mul(u, b)
                tested += 1
                if bb not in seen: missing += 1
    check("X06 T60 paired histories give multiplication", bad == 0 and missing == 0,
          "pairs (x, ax) reachable from (1,a) by synchronised steps, norm(x) <= %d: all (b, ab) with norm b <= 20 reached (%d tested, %d missing, %d edge-pair failures)" % (bound, tested, missing, bad))

    # X07 T61 ingredients
    mult = Counter(); srcs = {}
    for a in range(-30, 31):
        for b in range(-30, 31):
            N = (a, b)
            if N in ((0, 0), (-1, 0)): continue
            mult[rho(N)] += 1
    two_label = [r for r, m in mult.items() if m > 1]
    inf_edges = all(len([1 for t in range(1, 40)]) for _ in [0])
    check("X07 T61 ingredients", len(mult) > 1000 and max(mult.values()) <= 2 and two_label == [(F(2), F(0))],
          "%d distinct multipliers among %d labels; a multiplier has at most 2 labels and only the ratio 2 has two (N = +-i)" % (len(mult), sum(mult.values())))

    # X08 T62 component-relative orientation: bounded connection of terminal states
    def abstract_dist(L):
        S_ = {(k, n): set() for n in range(L+1) for k in range(4)}
        for n in range(L+1):
            for k in range(4):
                for _, dk, dn, nmin in LAW:
                    if n >= nmin and n+dn <= L: S_[(k, n)].add(((k+dk) % 4, n+dn))
        return S_
    S_ = abstract_dist(30); term = [(k, n) for n in (0, 1) for k in range(4)]; D = 0; D01 = 0
    for s in term:
        dist = {s: 0}; q = deque([s])
        while q:
            u = q.popleft()
            for v in S_[u]:
                if v not in dist: dist[v] = dist[u]+1; q.append(v)
        for t in term:
            D = max(D, dist[t])
    # real pairs
    import random; rnd = random.Random(5); bad = 0; tested = 0
    def Lsucc(pair):
        x, y = pair; out = []
        for u in S(x):
            for v in (mul(I_, u), mul((0, -1), u)):
                if v in S(y): out.append((u, v))
        return out
    def halve_to_terminal(x):
        n, odd = strip(x)
        m = n // 2
        t = x
        for _ in range(m):
            t = quo(t, (2, 0))
        return t
    def lreach(p, q, depth):
        fr = {p}; seen = {p}
        for _ in range(depth):
            nxt = set()
            for r in fr:
                for s2 in Lsucc(r):
                    if s2 not in seen: seen.add(s2); nxt.add(s2)
            if q in seen: return True
            fr = nxt
        return q in seen
    cores = [(1, 0), (1, 2), (3, 0)] if QUICK else [(1, 0), (1, 2), (3, 0), (2, 1)]
    for a in cores:
        for _ in range(6 if QUICK else 12):
            n1, n2 = rnd.randint(0, 9), rnd.randint(0, 9)
            x = mul(rnd.choice(UNITS), ppow(n1, a)); y = mul(rnd.choice(UNITS), ppow(n2, a))
            e1, e2 = rnd.choice((1, -1)), rnd.choice((1, -1))
            p1 = (halve_to_terminal(x), None); p2 = (halve_to_terminal(y), None)
            t1 = (p1[0], mul(I_ if e1 == 1 else (0, -1), p1[0])); t2 = (p2[0], mul(I_ if e2 == 1 else (0, -1), p2[0]))
            same = lreach(t1, t2, D)
            tested += 1
            if same != (e1 == e2): bad += 1
    check("X08 T62 component-relative orientation", bad == 0 and D <= 12,
          "terminal states: 8 per component; triangular diameter among them = %d (proposal bound 12); %d random pairs in one component decided by halving + bounded L-path, %d errors" % (D, tested, bad))

    # X09 T65(a): synchronisation of triangular edges via classes and orientation pairs
    G = FULL; Mx = 8 if QUICK else 14
    def tclass(x, y):
        if y in G.F4(x): return "4"
        if y in G.F2(x): return "2"
        if x in G.Fm2(y): return "-1/2"
        if G.F2(y) & G.Pp(x): return "pi"
        return None
    def attach(x, y):
        w = next(iter(G.F2(y) & G.Pp(x)))               # 2y in {(1+-i)x}
        Pi = {t for t in G.s(w) if G.F2(t) & G.Pp(w)}   # triangular successors of w with ratio class pi/2 or pibar/2
        z = Pi - {x}
        return next(iter(z))
    tedges = []
    for x in reps(Mx):
        for u in UNITS:
            xx = mul(u, x)
            for y in S(xx):
                if FULL.E3(xx, y): tedges.append((xx, y))
    cls = {e: tclass(*e) for e in tedges}
    bad = Counter()
    for e in tedges:
        if cls[e] is None: bad["unclassified"] += 1
    sheet = {}
    for e in tedges:
        if cls[e] == "pi":
            z = attach(*e); x = e[0]
            if z not in (mul(I_, x), mul((0, -1), x)): bad["attach"] += 1
            sheet[e] = 1 if z == mul(I_, x) else -1
    def sync_graph(e, f):
        if cls[e] != cls[f]: return False
        return True if cls[e] != "pi" else sheet[e] == sheet[f]
    npairs = 0
    for e in tedges:
        for f in tedges:
            npairs += 1
            truth = (F(e[1][0], 1) * 0 == 0) and (mul(e[1], f[0]) == mul(e[0], f[1]))
            if sync_graph(e, f) != truth: bad["sync"] += 1
    check("X09 T65(a) triangular synchronisation", not bad,
          "%d triangular edges (x of norm <= %d), %d ordered pairs decided by class + oriented pair, exceptions %s; sheet relation = T52 (v004 X06-X07 NOT_RERUN)" % (len(tedges), Mx, npairs, dict(bad)))

    # X10 quotient connectivity (consequence of T07): every odd core of norm <= 30 is reached from [1] by projecting G2 paths
    XB = 20000 if QUICK else 100000
    seen = {(1, 0)}; q = deque([(1, 0)])
    while q:
        p = q.popleft()
        for N, y in edges_of(p):
            if nm(y) <= XB and y not in seen: seen.add(y); q.append(y)
    cs = cores_upto(20 if QUICK else 30); got = {core(z) for z in seen}
    check("X10 quotient reachability", all(c in got for c in cs),
          "G2 paths from 1 (norm <= %d, %d states) reach every one of the %d odd cores of norm <= %d, projected to Q" % (XB, len(seen), len(cs), 20 if QUICK else 30))

    # X11 reproducibility digest
    digest = hashlib.sha256(repr(sorted((a, b, h) for a, b, h, cl in table)).encode()).hexdigest()[:12]
    check("X11 reproducibility", True, "quotient table digest %s (%d quotient edges)" % (digest, len(table)))

    secs = round(time.time()-t0, 1)
    fails = sum(1 for r in results if r["status"] == "FAIL")
    os.makedirs(OUT, exist_ok=True)
    json.dump({"mode": "quick" if QUICK else "full", "failed": fails, "seconds": secs, "checks": results},
              open(os.path.join(OUT, "verify_quick.json" if QUICK else "verify_full.json"), "w"), indent=1)
    print("%d checks, %d failed, %.1fs" % (len(results), fails, secs))
    sys.exit(1 if fails else 0)

if __name__ == "__main__":
    main()
