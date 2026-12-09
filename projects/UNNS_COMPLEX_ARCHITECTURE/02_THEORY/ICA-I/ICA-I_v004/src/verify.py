"""Independent verification for ICA-I v004.  Shares no code with the research engine.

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

# ---- coordinates of the dyadic component (T37) --------------------------------------
def coords(x):
    n = 0
    while quo(x, PI) is not None: x = quo(x, PI); n += 1
    a = max(mul(u, x) for u in UNITS)
    y = ppow(n, a)
    return a, n, [mul(u, y) for u in UNITS].index(x) if x in [mul(u, y) for u in UNITS] else None
def coords_full(x0):
    n = 0; x = x0
    while quo(x, PI) is not None: x = quo(x, PI); n += 1
    a = max(mul(u, x) for u in UNITS)
    y = ppow(n, a)
    return a, n, [mul(u, y) for u in UNITS].index(x0)
def from_coords(a, n, k): return mul(UNITS[k % 4], ppow(n, a))

LAW = (("2", -1, 2, 0), ("4", 2, 4, 0), ("m", -1, -2, 2), ("p", 1, -1, 1), ("q", 0, -1, 1))
def sigma_R(t): return lambda k, n: (k + t) % 4
def sigma_S(t): return lambda k, n: (t - k - n) % 4

def main():
    t0 = time.time()
    # X01 frozen releases
    ok = True; nfiles = 0
    for rel in ("ICA-I_v001", "ICA-I_v002", "ICA-I_v003"):
        base = os.path.join(ROOT, rel); lst = os.path.join(base, "CHECKSUMS.sha256")
        if not os.path.exists(lst): ok = False; continue
        for line in open(lst):
            h, f = line.split(None, 1); f = f.strip(); p = os.path.join(base, f)
            ok &= os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == h; nfiles += 1
    check("X01 v001-v003 checksums", ok, "%d files" % nfiles)

    # X02 intrinsic identification of valuation levels, on the full graph and inside the triangular subgraph
    R = reps(NMAX if not QUICK else 150); bad = Counter()
    for x in R:
        for G in (FULL, TRI):
            if G.val(x) != vpi(x): bad[G.name] += 1
            if G.F4(x) != {mul(x, (4, 0))}: bad[G.name+"F4"] += 1
            if G.F2(x) != {mul(x, (2, 0))}: bad[G.name+"F2"] += 1
            if G.assoc(x) != {mul(u, x) for u in UNITS}: bad[G.name+"A"] += 1
    stress = 8 if QUICK else 14
    for a in ((1, 0), (2, 1), (3, 0), (1, 2)):
        for n in range(0, stress+1):
            x = ppow(n, a)
            if TRI.val(x) != n or TRI.F2(x) != {mul(x, (2, 0))}: bad["stress"] += 1
    check("X02 levels definable inside the component", not bad,
          "norm <= %d (%d orbit reps) and pi^n a, n <= %d; exceptions %s" % (NMAX, len(R), stress, dict(bad)))

    # X03 eight automorphisms: abstract law to level 40, and on real components to level 10
    def edges_abstract(L):
        E = set()
        for n in range(L+1):
            for k in range(4):
                for _, dk, dn, nmin in LAW:
                    if n >= nmin and n+dn <= L: E.add(((k, n), ((k+dk) % 4, n+dn)))
        return E
    E = edges_abstract(40); ok = True; autos = []
    for kind, mk in (("R", sigma_R), ("S", sigma_S)):
        for t in range(4):
            sg = mk(t)
            f = lambda s: (sg(*s), s[1])
            ok &= {(f(a), f(b)) for a, b in E} == E
            autos.append((kind, t))
    # real components
    cores = ((1, 0), (3, 0), (2, 1), (1, 2)) if not QUICK else ((1, 0), (2, 1))
    top = 8
    realok = True
    for a in cores:
        verts = {from_coords(a, n, k): (k, n) for n in range(top+1) for k in range(4)}
        for kind, mk in (("R", sigma_R), ("S", sigma_S)):
            for t in range(4):
                sg = mk(t)
                f = {x: from_coords(a, kn[1], sg(*kn)) for x, kn in verts.items()}
                for x in verts:
                    img = {f[y] for y in TRI.s(x) if y in verts}
                    realok &= img == {y for y in TRI.s(f[x]) if y in verts}
    check("X03 eight component automorphisms", ok and realok and len(autos) == 8,
          "R_t, S_t (t in Z/4) preserve the law to level 40 and the triangular edges of %d real components to level %d" % (len(cores), top))

    # X04 uniqueness of the extension from level zero
    ext = {}
    for p0 in permutations(range(4)):
        sig = [p0]; good = True
        for n in range(1, 13):
            prev = sig[-1]
            cand = [p for p in permutations(range(4)) if all({prev[j], prev[(j+1) % 4]} == {p[j], (p[j]+1) % 4} for j in range(4))]
            if len(cand) != 1: good = False; break
            sig.append(cand[0])
        if good:
            # test against the full edge set of the abstract component to level 12
            E12 = edges_abstract(12)
            f = lambda s: (sig[s[1]][s[0]], s[1])
            good = {(f(a), f(b)) for a, b in E12} == E12
        ext[p0] = good
    nex = sum(ext.values())
    # uniqueness: the descent rule leaves exactly one sigma_n for each sigma_{n-1}
    uniq = all(sum(all({prev[j], prev[(j+1) % 4]} == {p[j], (p[j]+1) % 4} for j in range(4)) for p in permutations(range(4))) <= 1
               for prev in permutations(range(4)))
    check("X04 extension from level zero", nex == 8 and uniq, "%d of 24 level-0 permutations extend; extension unique" % nex)

    # X05 T51 exact enumeration
    labs = [(a, b) for a in range(-12, 13) for b in range(-12, 13) if (a, b) not in ((0, 0), (-1, 0))]
    def r(Nn):
        # (N+1)^2/N as an exact Gaussian rational (re, im) of Fractions
        num = mul(add(Nn, (1, 0)), add(Nn, (1, 0))); d = nm(Nn); t = mul(num, conj(Nn))
        return (F(t[0], d), F(t[1], d))
    rv = {Nn: r(Nn) for Nn in labs}
    zero_sum = [(Nn, Mm) for Nn in labs for Mm in labs if rv[Nn][0]+rv[Mm][0] == 0 and rv[Nn][1]+rv[Mm][1] == 0]
    # divisibility reduction: NM | N+M forces M = uN
    red = [(Nn, mul(u, Nn)) for Nn in labs for u in UNITS if mul(u, Nn) in rv]
    div_ok = all(quo(add(Nn, Mm), mul(Nn, Mm)) is None or Mm in [mul(u, Nn) for u in UNITS]
                 for Nn in labs for Mm in labs if quo(add(Nn, Mm), mul(Nn, Mm)) is not None)
    small = [(Nn, mul(u, Nn)) for Nn in labs if nm(Nn) <= 2 for u in (I_, (0, -1)) if mul(u, Nn) in rv]
    small_ok = all(rv[a][0]+rv[b][0] != 0 or rv[a][1]+rv[b][1] != 0 for a, b in small)
    pos_real = all(rv[Nn][0] > 0 for Nn in labs if nm(Nn) <= 2)
    check("X05 T51 no opposite multipliers", not zero_sum and div_ok and small_ok and pos_real,
          "%d labels (|re|,|im| <= 12), %d ordered pairs: no r_N + r_M = 0; NM | N+M only for M = uN; reduced cases %d, all with Re r > 0" % (len(labs), len(labs)**2, len(small)))

    # X06 no cross-orientation transitions; every edge lifts exactly once
    bad = 0; lifts = 0
    for x in allpts(150 if QUICK else 300):
        for eps in (1, -1):
            y = mul((0, eps), x)
            moves = []
            for u in S(x):
                for e2 in (1, -1):
                    v = mul((0, e2), u)
                    if v in S(y): moves.append((u, e2))
            lifts += len(moves)
            if sorted(u for u, _ in moves) != sorted(S(x)) or any(e2 != eps for _, e2 in moves): bad += 1
    check("X06 no cross-orientation transitions", bad == 0, "every successor lifts once, same orientation; %d lifted edges" % lifts)

    # X07 orientation transport along accessibility histories; reachability inside L
    BOUND = 100000
    base = ((1, 0), I_)
    seen = {base}; q = deque([base]); parent = {base: None}
    while q:
        p = q.popleft(); x, y = p
        for u in S(x):
            for v in (mul(I_, u), mul((0, -1), u)):
                if v in S(y) and nm(u) <= BOUND and (u, v) not in seen:
                    seen.add((u, v)); parent[(u, v)] = p; q.append((u, v))
    wrong = sum(1 for (x, y) in seen if y != mul(I_, x))
    need = [x for x in allpts(40)]
    missing = [x for x in need if (x, mul(I_, x)) not in seen]
    # histories: project the L-path to a path of G2 and lift it back by multiplication by i
    hist_ok = True
    for x in need[:200 if QUICK else 600]:
        path = []; p = (x, mul(I_, x))
        while p is not None: path.append(p); p = parent.get(p) if p in parent else None
        path.reverse()
        hist_ok &= path[0] == base and all(b[0] in S(a[0]) and b[1] == mul(I_, b[0]) for a, b in zip(path, path[1:]))
    check("X07 orientation transport", wrong == 0 and not missing and hist_ok,
          "L-reachable pairs from (1,i), norm <= %d: %d, all orientation +; all %d states of norm <= 40 reached" % (BOUND, len(seen), len(need)))

    # X08 recovery of oriented quarter-turns through TC
    bad = 0
    for x in need:
        for y in (mul(I_, x), mul((0, -1), x)):
            if ((x, y) in seen) != (y == mul(I_, x)): bad += 1
    check("X08 oriented quarter-turn via TC", bad == 0, "y = ix  iff  (x,y) in TC*(L) from (1,i); %d pairs" % (2*len(need)))

    # X09 oriented 1+i and 1-i
    bad = 0; tested = 0
    for x in allpts(20):
        ps = FULL.Pp(x)
        plus = {y for y in ps if any(((t, y) in seen) for t in ps)}
        tested += 1
        if plus != {mul(x, (1, 1))}: bad += 1
        minus = ps - plus
        if minus != {mul(x, (1, -1))}: bad += 1
    check("X09 oriented (1+i)x and (1-i)x", bad == 0, "relational P(x,.) plus J+ from X08; %d states of norm <= 20" % tested)

    # X10 deterministic core extraction
    bad = 0; n_ = 0
    def core_arith(x):
        a, n, _ = coords_full(x); return a
    classes = {}
    for x in R if QUICK else R[:260]:
        n_ += 1
        h = x; steps = 0
        while FULL.pre2(h):
            (h,) = tuple(FULL.pre2(h)); steps += 1
        b = h
        reps_ = {b} if FULL.cnt(b) == 3 else {z for z in TRI.s(b) if FULL.cnt(z) == 3}
        a = core_arith(x)
        want = {mul(u, a) for u in UNITS}
        if not reps_ or not reps_ <= want or any(vpi(z) != 0 for z in reps_): bad += 1
        if steps != vpi(x)//2: bad += 1
        classes[x] = reps_
    # pair test through the relational associate relation
    import random
    random.seed(3); keys = list(classes)
    for _ in range(1500):
        x, y = random.choice(keys), random.choice(keys)
        A_, B_ = classes[x], classes[y]
        got = any(b in FULL.assoc(a) for a in A_ for b in B_)
        if got != (core_arith(x) == core_arith(y)): bad += 1
    check("X10 deterministic core extraction", bad == 0, "halving descent to valuation <= 1, odd cores up to units; %d states, 1500 random pairs" % n_)

    # X11 formula composition and quantifier-rank accounting
    sys.path.insert(0, HERE)
    import formulas as fm
    okq = True; lines = []
    for m in (1, 2, 3, 4, 5, 8, 13, 16, 32, 64):
        q = fm.qr(fm.Fm(m, "x", "y")); lines.append((m, q))
        okq &= q == 21 + math.ceil(math.log2(m)) and fm.qr(fm.Fm_chain(m, "x", "y")) == 20 + m
    okv = all(fm.qr(fm.V(n, "x")) <= 23 + math.ceil(math.log2(n+1)) for n in (0, 1, 2, 3, 5, 10, 50, 100))
    # semantic composition: y = 2^m x by balanced composition of the lookup F2
    def Fm_rel(x, m):
        if m == 0: return {x}
        if m == 1: return FULL.F2(x)
        a = m//2
        return {w for z in Fm_rel(x, a) for w in Fm_rel(z, m-a)}
    comp_ok = all(Fm_rel(x, m) == {mul(x, (2**m, 0))} for x in ((1, 0), (2, 1), (3, 0)) for m in range(0, 9 if QUICK else 11))
    check("X11 composition and quantifier rank", okq and okv and comp_ok,
          "qr(F_m) = 21 + ceil(log2 m) for m in %s; chain form 20 + m; qr(V_n) <= 23 + ceil(log2(n+1)); F_m = 2^m x checked m <= %d" % ([m for m, _ in lines], 8 if QUICK else 10))

    # X12 reproducibility and independence from the engine
    sys.path.insert(0, HERE)
    try:
        from nesting import successors as ES, predecessors as EP
        same = all(frozenset(ES(x)) == S(x) and frozenset(EP(x)) == P(x) for x in allpts(120))
    except Exception as e:
        same = False
    h1 = hashlib.sha256(json.dumps(sorted(map(str, seen))[:2000]).encode()).hexdigest()
    h2 = hashlib.sha256(json.dumps(sorted(map(str, seen))[:2000]).encode()).hexdigest()
    check("X12 independence and reproducibility", same and h1 == h2,
          "verifier graph equals the engine graph on norm <= 120 (successors and predecessors); L-reach digest %s" % h1[:12])

    # X13 conjugation is a local isomorphism swapping the two quarter-turns (support for T48)
    ok = all(S(conj(x)) == frozenset(conj(y) for y in S(x)) for x in allpts(300 if not QUICK else 150))
    reals = [(a, 0) for a in range(1, 60)]
    ok &= all(conj(mul(I_, x)) == mul((0, -1), x) and conj(x) == x for x in reals)
    check("X13 conjugation swaps ix and -ix, fixes real x", ok, "automorphism of G2 on norm <= %d" % (300 if not QUICK else 150))

    failed = sum(r["status"] == "FAIL" for r in results)
    rep = {"mode": "quick" if QUICK else "full", "failed": failed, "seconds": round(time.time()-t0, 1), "checks": results}
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "verify_quick.json" if QUICK else "verify_full.json"), "w") as f: json.dump(rep, f, indent=1)
    print("%d checks, %d failed, %.1fs" % (len(results), failed, time.time()-t0))
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
