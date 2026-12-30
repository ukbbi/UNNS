"""Standard-library check of the exact statements of MICS-I version 004 (no numpy, no sympy).  Exit code 1 on failure."""
import itertools, json, sys
from fractions import Fraction as F
from math import gcd

def fac(n):
    f = {}; d = 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def w_int(n):
    a, b = fac(n), fac(n + 1); w = {}
    for p, e in a.items(): w[p] = w.get(p, 0) - e
    for p, e in b.items(): w[p] = w.get(p, 0) + 2 * e
    return w
def w_rat(a, b):
    w = {}
    for p, e in fac(a).items(): w[p] = w.get(p, 0) - e
    for p, e in fac(b).items(): w[p] = w.get(p, 0) - e
    for p, e in fac(a + b).items(): w[p] = w.get(p, 0) + 2 * e
    return w
def clean(w): return {p: e for p, e in w.items() if e}
def inverse(w):
    w = clean(w)
    if any(e > 0 and e % 2 for e in w.values()): return None
    A = 1; B = 1
    for p, e in w.items():
        if e < 0: A *= p ** (-e)
        else: B *= p ** (e // 2)
    return A if B == A + 1 else None
def rank(rows):
    rows = [[F(x) for x in r] for r in rows]; rk = 0
    for c in range(len(rows[0]) if rows else 0):
        p = next((i for i in range(rk, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c] / rows[rk][c]; rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk
def affine_rank(ws):
    P = sorted({p for w in ws for p in w})
    V = [[w.get(p, 0) for p in P] for w in ws]
    return rank([[x - y for x, y in zip(v, V[0])] for v in V[1:]])

def threshold(a):   # closed form, Theorem 3.1
    a = [F(x) for x in a]; c = []
    for x, y in itertools.permutations(range(4), 2):
        if a[x] * a[y] > 0 and abs(a[y]) < abs(a[x]): c.append(abs(a[x]) / (abs(a[x]) - abs(a[y])))
    for y in range(4):
        for x1, x2 in itertools.combinations([i for i in range(4) if i != y], 2):
            if (a[x1] + a[x2]) * a[y] > 0: c.append(1 + abs(a[y]) / (2 * abs(a[x1] + a[x2])))
    return min(c) if c else None
def brute(a):       # enumeration of the extreme rays of the ordering cells
    a = [F(x) for x in a]; best = None
    for s in itertools.permutations(range(4)):
        al = [a[i] for i in s]; E = [(0, 0, 1), (0, 1, 1), (1, 1, 1)]; cand = []
        dot = lambda e: sum(al[1 + j] * e[j] for j in range(3))
        cand += [e for e in E if dot(e) == 0]
        for e, f in itertools.combinations(E, 2):
            if dot(e) * dot(f) < 0: cand.append(tuple(F(e[j]) * abs(dot(f)) + F(f[j]) * abs(dot(e)) for j in range(3)))
        for d in cand:
            S = d[0] + d[1]; rho = S - d[2]
            if rho > 0:
                v = F(S) / 2 / rho; best = v if best is None or v < best else best
    return best

ok = True
def check(name, cond, info=""):
    global ok; ok &= bool(cond); print(f"{name:40s} {'PASS' if cond else 'FAIL'}  {info}", flush=True)

# 1. inverse criterion on all labels n <= 20000 and on rational labels
bad = 0
for n in range(1, 20001):
    if inverse(w_int(n)) != n: bad += 1
check("inverse criterion, n <= 20000", bad == 0)
bad = 0; cnt = 0
for a in range(1, 61):
    for b in range(1, a + 1):
        if gcd(a, b) == 1:
            cnt += 1; w = clean(w_rat(a, b))
            if any(e > 0 and e % 2 for e in w.values()): bad += 1; continue
            N = 1; C = 1
            for p, e in w.items():
                if e < 0: N *= p ** (-e)
                else: C *= p ** (e // 2)
            if C != a + b or N != a * b: bad += 1
check("rational labels, a,b <= 60", bad == 0, f"{cnt} labels")
# 2. rank raising
A = [1, 3, 4, 9]; r = affine_rank([w_int(n) for n in A]); good = (r == 2)
for p in (11, 13, 17, 19):
    assert all(n % p and (n + 1) % p for n in A); A = A + [p]; r2 = affine_rank([w_int(n) for n in A]); good &= (r2 == r + 1); r = r2
check("rank raising ladder", good, f"rank {r}")
# 3. closed form against the enumeration
n = 0; bad = 0
for a in itertools.product(range(-12, 13), repeat=3):
    if not all(a) or sum(a) == 0: continue
    b = list(a) + [-sum(a)]
    if abs(b[3]) > 12: continue
    n += 1
    if threshold(b) != brute(b): bad += 1
check("planar closed form", bad == 0, f"{n} relations")
# 4. bounded iff parallelogram
bnd = [a for a in itertools.product(range(-12, 13), repeat=3) if all(a) and sum(a) != 0 and abs(sum(a)) <= 12 and threshold(list(a) + [-sum(a)]) is None]
check("bounded relations", all(len({abs(x) for x in list(a) + [-sum(a)]}) == 1 for a in bnd), f"{len(bnd)} found")
# 5. the five integer parallelograms
S = [((4, 450), (32, 81)), ((4, 825), (27, 176)), ((7, 1792), (98, 162)), ((10, 11253), (135, 992)), ((50, 4624), (128, 1849))]
rr = lambda m: F((m + 1) ** 2, m)
good = True
for (x, y), (z, w) in S:
    good &= rr(x) * rr(y) == rr(z) * rr(w)
    W = [w_int(m) for m in (x, y, z, w)]
    for p in set().union(*W): good &= W[0].get(p, 0) + W[1].get(p, 0) == W[2].get(p, 0) + W[3].get(p, 0)
    good &= affine_rank(W) == 2
check("five bounded integer alphabets", good)
# 6. the planar thresholds of the three base alphabets
check("bases of the ladders", threshold([2, -2, -1, 1]) == F(3, 2) and threshold([3, -2, -2, 1]) == F(3, 2) and threshold([24, -28, -5, 9]) == F(43, 38))
json.dump({"pass": ok}, open("lite_check_mics_i_v004.json", "w"))
print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
