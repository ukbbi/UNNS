#!/usr/bin/env python3
"""CURV-I v001 -- independent exact verification of the reciprocal / transport laws.

Everything is computed from first principles (explicit label sets, exact Fractions),
never from the closed-form expressions being tested.
"""
import json, math, sys, random, itertools
from fractions import Fraction as Fr
from math import gcd

from functools import lru_cache
@lru_cache(None)
def divisors(n):
    ds = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            ds.append(i)
            if i != n // i:
                ds.append(n // i)
        i += 1
    return sorted(ds)

_tau_cache = {}
def tau(n):
    if n not in _tau_cache:
        t, m, p = 1, n, 2
        while p * p <= m:
            e = 0
            while m % p == 0:
                m //= p; e += 1
            t *= e + 1
            p += 1
        if m > 1: t *= 2
        _tau_cache[n] = t
    return _tau_cache[n]

def vp(n, p):
    e = 0
    while n % p == 0:
        n //= p; e += 1
    return e

def rq(a, b):          # quadratic multiplier of rational label a/b (lowest terms) as Fraction
    return Fr((a + b) ** 2, a * b)

def T(x, a, b=1):      # T_{a/b}(x), or None if not integral
    num = x * (a + b) ** 2
    return num // (a * b) if num % (a * b) == 0 else None

results = {}
def record(name, ok, detail=""):
    results[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name + ("  -- " + detail if detail else ""))

# ---------------------------------------------------------------- A. reciprocity of multipliers
okA1 = okA2 = okA3 = True
for k in range(2, 9):
    for N in range(1, 201):
        rk  = Fr((N + 1) ** k, N ** (k - 1))
        rk_ = Fr((1 + Fr(1, N)) ** k) / (Fr(1, N) ** (k - 1))      # r_k(1/N) computed directly
        okA1 &= (rk_ == N ** (k - 2) * rk)
        # sqrt(r_k(N) r_k(1/N)) = (sqrtN + 1/sqrtN)^k   <=> square: r r' = ((N+1)^2/N)^k
        okA2 &= (rk * rk_ == Fr((N + 1) ** 2, N) ** k)
        # F_k(t) = k log(2cosh(t/2)) - (k-2)t/2
        t = math.log(N)
        lhs = math.log(float(rk))
        rhs = k * math.log(2 * math.cosh(t / 2)) - (k - 2) * t / 2
        okA3 &= abs(lhs - rhs) < 1e-9
record("A1 r_k(1/N)=N^(k-2) r_k(N)  [k=2..8,N<=200]", okA1)
record("A2 symmetric kernel sqrt(r_k(N)r_k(1/N))=(sqrtN+1/sqrtN)^k", okA2)
record("A3 F_k(t)=k log(2cosh(t/2)) - (k-2)t/2", okA3)
# uniqueness of k=2 as symmetric degree
record("A4 r_k(1/N)=r_k(N) for all N only when k=2", all(
    any(Fr((1+Fr(1,N))**k) / (Fr(1,N)**(k-1)) != Fr((N+1)**k, N**(k-1)) for N in range(2, 6)) for k in range(3, 9)))
# r(t)=2+2cosh t, minimum 4 at N=1
record("A5 r_2(e^t)=2+2cosh t, min 4 at N=1", all(abs((math.exp(t)+1)**2/math.exp(t) - (2+2*math.cosh(t))) < 1e-9 for t in [i/10 for i in range(-30, 31)]))
# reciprocal-only collisions of r_2 on positive rationals
rats = sorted({Fr(a, b) for a in range(1, 41) for b in range(1, 41)})
byr = {}
for q in rats:
    byr.setdefault(q + 2 + 1 / q, []).append(q)
record("A6 r_2(N)=r_2(M) iff N=M or NM=1 (rationals a,b<=40)",
       all(len(v) == 1 or (len(v) == 2 and v[0] * v[1] == 1) for v in byr.values()))
# state inversion conjugation I T_N I = T_N^{-1}
record("A7 I o T_N o I = T_N^{-1} (multiplier inverse)", all(1 / (Fr(1, x) * Fr((N+1)**2, N)) == x * Fr(N, (N+1)**2) for x in range(1, 50) for N in range(1, 30)))

# ---------------------------------------------------------------- B. rational-label direction count
from functools import lru_cache
@lru_cache(None)
def rational_labels(x):
    """coprime pairs (a,b), ab | x, modulo swap -> list of canonical (a,b) with a<=b"""
    out = set()
    for d in divisors(x):
        for a in divisors(d):
            b = d // a
            if gcd(a, b) == 1:
                out.add((min(a, b), max(a, b)))
    return sorted(out)

okB1 = okB2 = okB3 = True
for x in range(1, 501):
    labs = rational_labels(x)
    ys = [T(x, a, b) for a, b in labs]
    okB1 &= (len(labs) == (tau(x * x) + 1) // 2) and ((tau(x * x) + 1) % 2 == 0)
    okB2 &= all(y is not None for y in ys) and len(set(ys)) == len(ys)       # distinct labels -> distinct states
    # integer-label subset
    okB3 &= (len([1 for d in divisors(x)]) == tau(x))
record("B1 D_Q(x)=(tau(x^2)+1)/2, integer-valued  [x=1..500]", okB1)
record("B2 reciprocal classes give distinct outgoing states, all integral [x=1..500]", okB2)
sf = {}
for s, ps in [(1, [2]), (2, [2, 3]), (3, [2, 3, 5]), (4, [2, 3, 5, 7])]:
    x = math.prod(ps)
    sf[s] = (tau(x), len(rational_labels(x)))
record("B3 squarefree: D_Z=2^s, D_Q=(3^s+1)/2", all(sf[s] == (2 ** s, (3 ** s + 1) // 2) for s in sf), str(sf))
tabB = {x: (tau(x), len(rational_labels(x))) for x in (4, 6, 12, 30, 210)}
record("B4 dimension table {4:(3,3),6:(4,5),12:(6,8),30:(8,14),210:(16,41)}", tabB == {4:(3,3),6:(4,5),12:(6,8),30:(8,14),210:(16,41)}, str(tabB))
record("B5 T_{2/3}(6)=T_{3/2}(6)=25", T(6, 2, 3) == 25 == T(6, 3, 2))

# ---------------------------------------------------------------- C. reciprocal transport defect
@lru_cache(None)
def fibre_int(x): return frozenset(divisors(x))
def P_int(S, y): return {d for d in S if y % d == 0}

okC1 = okC2 = True; nC = 0
for x in range(1, 3001):
    for N in divisors(x):
        y = x * (N + 1) ** 2 // N
        Ex = fibre_int(x)
        back = P_int(P_int(Ex, y), x)                 # P_{y->x} P_{x->y}
        rank = len(Ex - back)                          # I - PP is the projector onto the lost labels
        okC1 &= (rank == tau(x) - tau(gcd(x, y)))
        okC2 &= (gcd(x, y) == x // N and rank == tau(x) - tau(x // N))
        nC += 1
record("C1 rank R(x,y)=tau(x)-tau(gcd(x,y))  [%d edges]" % nC, okC1)
record("C2 elementary law rank=tau(x)-tau(x/N), gcd(x,y)=x/N", okC2)
tabC = {}
for (x, y) in [(2, 8), (2, 9), (8, 50)]:
    tabC[(x, y)] = len(fibre_int(x) - P_int(P_int(fibre_int(x), y), x))
record("C3 table 2->8->2:0, 2->9->2:1, 8->50->8:2", tabC == {(2,8):0,(2,9):1,(8,50):2}, str(tabC))

# rational fibre: classes (a,b) with ab | state ; transport keeps label iff ab | y
@lru_cache(None)
def fibre_rat(x): return frozenset(rational_labels(x))
def P_rat(S, y): return {(a, b) for (a, b) in S if y % (a * b) == 0}
okC4 = True; nC4 = 0
for x in range(1, 401):
    for (a, b) in rational_labels(x):
        y = T(x, a, b); q = x // (a * b)
        Ex = fibre_rat(x)
        back = P_rat(P_rat(Ex, y), x)
        okC4 &= (gcd(x, y) == q) and (len(Ex - back) == (tau(x * x) - tau(q * q)) // 2)
        nC4 += 1
record("C4 rational defect (tau(x^2)-tau(q^2))/2, gcd(x,y)=q [%d edges]" % nC4, okC4)

# ---------------------------------------------------------------- D. path persistent core
def neighbours_int(x): return [(N, x * (N + 1) ** 2 // N) for N in divisors(x)]
random.seed(20261219)
okD1 = okD2 = True; nD = 0
for _ in range(1500):
    x = random.randint(1, 60); path = [x]
    for __ in range(random.randint(1, 3)):
        nb = neighbours_int(path[-1])
        path.append(random.choice(nb)[1])
    S = fibre_int(path[0])
    for i in range(len(path) - 1):
        S = P_int(S, path[i + 1])
    g = path[0]
    for v in path[1:]: g = gcd(g, v)
    okD1 &= (len(S) == tau(g)) and S == set(divisors(g))
    nD += 1
    # rational path
    x = path[0]; rp = [x]
    for __ in range(random.randint(1, 2)):
        labs = rational_labels(rp[-1]); a, b = random.choice(labs); rp.append(T(rp[-1], a, b))
    S = fibre_rat(rp[0])
    for i in range(len(rp) - 1):
        S = P_rat(S, rp[i + 1])
    g = rp[0]
    for v in rp[1:]: g = gcd(g, v)
    okD2 &= (len(S) == (tau(g * g) + 1) // 2)
record("D1 rank P_gamma = tau(gcd of path) [%d random integer paths]" % nD, okD1)
record("D2 rational: rank P_gamma = (tau(g^2)+1)/2 [%d random paths]" % nD, okD2)

# ---------------------------------------------------------------- E. integer commuting squares and flatness
def Kdata(x, N, M):
    yN = x * (N + 1) ** 2 // N; yM = x * (M + 1) ** 2 // M
    if yN % M or yM % N: return None
    z = yN * (M + 1) ** 2 // M
    assert z == yM * (N + 1) ** 2 // N
    gNM = gcd(gcd(x, yN), z); gMN = gcd(gcd(x, yM), z)
    # explicit operators as label sets
    S1 = P_int(P_int(fibre_int(x), yN), z); S2 = P_int(P_int(fibre_int(x), yM), z)
    rank = len(S1 ^ S2)
    return gNM, gMN, rank, z

stats = {"ordered_all": 0, "ordered_distinct": 0, "unordered_distinct": 0,
         "nonflat_ordered_all": 0, "nonflat_ordered_distinct": 0, "nonflat_unordered_distinct": 0}
viol = []; okE_rank = True; x_independent = True
crit_by_pair = {}
for x in range(1, 1001):
    ds = divisors(x)
    for N in ds:
        for M in ds:
            d = Kdata(x, N, M)
            if d is None: continue
            gNM, gMN, rank, z = d
            okE_rank &= (rank == tau(gNM) + tau(gMN) - 2 * tau(gcd(gNM, gMN)))
            flat_pred = gcd(N + 1, M) == 1 and gcd(M + 1, N) == 1
            flat_true = (rank == 0)
            if flat_pred != flat_true: viol.append((x, N, M))
            crit_by_pair.setdefault((N, M), set()).add(flat_true)
            stats["ordered_all"] += 1; stats["nonflat_ordered_all"] += (not flat_true)
            if N != M:
                stats["ordered_distinct"] += 1; stats["nonflat_ordered_distinct"] += (not flat_true)
                if N < M:
                    stats["unordered_distinct"] += 1; stats["nonflat_unordered_distinct"] += (not flat_true)
x_independent = all(len(v) == 1 for v in crit_by_pair.values())
record("E1 rank K = tau(g_NM)+tau(g_MN)-2 tau(gcd)  [x<=1000]", okE_rank)
record("E2 Flatness criterion gcd(N+1,M)=gcd(M+1,N)=1 <=> K=0, violations=%d" % len(viol), len(viol) == 0, str(stats))
record("E3 flatness depends only on (N,M), not on x", x_independent)
# worked example
ex = Kdata(6, 2, 3)
record("E4 example 6->27/32->144: g_23=3, g_32=2, rank 2", ex is not None and ex[0] == 3 and ex[1] == 2 and ex[2] == 2 and ex[3] == 144, str(ex))
S1 = P_int(P_int(fibre_int(6), 27), 144); S2 = P_int(P_int(fibre_int(6), 32), 144)
record("E5 retained directions (2,3):{1,3}  (3,2):{1,2}", S1 == {1, 3} and S2 == {1, 2}, "%s %s" % (sorted(S1), sorted(S2)))
# record the counts
print("   counts (x<=1000):", stats)

# ---------------------------------------------------------------- F. rational flatness
violR = []; nR = 0; nR_nonflat = 0; okR_rank = True
for x in range(1, 121):
    labs = rational_labels(x)
    for (a, b) in labs:
        for (c, d) in labs:
            yN = T(x, a, b); yM = T(x, c, d)
            if yN is None or yM is None: continue
            if yN % (c * d) or yM % (a * b): continue
            z = yN * (c + d) ** 2 // (c * d)
            assert z == yM * (a + b) ** 2 // (a * b)
            S1 = P_rat(P_rat(fibre_rat(x), yN), z); S2 = P_rat(P_rat(fibre_rat(x), yM), z)
            rank = len(S1 ^ S2)
            g1 = gcd(gcd(x, yN), z); g2 = gcd(gcd(x, yM), z)
            okR_rank &= (rank == (tau(g1*g1) + tau(g2*g2) - 2 * tau(gcd(g1, g2) ** 2)) // 2)
            pred = gcd(a + b, c * d) == 1 and gcd(c + d, a * b) == 1
            nR += 1; nR_nonflat += (rank != 0)
            if pred != (rank == 0): violR.append((x, (a, b), (c, d), rank))
record("F1 rational K rank = (tau(g1^2)+tau(g2^2)-2tau(gcd^2))/2", okR_rank)
record("F2 rational flatness criterion, violations=%d of %d squares (%d non-flat) [x<=120]" % (len(violR), nR, nR_nonflat), len(violR) == 0, str(violR[:5]))
# reciprocal-exchange invariance of criterion
inv = True
for a in range(1, 11):
    for b in range(1, 11):
        for c in range(1, 11):
            for d in range(1, 11):
                if gcd(a, b) == gcd(c, d) == 1:
                    p = lambda a, b, c, d: gcd(a+b, c*d) == 1 and gcd(c+d, a*b) == 1
                    inv &= (p(a, b, c, d) == p(b, a, c, d) == p(a, b, d, c))
record("F3 criterion invariant under (a,b)<->(b,a) and (c,d)<->(d,c)", inv)

# ---------------------------------------------------------------- G. degree-k diamond (admissibility N^(k-1) | state)
def fib_k(x, k): return {N for N in range(1, x + 1) if x % (N ** (k - 1)) == 0}
def Tk(x, N, k): return x * (N + 1) ** k // N ** (k - 1)
okG = True; tabG = {}
for k in range(2, 9):
    s = 2 ** (k - 1)
    L1 = Tk(s, 1, k); R1 = Tk(s, 2, k); z1 = Tk(L1, 2, k); z2 = Tk(R1, 1, k)
    okG &= (L1 == 2 ** (2 * k - 1) and R1 == 3 ** k and z1 == z2 == 6 ** k)
    def run(path):
        S = fib_k(path[0], k)
        for v in path[1:]: S = {N for N in S if v % (N ** (k - 1)) == 0}
        return S
    SL = run([s, L1, z1]); SR = run([s, R1, z2])
    okG &= (2 in SL and 2 not in SR and len(SL ^ SR) == 1)
    tabG[k] = (sorted(SL), sorted(SR))
record("G1 degree-k diamond 2^(k-1) -> 2^(2k-1), 3^k -> 6^k; defect rank 1 for k=2..8 (rule N^(k-1)|state)", okG)
# with the *all-divisor* rule the rank would be k-1 for k>2: record as a caveat
def divrank(k):
    s = 2 ** (k - 1); L1 = Tk(s, 1, k); z = 6 ** k; R1 = 3 ** k
    g1 = gcd(gcd(s, L1), z); g2 = gcd(gcd(s, R1), z)
    return tau(g1) + tau(g2) - 2 * tau(gcd(g1, g2))
record("G2 caveat: with all-divisor admissibility the diamond rank is k-1", all(divrank(k) == k - 1 for k in range(2, 9)), str({k: divrank(k) for k in range(2, 9)}))

# ---------------------------------------------------------------- H. Forman-Ricci bound
X = 3000
indeg = {}
for u in range(1, X + 1):
    for N in divisors(u):
        y = u * (N + 1) ** 2 // N
        if y <= X: indeg.setdefault(y, []).append(u)
okH1 = True
for y in range(1, X + 1):
    brute = len(indeg.get(y, []))
    law = sum(1 for q in range(2, int(y ** .5) + 2) if q * q <= y and y % (q * q) == 0)
    okH1 &= (brute == law)
record("H1 in-degree = #{q>=2 : q^2 | y}  [y<=%d]" % X, okH1)
deg = lambda x: tau(x) + sum(1 for q in range(2, int(x ** .5) + 2) if q * q <= x and x % (q * q) == 0)
maxF = -10 ** 9; nedge = 0; okH2 = True
for u in range(1, X + 1):
    for N in divisors(u):
        y = u * (N + 1) ** 2 // N
        F = 4 - deg(u) - deg(y); nedge += 1
        maxF = max(maxF, F); okH2 &= (F <= -1) and deg(y) >= 4 and deg(u) >= 1
record("H2 Forman F(u,v)=4-deg-deg <= -1 on every edge (%d edges, max F=%d)" % (nedge, maxF), okH2)
record("H3 no 2-cycles / loops (y>u always)", all(u * (N + 1) ** 2 // N > u for u in range(1, 500) for N in divisors(u)))

# ---------------------------------------------------------------- I. diamonds and holonomy
record("I1 diamond 2: 2->8 (N=1), 2->9 (N=2), 8->36 (N=2), 9->36 (N=1)", T(2,1)==8 and T(2,2)==9 and T(8,2)==36 and T(9,1)==36)
SL = P_int(P_int(fibre_int(2), 8), 36); SR = P_int(P_int(fibre_int(2), 9), 36)
record("I2 diamond defect C(e_2)=e_2, HS norm^2 = 1", SL == {1, 2} and SR == {1})
S = fibre_int(2)
for v in (8, 36, 9, 2): S = P_int(S, v)
record("I3 holonomy 2->8->36->9->2 = diag(1,0)", S == {1})
record("I4 local dimensions at 1,4,16,64,256 are 1,3,5,7,9", [tau(x) for x in (1,4,16,64,256)] == [1,3,5,7,9])

json.dump(results, open("curv_i_v001_verification.json", "w"), indent=1)
print("\nTOTAL: %d checks, %d failed" % (len(results), sum(not v["pass"] for v in results.values())))
