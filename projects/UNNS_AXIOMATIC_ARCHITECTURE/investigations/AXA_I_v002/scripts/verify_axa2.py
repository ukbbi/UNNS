"""AXA-I v002 verifier.  Independent re-derivation of the checks behind REGISTER.md.
    python scripts/verify_axa2.py
Standard library only.  Does not import axa2_common: every check below uses its own, deliberately plain
implementation (trial division, literal definitions of the relations)."""
import csv
import json
import os
import random
import sys
from functools import lru_cache
from math import isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
checks = []


def check(name, ok, detail=""):
    checks.append({"id": name, "pass": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (" - " + detail if detail else ""))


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


def divisors(n):
    out = []
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            out.append(d)
            if d * d != n:
                out.append(n // d)
    return sorted(out)


def labels(x, k):
    """All N >= 1 with N^(k-1) | x, by plain search."""
    r, N = [], 1
    while N ** (k - 1) <= x:
        if x % N ** (k - 1) == 0:
            r.append(N)
        N += 1
    return r


def out(x, k=2):
    return sorted(x * (N + 1) ** k // N ** (k - 1) for N in labels(x, k))


# V1  structural rhythm: closed form against plain label counting
ok = True
for k in range(2, 6):
    for a in range(0, 5):
        for m in (1, 3, 5, 9, 15):
            prev = None
            for n in range(0, 5):
                x = 2 ** (k * n + a) * m
                d = len(labels(x, k)) if x < 3 * 10 ** 6 else None
                if d is None:
                    break
                C = 1
                for e in trial_factor(m).values():
                    C *= 1 + e // (k - 1)
                if d != C * (1 + n + (a + n) // (k - 1)):
                    ok = False
                if prev is not None:
                    inc = d - prev
                    want = C * (2 if (a + n - 1) % (k - 1) == k - 2 else 1)
                    if inc != want:
                        ok = False
                prev = d
check("V1 rhythm: D_k(x_n) and increments C*(1 or 2), k=2..5", ok)

# V2  recovery of (k, C, a mod (k-1)) from the observed degrees (own decoder)
def decode(deg):
    inc = [b - a for a, b in zip(deg, deg[1:])]
    if len(set(inc)) == 1:
        return (2, inc[0] // 2, 0)
    C = min(inc)
    pos = [i for i, v in enumerate(inc) if v == 2 * C]
    P = pos[1] - pos[0]
    return (P + 1, C, (P - 1 - pos[0]) % P)


ok = True
cnt = 0
for k in range(2, 8):
    for a in range(0, 10):
        for m in (1, 3, 5, 7, 9, 15, 45):
            C = 1
            for e in trial_factor(m).values():
                C *= 1 + e // (k - 1)
            L = 2 * (k - 1) + 3
            deg = [C * (1 + n + (a + n) // (k - 1)) for n in range(L)]
            cnt += 1
            if decode(deg) != (k, C, a % (k - 1)):
                ok = False
check("V2 rhythm recovery of k, C and phase", ok, f"{cnt} cases")

# V3  carrier degree ties: census n <= 20 by direct divisor counting of every y_j
census = {}
for n in range(1, 21):
    for j in range(1, 2 * n + 1):
        f = trial_factor(2 ** j + 1)
        t = 1
        for e in f.values():
            t *= 2 * e + 1
        if (2 * n - j + 1) * t == 2 * n + 3:
            census.setdefault(n, []).append(j)
check("V3 tie census n<=20 (trial division)", census == {3: [4, 6], 6: [8], 12: [16, 24]}, str(census))

# V4  closed form n_j = ((j-1)t_j+3)/(2(t_j-1)); each j gives at most one n; reproduces the census
rows = list(csv.DictReader(open(os.path.join(RES, "tie_classification.csv"))))
ok = True
valid = {}
for r in rows:
    j = int(r["j"])
    f = trial_factor(2 ** j + 1) if j <= 44 else None
    t = int(r["t_j = tau((2^j+1)^2)"])
    if f is not None:
        tt = 1
        for e in f.values():
            tt *= 2 * e + 1
        if tt != t:
            ok = False
    n = int(r["n_j = ((j-1)t_j+3)/(2(t_j-1))"])
    if 2 * (t - 1) * n != (j - 1) * t + 3:
        ok = False
    if r["valid (j <= 2 n_j)"] == "True":
        valid.setdefault(n, []).append(j)
        # tie equation holds exactly
        if (2 * n - j + 1) * t != 2 * n + 3:
            ok = False
check("V4 classification table consistent with the tie equation", ok and {3: [4, 6], 6: [8], 12: [16, 24]} == valid)
# validity criterion j >= t_j - 3
ok = all(((int(r["j"]) >= int(r["t_j = tau((2^j+1)^2)"]) - 3) == (r["valid (j <= 2 n_j)"] == "True")) for r in rows)
check("V4b validity of n_j equivalent to t_j <= j + 3", ok)

# V5  Fermat subclass
def tie(n, j):
    f = trial_factor(2 ** j + 1)
    t = 1
    for e in f.values():
        t *= 2 * e + 1
    return (2 * n - j + 1) * t == 2 * n + 3


check("V5 Fermat family r=2,3,4 are ties; r=5 (2^32+1 composite) is not",
      all(tie(3 * 2 ** (r - 2), 2 ** r) for r in (2, 3, 4)) and not tie(24, 32))

# V6  Lemma L01 (U-sets) by the literal definition, no inverted index
ok = True
for z in range(1, 1501):
    nb = out(z)
    S = {u: set(out(u)) for u in nb}
    U = set()
    for v in nb:
        if all(u == v or (S[u] & S[v]) for u in nb):
            U.add(v)
    if len(nb) >= 3:
        want = {4 * z}
    elif len(nb) == 2:
        want = {4 * z, (z + 1) ** 2}
    else:
        want = {4}
    if U != want:
        ok = False
check("V6 U-sets: {4z} for tau>=3, {4z,(z+1)^2} for primes, {4} for z=1 (z<=1500)", ok)

# V7  Sigma by the literal definition, x <= 60
@lru_cache(maxsize=None)
def Uset(z):
    nb = out(z)
    S = {u: set(out(u)) for u in nb}
    return frozenset(v for v in nb if all(u == v or (S[u] & S[v]) for u in nb))


ok = True
for x in range(1, 61):
    nb = out(x)
    sig = {v for v in nb if all(any(w in set(out(v)) for w in Uset(u)) for u in nb)}
    if sig != {4 * x}:
        ok = False
check("V7 Sigma(x,v) holds exactly for v=4x, x<=60", ok)

# V8  neighbourhood preservation, local injectivity, strict extension for s_k, with plain label search
ok = True
for k in (2, 3, 4):
    for x in range(1, 301):
        G = set(out(x, k))
        Gs = set(out(2 ** k * x, k))
        T = {2 ** k * u for u in G}
        a = 0
        y = x
        while y % 2 == 0:
            y //= 2
            a += 1
        C = 1
        for e in trial_factor(y).values():
            C *= 1 + e // (k - 1)
        if not (T <= Gs and len(T) == len(G) and len(Gs - T) == C * ((a + k) // (k - 1) - a // (k - 1))):
            ok = False
        # the explicit new label N = 2^j, j = floor((a+k)/(k-1))
        j = (a + k) // (k - 1)
        N = 2 ** j
        w = 2 ** k * x * (N + 1) ** k // N ** (k - 1)
        if w not in Gs or w in T:
            ok = False
check("V8 s_k transports, injects and strictly extends neighbourhoods, k=2,3,4, x<=300", ok)

# V9  abstract theorem AXA-T12 on random finite digraphs
rng = random.Random(11)
trials = viol = 0
for _ in range(30000):
    n = rng.randint(2, 8)
    adj = {v: rng.sample(range(n), rng.randint(0, n)) for v in range(n)}
    s = {v: rng.randrange(n) for v in range(n)}
    for x in range(n):
        G = adj[x]
        T = {s[u] for u in G}
        P = T <= set(adj[s[x]])
        I = len(T) == len(G)
        X = bool(set(adj[s[x]]) - T)
        if P and I and X:
            trials += 1
            if not len(adj[s[x]]) > len(G):
                viol += 1
check("V9 P+I+X+F => D(s(x)) > D(x) (random digraphs)", viol == 0 and trials > 1000, f"{trials} instances")

# V10 independence countermodels from the literal definitions
def conds(adj, s, pts):
    P = I = X = True
    for x in pts:
        G = adj[x]
        T = [s[u] for u in G]
        P &= set(T) <= set(adj[s[x]])
        I &= len(set(T)) == len(T)
        X &= bool(set(adj[s[x]]) - set(T))
    return P, I, X, all(len(adj[x]) < 10 ** 9 for x in pts)


m2 = ({"a": ["b", "c"], "b": ["a", "d"], "c": [], "d": []}, {"a": "b", "b": "a", "c": "c", "d": "d"})
m3 = ({"a": ["b", "c", "d"], "b": ["a", "e", "f"], "c": [], "d": [], "e": [], "f": []},
      {"a": "b", "b": "a", "c": "e", "d": "e", "e": "c", "f": "c"})
m4 = ({"a": ["b"], "b": ["a"]}, {"a": "b", "b": "a"})
ok = conds(m2[0], m2[1], "ab")[:3] == (False, True, True)
ok &= conds(m3[0], m3[1], "ab")[:3] == (True, False, True)
ok &= conds(m4[0], m4[1], "ab")[:3] == (True, True, False)
ok &= all(m[1]["a"] == "b" and m[1]["b"] == "a" for m in (m2, m3, m4))
K = 80
Ga = [("b",)] + [("c", i) for i in range(K)]
Gb = [("a",)] + [("c", i) for i in range(K)]
sh = lambda u: ("c", u[1] + 1) if u[0] == "c" else (("a",) if u == ("b",) else ("b",))
T = [sh(u) if u[0] == "c" else (("a",) if u == ("b",) else ("b",)) for u in Ga]
# transported image is {a, c_1..c_K}: contained in Gamma+(b) = {a, c_0, c_1, ...} (all c_i), injective, misses c_0
ok &= set(T) - {("c", K)} <= set(Gb) and len(set(T)) == len(T) and ("c", 0) not in set(T)
check("V10 independence countermodels C02-C05", ok)

# V11 AXA-T01: on finite maps no orbit satisfies (1) or (3); on the carrier x -> 4x both hold
viol = 0
for _ in range(20000):
    n = rng.randint(1, 8)
    s = {v: rng.randrange(n) for v in range(n)}
    o = rng.randrange(n)
    seq = [o]
    for _ in range(n + 1):
        seq.append(s[seq[-1]])
    injective = len(set(seq)) == len(seq)           # (1) on a path longer than the vertex set: impossible
    Oset = set(seq)
    s_inj = len({s[x] for x in Oset}) == len(Oset)
    o_not_image = o not in {s[x] for x in Oset}
    if injective or (s_inj and o_not_image):
        viol += 1
O = [4 ** i for i in range(40)]
car = len(set(O)) == len(O) and len({4 * x for x in O}) == len(O) and 1 not in {4 * x for x in O}
check("V11 T01: finite maps have no injective orbit; carrier x->4x satisfies (1) and (3)", viol == 0 and car)

# V12 distinctness of labels for every k and the failure of monotonicity of the multiplier
ok = True
for k in range(2, 7):
    for x in range(1, 400):
        ends = out(x, k)
        if len(ends) != len(set(ends)) or len(ends) != len(labels(x, k)):
            ok = False
check("V12 distinct labels give distinct continuations (k=2..6, x<400)", ok)
g = lambda N, k: (N + 1) ** k / N ** (k - 1)
check("V12b multiplier not monotone in N for k=3 (g(1)=8 > g(2)=6.75)", g(1, 3) == 8 and g(2, 3) == 6.75)

# V13 history counts: independent predecessor recursion through 4^11 and agreement with the frozen baseline
@lru_cache(maxsize=None)
def F(x):
    t = 1
    for d in range(2, isqrt(x) + 1):
        if x % (d * d) == 0:
            t += F(x * (d - 1) // (d * d))
    return t


sys.setrecursionlimit(100000)
base = {int(r["k"]): int(r["H(2^k)"]) for r in csv.DictReader(open(os.path.join(RES, "inherited_BIA_I_v004_power_history_totals.csv")))}
check("V13 F(2^k)=1+H_frozen for k<=22 (direct predecessor recursion)", all(F(2 ** k) == 1 + base[k] for k in range(0, 23)))
summ = json.load(open(os.path.join(RES, "summary.json")))
check("V13b generator history values agree with frozen baseline through k=64", summ["history_crosscheck"]["agrees_with_frozen_BIA_I_v004"] is True)

# V14 generator summary consistency
ok = (summ["rhythm"]["closed_form_mismatches"] == 0 and summ["rhythm"]["decode_correct"] == summ["rhythm"]["decode_cases"]
      and summ["L01"]["n_violations"] == 0 and summ["T16_sigma"]["violations"] == []
      and summ["expansion"]["failures"] == 0 and summ["T15_elimination_step"]["ok"] is True
      and summ["ties"]["agree_n_le_32"] is True and summ["ties"]["unfactored_j"] == [])
check("V14 generator summary: all internal comparisons clean", ok)

passed = sum(c["pass"] for c in checks)
json.dump({"release": "AXA-I v002", "passed": passed, "total": len(checks), "checks": checks},
          open(os.path.join(RES, "verification.json"), "w"), indent=2)
print(f"{passed}/{len(checks)} PASS")
sys.exit(0 if passed == len(checks) else 1)
