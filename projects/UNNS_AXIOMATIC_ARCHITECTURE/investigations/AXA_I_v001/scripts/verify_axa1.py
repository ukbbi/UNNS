"""AXA-I v001 verifier.  Independent re-derivation of the checks behind REGISTER.md.
    python scripts/verify_axa1.py
Uses only the standard library and does not import axa1_common (separate implementations)."""
import csv
import json
import os
import random
import sys
from fractions import Fraction
from functools import lru_cache
from math import isqrt, log2

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
checks = []


def check(name, ok, detail=""):
    checks.append({"id": name, "pass": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (" - " + detail if detail else ""))


def divisors(n):
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return out


def trial_factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1 if p == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def out_degree(x, k):
    """Directly: number of N >= 1 with N^(k-1) | x."""
    return sum(1 for N in range(1, int(round(x ** (1.0 / (k - 1)))) + 2) if N ** (k - 1) <= x and x % N ** (k - 1) == 0)


# V1  D_2 = tau by direct divisor enumeration, x <= 3000
check("V1 D(x)=tau(x), x<=3000", all(out_degree(x, 2) == len(divisors(x)) for x in range(1, 3001)))

# V2  D(4x)-D(x) = 2 tau(m)
ok = True
for x in range(1, 20001):
    a = 0
    m = x
    while m % 2 == 0:
        m //= 2
        a += 1
    if len(divisors(4 * x)) - len(divisors(x)) != 2 * len(divisors(m)):
        ok = False
        break
check("V2 D(4x)-D(x)=2*tau(odd part), x<=20000", ok)

# V3  carrier: D(4^n)=2n+1 and n=(D-1)/2, n<=9 by divisor enumeration
check("V3 D(4^n)=2n+1, n<=9 (direct)", all(len(divisors(4 ** n)) == 2 * n + 1 for n in range(0, 10)))

# V4  counterexample in exact rational arithmetic
y = Fraction(64) * Fraction(17 ** 2, 16)
check("V4 64 (+) 16 = 1156 = 2^2*17^2, D=9=D(256)",
      y == 1156 and trial_factor(1156) == {2: 2, 17: 2} and len(divisors(1156)) == 9 == len(divisors(256))
      and len(divisors(64)) == 7)

# V5  generalised degree growth, k=2..6, x<=4000, direct definition of D_k
ok = True
for k in range(2, 7):
    for x in range(1, 4001):
        if out_degree(2 ** k * x, k) <= out_degree(x, k):
            ok = False
check("V5 D_k(2^k x) > D_k(x), k=2..6, x<=4000", ok)

# V6  histories: independent memoised recursion over predecessors, k<=22
@lru_cache(maxsize=None)
def F(x):
    t = 1
    for d in range(2, isqrt(x) + 1):
        if x % (d * d) == 0:
            t += F(x * (d - 1) // (d * d))
    return t


sys.setrecursionlimit(100000)
rows = {int(r["n"]): int(r["F(4^n)"]) for r in csv.DictReader(open(os.path.join(RES, "carrier_populations.csv")))}
check("V6 F(4^n) recomputed independently, n<=11", all(F(4 ** n) == rows[n] for n in range(0, 12)))
published = {0: 1, 1: 2, 2: 4, 4: 17, 6: 91, 8: 615, 16: 7408188, 32: 38727045009255886}
check("V6b table values of the proposal reproduced (n=0,1,2,4,6,8,16,32)",
      all(rows[n] == v for n, v in published.items()) and rows[3] == 8)

# V7  general proposition on random finite digraphs (strict growth along an orbit => no repetition)
rng = random.Random(7)
viol = 0
trials = 0
for _ in range(20000):
    n = rng.randint(2, 7)
    adj = {v: rng.sample(range(n), rng.randint(1, n)) for v in range(n)}
    s = {v: rng.choice(adj[v]) for v in range(n)}
    o = rng.randrange(n)
    orbit = [o]
    for _ in range(2 * n):
        orbit.append(s[orbit[-1]])
    degs = [len(adj[v]) for v in orbit]
    j = 1
    while j < len(orbit) and degs[j] > degs[j - 1]:
        j += 1
    prefix = orbit[:j]            # maximal prefix along which the degree grows strictly
    if len(prefix) >= 2:
        trials += 1
        if len(set(prefix)) != len(prefix):
            viol += 1
check("V7 strict degree growth => injective orbit (random digraphs)", viol == 0, f"{trials} strictly growing orbit prefixes of length >= 2")

# V8  unary-outdegree states for k=2 (only x=1) and a witness for k>=3
check("V8 unary outdegree: k=2 only x=1; k=3 has 2,3,5,6,7",
      [x for x in range(1, 500) if out_degree(x, 2) == 1] == [1]
      and all(out_degree(x, 3) == 1 for x in (1, 2, 3, 5, 6, 7)))

# V9  tie census file consistent with direct recomputation (n<=8)
ok = True
for r in csv.DictReader(open(os.path.join(RES, "degree_ties.csv"))):
    x = int(r["x"])
    alts = [x * (N + 1) ** 2 // N for N in divisors(x)]
    alts = [z for z in alts if z != 4 * x and len(divisors(z)) == len(divisors(x)) + 2]
    if len(alts) != int(r["number_of_non_distinguished_transitions_with_D_plus_2"]):
        ok = False
check("V9 degree-tie census", ok)

# V10 information increments are not constant (average vs stepwise)
inc = [float(r["log2F(4^n) - log2F(4^(n-1))"]) for r in csv.DictReader(open(os.path.join(RES, "information_increments.csv")))]
check("V10 stepwise increments of log2 F vary (1.0 ... >2.1)", min(inc) == 1.0 and max(inc) > 2.1)

passed = sum(c["pass"] for c in checks)
json.dump({"release": "AXA-I v001", "passed": passed, "total": len(checks), "checks": checks},
          open(os.path.join(RES, "verification.json"), "w"), indent=2)
print(f"{passed}/{len(checks)} PASS")
sys.exit(0 if passed == len(checks) else 1)
