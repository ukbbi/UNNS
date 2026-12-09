"""Independent verification for ICA-I v002. Shares no code with the research engine.

    python verify.py            full ranges
    python verify.py --quick    reduced ranges
"""
import json, math, os, sys, time
from fractions import Fraction as F

QUICK = "--quick" in sys.argv
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "outputs")
UNITS = ((1, 0), (0, 1), (-1, 0), (0, -1))
RANGE = 150 if QUICK else 400

def mul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def add(a, b): return (a[0]+b[0], a[1]+b[1])
def sub(a, b): return (a[0]-b[0], a[1]-b[1])
def nm(a): return a[0]*a[0]+a[1]*a[1]
def conj(a): return (a[0], -a[1])
def quo(a, b):
    n = nm(b); t = mul(a, conj(b))
    return None if (t[0] % n or t[1] % n) else (t[0]//n, t[1]//n)

PTS = {}
for a in range(-400, 401):
    for b in range(-400, 401):
        n = a*a+b*b
        if 0 < n <= 160000:
            PTS.setdefault(n, []).append((a, b))

def divs(z):
    n = nm(z); out = set()
    for q in range(1, math.isqrt(n)+1):
        if n % q == 0:
            for m in {q, n//q}:
                for d in PTS.get(m, ()):
                    if quo(z, d) is not None: out.add(d)
    return out

def succ(z):
    out = set()
    for N in divs(z):
        if N != (-1, 0):
            t = quo(z, N)
            out.add(mul(t, mul(add(N, (1, 0)), add(N, (1, 0)))))
    return out

def pred(z):
    out = set()
    for d in divs(z):
        if d != (1, 0):
            t = quo(z, mul(d, d))
            if t is not None:
                out.add(mul(t, sub(d, (1, 0))))
    return out

def cyc(x):
    P = pred(x)
    return [(y, z) for y in succ(x) for z in P if y in pred(z)]

def vpi(x):
    n = 0
    while True:
        t = quo(x, (1, 1))
        if t is None: return n
        x, n = t, n+1

results = []
def check(name, ok, detail):
    results.append({"check": name, "status": "PASS" if ok else "FAIL", "detail": detail})
    print("%-4s %-40s %s" % ("PASS" if ok else "FAIL", name, detail), flush=True)

def main():
    t0 = time.time()
    # W01 classification of ratio triples with product 1 (exact, no hypothesis on which label is small)
    B = 40
    labs = [(a-1, b) for n in range(1, B+1) for (a, b) in PTS.get(n, ())]
    labs = [N for N in labs if N not in ((0, 0), (-1, 0))]
    A = [(add(N, (1, 0)), N) for N in labs]
    sols = set()
    for A1, N1 in A:
        for A2, N2 in A:
            p = mul(mul(A1, A1), mul(A2, A2)); q = mul(N1, N2)
            for A3, N3 in A:
                if mul(p, mul(A3, A3)) == mul(q, N3):
                    sols.add(tuple(sorted((N1, N2, N3))))
    want = {((-2, 0), (-2, 0), (1, 0)), ((-1, -1), (-1, 1), (0, -1)), ((-1, -1), (-1, 1), (0, 1))}
    check("W01 ratio triples", sols == want, "labels N with N(N+1)<=%d (norm of N+1): %d multisets" % (B, len(sols)))
    # W02 cycle counts
    bad = []; hist = {}
    for n in range(1, RANGE+1):
        for x in PTS.get(n, ()):
            s = vpi(x); c = len(cyc(x))
            hist[(min(s, 4), c)] = hist.get((min(s, 4), c), 0) + 1
            if c != (3 if s == 0 else 5 if s == 1 else 8 if s < 4 else 9): bad.append(x)
    check("W02 cycle counts 3,5,8,9", not bad, "N(x)<=%d, %d exceptions" % (RANGE, len(bad)))
    # W03 thresholds
    bad = 0
    for n in range(1, RANGE+1):
        for x in PTS.get(n, ()):
            c = len(cyc(x))
            bad += (c >= 5) != (quo(x, (1, 1)) is not None)
            bad += (c >= 8) != (quo(x, (2, 0)) is not None)
            bad += (c == 9) != (quo(x, (4, 0)) is not None)
    check("W03 divisibility by 1+i, 2, 4", bad == 0, "N(x)<=%d" % RANGE)
    # W04 recovering 2x (v<=3) and, for v=0, 4x, -2x and {(1+i)x,(1-i)x}
    bad = 0; cnt = 0
    for n in range(1, RANGE+1):
        for x in PTS.get(n, ()):
            s = vpi(x)
            if s > 3: continue
            cnt += 1
            cs = cyc(x); c = len(cs)
            first = {}
            for y, z in cs: first[y] = first.get(y, 0) + 1
            cand = [y for y, k in first.items() if k == 2]
            if s >= 2: cand = [y for y in cand if len(cyc(y)) == 9]
            bad += cand != [mul((2, 0), x)]
            if s == 0:
                two = mul((2, 0), x)
                zs = {z for y, z in cs if y == two}
                bad += zs != {mul((1, 1), x), mul((1, -1), x)}
                rest = [(y, z) for y, z in cs if y != two]
                bad += rest != [(mul((4, 0), x), mul((-2, 0), x))]
    check("W04 recovery of 2x, 4x, -2x", bad == 0, "%d states with v<=3, N(x)<=%d" % (cnt, RANGE))
    # W05 structure of the cycles by valuation: the nine ordered ratio sequences
    bad = 0
    def rat(x, y):
        n = nm(x); t = mul(y, conj(x)); return (F(t[0], n), F(t[1], n))
    allowed = {(F(2), F(0)), (F(-1, 2), F(0)), (F(4), F(0)), (F(1, 2), F(1, 2)), (F(1, 2), F(-1, 2))}
    for n in range(1, min(RANGE, 120)+1):
        for x in PTS.get(n, ()):
            for y, z in cyc(x):
                for a, b in ((x, y), (y, z), (z, x)):
                    bad += rat(a, b) not in allowed
    check("W05 every cycle edge is one of five ratios", bad == 0, "ratios 2, 4, -1/2, (1+-i)/2")
    # W06 T15, R >= 100: every inequality in exact rational arithmetic
    ok = F(1670) < F(3)**7                                # kappa^7 <= 16.7 R <= (3^7/100) R
    ok &= F(16) <= F(100, 6)                              # 16(R+1+R/30) <= 16.7 R when R/6 >= 16
    c0 = (2 + F(100, 30)) / 99                            # (2+kappa)/(R-1), kappa<=R/30; decreasing in R
    ok &= 6*(1 + c0) <= F(64, 10)                         # K <= 6.4 s
    ok &= 2*F(64, 10)*(F(64, 10) + 1) == F(9472, 100)     # 2K(K+1) <= 94.72 s^2
    ok &= F(9472, 100) < 100                              # < R since s >= 1
    check("W06 T15 exact inequalities", ok, "kappa<=3s, K<=6.4s, 2K(K+1)<=94.72 s^2<R, s=(R/100)^(1/7)")
    # W07 T16, R >= 300, u = R^(1/5) >= u0 = 3.12
    u0 = F(312, 100)
    ok = u0**5 <= 300
    ok &= 8*(F(299, 300))**8 / (1 + 4/u0**3)**4 > 1       # step 1: ratio increasing in R
    ok &= u0**3 >= F(1204, 100)                           # step 2: X0 >= 6(R+1)
    ok &= 1 - F(602, 100)/u0**3 >= F(4, 5)                # step 3: X0 - 3(R+1) >= 0.8 X0
    ok &= 5*(F(301, 300))**2 <= F(504, 100)               # step 4: RHS of (d) <= 5.04 u^2 + 2
    ok &= 2*F(504, 100)**2 <= F(713, 100)**2 and 8 <= F(283, 100)**2
    ok &= u0**4 >= F(713, 100)*u0**2 + F(283, 100) and u0**2 >= F(713, 100)/2   # step 5, increasing beyond u0
    check("W07 T16 exact inequalities", ok, "R>=300: five exact steps (see P07)")
    failed = sum(r["status"] == "FAIL" for r in results)
    rep = {"mode": "quick" if QUICK else "full", "failed": failed, "seconds": round(time.time()-t0, 1), "checks": results}
    with open(os.path.join(OUT, "verify_quick.json" if QUICK else "verify_full.json"), "w") as f:
        json.dump(rep, f, indent=1)
    print("%d checks, %d failed, %.1fs" % (len(results), failed, time.time()-t0))
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
