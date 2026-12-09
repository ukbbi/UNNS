"""Independent verification for ICA-I v001.

Shares no code with the research engine. Gaussian integers are enumerated from
a table of representations as sums of two squares; no factorisation is used.

    python verify.py            full ranges (needed by Theorems T15-T17)
    python verify.py --quick    reduced ranges (smoke test)
"""
import json, math, os, sys, time

QUICK = "--quick" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "outputs")
UNITS = ((1, 0), (0, 1), (-1, 0), (0, -1))

PRED_RANGE = 2500 if QUICK else 10000    # theorem needs N(w) < 10000
SUCC_RANGE = 2500 if QUICK else 90000    # theorem needs N(w) < 90000
FULL_RANGE = 400 if QUICK else 2500      # no symmetry reduction

def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def add(a, b): return (a[0]+b[0], a[1]+b[1])
def sub(a, b): return (a[0]-b[0], a[1]-b[1])
def nm(a): return a[0]*a[0]+a[1]*a[1]
def conj(a): return (a[0], -a[1])
def quo(a, b):
    n = nm(b); t = mul(a, conj(b))
    if t[0] % n or t[1] % n: return None
    return (t[0]//n, t[1]//n)
def pw(a, n):
    r = (1, 0)
    for _ in range(n): r = mul(r, a)
    return r

LIMIT = 100000
REPS = {}
for a in range(-317, 318):
    for b in range(-317, 318):
        if 0 < a*a+b*b <= LIMIT:
            REPS.setdefault(a*a+b*b, []).append((a, b))

_cache = {}
def divs(z):
    """All divisors of z, found by trying every Gaussian integer of dividing norm."""
    assert nm(z) <= LIMIT**2, "outside the range of the representation table"
    if z not in _cache:
        n = nm(z); out = []
        r = math.isqrt(n)
        for q in range(1, r+1):
            if n % q == 0:
                for m in {q, n//q}:
                    if m <= LIMIT:
                        out += [d for d in REPS.get(m, ()) if quo(z, d) is not None]
                    else:
                        # a divisor of large norm is z divided by a small one
                        out += [quo(z, d) for d in REPS.get(n//m, ()) if quo(z, d) is not None]
        _cache[z] = frozenset(out)
        if len(_cache) > 300000: _cache.clear(); return frozenset(out)
        return frozenset(out)
    return _cache[z]

def succ(z, k=2):
    out = set()
    for N in divs(z):
        if N == (-1, 0): continue
        t = quo(z, pw(N, k-1))
        if t is not None: out.add(mul(t, pw(add(N, (1, 0)), k)))
    return out

def pred(z, k=2):
    out = set()
    for d in divs(z):
        if d == (1, 0): continue
        t = quo(z, pw(d, k))
        if t is not None: out.add(mul(t, pw(sub(d, (1, 0)), k-1)))
    return out

def common_pred(w):
    """Predecessors common to conj(e)(w+e)^2. Uses d^2 | unit*m^2 iff d | m."""
    S = None
    for e in UNITS:
        m = add(w, e); v = mul(conj(e), mul(m, m))
        P = set()
        for d in divs(m):
            if d != (1, 0):
                t = quo(v, mul(d, d))
                P.add(mul(t, sub(d, (1, 0))))
        S = P if S is None else S & P
    return S

def common_succ(w):
    S = None
    for e in UNITS:
        P = succ(mul(e, sub(w, e)))
        S = P if S is None else S & P
    return S

def points(M):
    for n in range(1, M+1):
        for z in REPS.get(n, ()):
            yield z

results = []
def check(name, ok, detail):
    results.append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})
    print("%-4s %-34s %s" % ("PASS" if ok else "FAIL", name, detail), flush=True)

def main():
    t0 = time.time()
    # V1 admissibility: z(N+1)^2/N is Gaussian exactly when N | z
    ok = True
    for z in points(40):
        for N in points(60):
            if N == (-1, 0): continue
            A = quo(mul(z, pw(add(N, (1, 0)), 2)), N) is not None
            ok &= A == (quo(z, N) is not None)
    check("V01 admissibility", ok, "N(z)<=40, N(N)<=60")
    # V2 examples
    st = lambda z, N: mul(quo(z, N), pw(add(N, (1, 0)), 2))
    ex = [((1,0),(0,1),(2,0)), ((2,0),(-1,1),(1,1)), ((1,1),(1,1),(3,4)),
          ((1,1),(-1,-1),(1,0)), ((3,4),(2,1),(10,20)), ((2,0),(1,1),(7,1))]
    check("V02 baseline examples", all(st(a, N) == b for a, N, b in ex),
          "(3+4i) nest (2+i) = 10+20i")
    # V3 degree formulas against direct enumeration
    def expo(z):
        n = 0
        for d in divs(z): n += 1
        return n
    ok = True
    for z in points(300):
        sq = sum(1 for d in divs(z) if quo(z, mul(d, d)) is not None)
        two = quo(z, (2, 0)) is not None
        ok &= len(succ(z)) == expo(z) - 2
        ok &= len(pred(z)) == sq - 1 - (1 if two else 0)
        ok &= (len(succ(z)) == 2) == (nm(z) == 1)
        ok &= (len(pred(z)) == 3) == (sq == 4)
    check("V03 degree formulas k=2", ok, "N(z)<=300")
    # V4 universal accessibility witnesses for every k
    ok = True
    for k in range(2, 21):
        z = (1, 0)
        for N in [(0, -1)]*(k-1) + [(-1, 1)]*k:
            t = quo(z, pw(N, k-1)); ok &= t is not None
            z = mul(t, pw(add(N, (1, 0)), k))
        ok &= z == (0, 1)
    check("V04 unit history 1->i", ok, "k=2..20, length 2k-1")
    # V5 no closed history of length 1 or 2
    ok = not any(z in succ(z) or any(z in succ(a) for a in succ(z)) for z in points(400))
    ok &= (1, 0) in succ((1, 1)) and (1, 1) in succ((2, 0)) and (2, 0) in succ((1, 0))
    check("V05 shortest recurrence = 3", ok, "N(z)<=400")
    # V13 finite case of the two-cycle argument: |a| < 6
    squares = {mul(y, y) for y in points(4000)} | {(0, 0)}
    hits = []
    for a in list(points(35)) + [(0, 0)]:
        a2 = mul(a, a)
        p = add(sub(a2, mul((3, 0), a)), (1, 0))
        q = add(add(a2, a), (1, 0))
        if mul(p, q) in squares: hits.append(a)
    check("V13 two-cycle finite case", hits == [(0, 0)], "only a=0 gives a square (no admissible labels)")
    # V6 unit neighbourhoods used to normalise an automorphism
    ok = True
    for u in UNITS:
        two = mul((2, 0), u)
        ok &= succ(u) == {two, mul((4, 0), u)}
        ok &= [x for x in succ(two) if nm(x) == 1] == [(-u[0], -u[1])]
        ok &= len(succ(two)) == 10 and len(succ(mul((4, 0), u))) == 18
    check("V06 unit normalisation", ok, "all four units")
    # V7 unique common predecessor of w and iw
    ok = all(pred(w) & pred(mul((0, 1), w)) == {mul((1, 1), w)} for w in points(2000))
    check("V07 (1+i)w uniqueness", ok, "N(w)<=2000")
    # V8 base case certificate
    with open(os.path.join(OUT, "rigidity_base_certificate.json")) as f:
        cert = [tuple(z) for z in json.load(f)["order"]]
    fixed = set(UNITS); ok = True
    sig = lambda z: (len(succ(z)), len(pred(z)))
    for z in cert:
        C = None
        for a in succ(z) & fixed: C = pred(a) if C is None else C & pred(a)
        for b in pred(z) & fixed: C = succ(b) if C is None else C & succ(b)
        ok &= C is not None and [c for c in C if sig(c) == sig(z) and (c == z or c not in fixed)] == [z]
        fixed.add(z)
    for w in REPS[5]:
        ok &= w in fixed and all(mul(e, mul(w, w)) in fixed for e in UNITS)
    check("V08 norm-5 certificate", ok, "%d forced vertices" % len(cert))
    # V9/V10 uniqueness theorems, one representative per symmetry class
    for label, fn, target, M in (("V09 common predecessor", common_pred, lambda w: w, PRED_RANGE),
                                 ("V10 common successor", common_succ, lambda w: mul(w, w), SUCC_RANGE)):
        bad, n = [], 0
        for w in points(M-1):
            if nm(w) > 1 and w[0] > 0 and 0 <= w[1] <= w[0]:
                n += 1
                if fn(w) != {target(w)}: bad.append(w)
        check(label, not bad, "N(w)<%d, %d representatives, %d exceptions" % (M, n, len(bad)))
    ok = all(common_pred(w) == {w} and common_succ(w) == {mul(w, w)}
             for w in points(FULL_RANGE) if nm(w) > 1)
    check("V11 uniqueness, unreduced", ok, "all non-units N(w)<=%d" % FULL_RANGE)
    # V12 the numerical inequalities used beyond the exhaustive ranges
    ok = True
    R = 100.0
    kap = (16.7*R) ** (1/7); K = 2*kap*(R+1+kap)/(R-1)
    ok &= kap**7 >= 16*(R+1+kap) - 1e-9 and 2*K*(K+1) < R
    R = 300.0
    ok &= ((R-1)**2/(R**1.6*(0.5+2*R**-0.6)))**4 > 2*R**1.6
    ok &= 0.5*R**1.6 >= 6*(R+1)
    ok &= math.sqrt(0.5*R**1.6) > 2*(R+1)**2/(0.5*R**1.6-3*(R+1)) + 2
    check("V12 threshold inequalities", ok, "R0=100, R1=300")

    failed = sum(r["status"] == "FAIL" for r in results)
    rep = {"mode": "quick" if QUICK else "full", "failed": failed,
           "seconds": round(time.time()-t0, 1), "checks": results}
    name = "verify_quick.json" if QUICK else "verify_full.json"
    with open(os.path.join(OUT, name), "w") as f: json.dump(rep, f, indent=1)
    print("%d checks, %d failed, %.1fs" % (len(results), failed, time.time()-t0))
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
