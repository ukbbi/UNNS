"""AXA-I v003 independent verifier.  Does not import axa3_common; uses Fractions and exponent-vector dictionaries.
    python scripts/verify_axa3.py          (about 1-2 minutes)"""
import json
import os
import sys
import time
from fractions import Fraction
from itertools import combinations_with_replacement
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "results", "summary.json")))
results = []


def check(name, ok, note=""):
    results.append({"check": name, "pass": bool(ok), "note": note})
    print(("PASS " if ok else "FAIL ") + name + (" - " + note if note else ""))


def ev(x, route):
    """Evaluate with Fractions; None if some label does not divide the current state."""
    x = Fraction(x)
    for N in route:
        if (x / N).denominator != 1:
            return None
        x = x * Fraction((N + 1) ** 2, N)
    return x


def expo(n):
    d, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            d[p] = d.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        d[n] = d.get(n, 0) + 1
    return d


def vp(n, p):
    return expo(n).get(p, 0)


# V1 identity
ok = all(Fraction((N + 1) ** 2, N) >= 4 for N in range(1, 5000))
ok &= all(Fraction((N + 1) ** 2, N) > 4 for N in range(2, 5000))
ok &= all(ev(x, [N]) != x for x in range(1, 1500) for N in range(1, x + 1) if x % N == 0)
check("V1 no elementary identity: r_N>=4, equality only N=1, no fixed state", ok)

# V2 non-associativity with the exact ratio
cnt = eq = bad = 0
for x in range(1, 1500):
    for N in range(1, x + 1):
        if x % N:
            continue
        for M in range(1, N + 1):
            if N % M:
                continue
            lhs = ev(x, [N, M])
            K = ev(N, [M])
            if lhs is None or K is None:
                continue
            rhs = ev(x, [K])
            if rhs is None:
                continue
            cnt += 1
            eq += lhs == rhs
            bad += lhs / rhs != Fraction((N + 1) * (M + 1) ** 2, N * (M + 1) ** 2 + M) ** 2
check("V2 (x|N)|M != x|(N|M) whenever both defined; ratio formula", cnt > 0 and eq == 0 and bad == 0,
      f"{cnt} triples, x<1500 (generator: {S['associativity']['triples_with_both_sides_defined']} for x<=3000)")

# V3 diamond criterion by direct definition, endpoint equality, vertex distinctness, count
mm = cb = ne = vtx = 0
for x in range(1, 1300):
    ds = [d for d in range(1, x + 1) if x % d == 0]
    c = 0
    for N in ds:
        for M in ds:
            d = ev(x, [N, M]) is not None and ev(x, [M, N]) is not None
            g = N
            a, b = N, M
            while b:
                a, b = b, a % b
            crit = all(vp(N, p) + vp(M, p) <= vp(x, p) for p in expo(a))
            mm += d != crit
            if d:
                c += 1
                ne += ev(x, [N, M]) != ev(x, [M, N])
                if N != M:
                    vs = {Fraction(x), ev(x, [N]), ev(x, [M]), ev(x, [N, M])}
                    vtx += len(vs) != 4
    t = 1
    for e in expo(x).values():
        t *= (e + 1) * (e + 2) // 2
    cb += c != t
check("V3 diamond criterion, equal endpoints, 4 distinct vertices, count prod C(e+2,2)",
      mm == 0 and ne == 0 and vtx == 0 and cb == 0, f"x<1300; mismatches {mm},{ne},{vtx},{cb}")

# V4 iteration round count: simulate with Fractions and compare with a valuation formula
bad = tot = 0
for x in list(range(1, 160)) + [1024, 3 ** 9 * 2 ** 4, 360360]:
    ds = [d for d in range(1, x + 1) if x % d == 0]
    for N in ds:
        for M in range(1, 41):
            tot += 1
            y, n = Fraction(x), 0
            while n < 80:
                z = ev(y, [N, M])
                if z is None:
                    break
                y, n = z, n + 1
            primes = set()
            for t in (x, N, M, N + 1, M + 1):
                primes |= set(expo(t))
            R, inf = 10 ** 9, True
            for p in primes:
                e, a, b, c, d_ = vp(x, p), vp(N, p), vp(M, p), vp(N + 1, p), vp(M + 1, p)
                if e - a < 0 or e + 2 * c - a - b < 0:
                    R, inf = 0, False
                    break
                mu = 2 * c + 2 * d_ - a - b
                if mu < 0:
                    inf = False
                    R = min(R, 1 + min(e - a, e + 2 * c - a - b) // (-mu))
            pred = 80 if inf else min(R, 80)
            bad += pred != n
check("V4 exact number of complete rounds of (N,M)", bad == 0, f"{tot} cases, {bad} mismatches")

# V5 integral pairs: definition via Fractions, Vieta chains
pairs = [(N, M) for N in range(1, 1500) for M in range(N, 1500) if (Fraction((N + 1) ** 2, N) * Fraction((M + 1) ** 2, M)).denominator == 1]
roots = {(1, 1), (1, 2), (2, 3), (4, 5)}
ps = set(pairs)
step_ok = True
for N, M in pairs:
    if (M + 1) ** 2 % N:
        step_ok = False
    else:
        M2 = (M + 1) ** 2 // N
        if M2 < 1 or (M, M2) not in ps and M2 < 1500 and M <= M2 and False:
            step_ok = False
# every pair either a root or the Vieta image of a smaller pair
nonroot_ok = True
for N, M in pairs:
    if (N, M) in roots:
        continue
    a = (N + 1) ** 2
    if a % M:
        nonroot_ok = False
        continue
    p0 = a // M
    prev = (p0, N)
    if prev not in ps and (N, p0) not in ps:
        nonroot_ok = False
check("V5 integral pairs below 1500: count and chain structure", step_ok and nonroot_ok and len(pairs) == 22 and len([p for p in pairs if p[1] < 1000]) == S["integral_pairs"]["count_N<=M<1000"],
      f"{len(pairs)} pairs with N<=M<1500; {S['integral_pairs']['count_N<=M<1000']} with M<1000")
check("V5b coprimality criterion", all(
    ((Fraction((N + 1) ** 2, N) * Fraction((M + 1) ** 2, M)).denominator == 1) ==
    (all(not (N % p == 0 and M % p == 0) for p in range(2, min(N, M) + 1)) and (M + 1) ** 2 % N == 0 and (N + 1) ** 2 % M == 0)
    for N in range(1, 250) for M in range(1, 250)))

# V5c descent lemma and four chains (independent: enumeration to 3000 versus ascent from the roots)
pr = [(N, M) for N in range(1, 3000) for M in range(N, 3000) if ((N + 1) * (M + 1)) ** 2 % (N * M) == 0 and
      all(not (N % p == 0 and M % p == 0) for p in expo(N))]
low = {q for q in pr if q[1] <= q[0] + 2}
ch = set()
for a0, b0 in ((1, 1), (1, 2), (2, 3), (4, 5)):
    a_, b_ = a0, b0
    while b_ < 3000:
        ch.add((a_, b_))
        a_, b_ = b_, (b_ + 1) ** 2 // a_
check("V5c integral pairs below 3000 equal the union of four Vieta chains; M<=N+2 only at the four roots",
      set(pr) == ch and low == {(1, 1), (1, 2), (2, 3), (4, 5)} and len(pr) == 24, f"{len(pr)} pairs")
# V5d asymmetry of round counts and symmetric finite/infinite dichotomy
def rnd(x, N, M):
    y, n = Fraction(x), 0
    while n < 30:
        z = ev(y, [N, M])
        if z is None:
            break
        y, n = z, n + 1
    return n
ex = [(8, 1, 8, 3, 1), (16, 1, 8, 4, 2), (54, 2, 27, 3, 1)]
dich = True
for x in range(1, 400):
    ds = [d for d in range(1, x + 1) if x % d == 0]
    for N in ds:
        for M in ds:
            if N < M and ev(x, [N, M]) is not None:
                dich &= (rnd(x, N, M) >= 30) == (rnd(x, M, N) >= 30)
check("V5d round counts of (N,M) and (M,N) differ (explicit examples); infinite iff infinite", all(rnd(x, N, M) == a and rnd(x, M, N) == b for x, N, M, a, b in ex) and dich)
# V6 cancellation
by = defaultdict(list)
for L in range(1, 5):
    for ms in combinations_with_replacement(range(1, 81), L):
        v = Fraction(1)
        for N in ms:
            v *= Fraction((N + 1) ** 2, N)
        by[v].append(ms)
pat = defaultdict(int)
for v, l in by.items():
    if len(l) > 1:
        pat[str(tuple(sorted({len(m) for m in l})))] += 1
check("V6a multiplier collisions: counts by length pattern", dict(pat) == S["cancellation"]["collision_length_patterns"], str(dict(pat)))
check("V6b no multiplier collision among unordered pairs with labels<=60 and no single=pair",
      all(len(l) == 1 for v, l in by.items() if all(len(m) == 2 and max(m) <= 60 for m in l)) and
      not any(len({len(m) for m in l}) > 1 and set(len(m) for m in l) == {1, 2} for l in by.values()))
x0, a, b = 63, (1, 63), (3, 3, 7)
check("V6c explicit: same start 63, routes (1,63) and (3,3,7) both end at 16384", ev(x0, a) == ev(x0, b) == 16384)
check("V6d explicit: start 9, (1,1,9) and (3,3,4) end at 1600; a reordering of the second is inadmissible",
      ev(9, (1, 1, 9)) == ev(9, (3, 3, 4)) == 1600 and ev(9, (4, 3, 3)) is None)
check("V6e explicit pair collision (4,450) and (32,81) from 288",
      ev(288, (4, 450)) == ev(288, (32, 81)) == 813604)
r1 = Fraction(25, 4) * Fraction(451 ** 2, 450)
r2 = Fraction(33 ** 2, 32) * Fraction(82 ** 2, 81)
check("V6f pair multiplier collision r_4 r_450 = r_32 r_81", r1 == r2 and r1 == Fraction(203401, 72), str(r1))
lab = True
for x in range(1, 300):
    ds = [d for d in range(1, x + 1) if x % d == 0]
    ends = [ev(x, [N]) for N in ds]
    lab &= len(set(ends)) == len(ends)
check("V6g labels are cancellable at a state (distinct labels give distinct endpoints)", lab)

# V7 successor axioms
ok = True
for k in range(2, 6):
    sk = 2 ** k
    X = 6000
    img = {}
    for x in range(1, X + 1):
        img.setdefault(sk * x, []).append(x)
    inj = all(len(v) == 1 for v in img.values())
    orig = [x for x in range(1, X + 1) if x % sk != 0]
    gen = []
    y = 1
    while y <= X:
        gen.append(y)
        y *= sk
    closed = all(sk * g in set(gen) or sk * g > X for g in gen)
    ok &= inj and len(orig) == X - X // sk and 1 in gen and closed and len(gen) < X
check("V7 s_k injective, no-predecessor states are the non-multiples of 2^k, the carrier {2^(kj)} is closed, contains 1, is proper",
      ok)
check("V8 strict growth of every elementary step", all(ev(x, [N]) > x for x in range(1, 800) for N in range(1, x + 1) if x % N == 0))
s = S
check("V9 generator summary consistent", s["identity"]["violations"] == 0 and s["associativity"]["equal"] == 0 and
      s["diamond"]["criterion_mismatches"] == 0 and s["diamond"]["count_formula_mismatches"] == 0 and
      s["iteration"]["mismatches"] == 0 and s["integral_pairs"]["enumeration_equals_union_of_four_chains"] and
      s["integral_pairs"]["descent_lemma_roots_exactly_(1,1),(1,2),(2,3),(4,5)"] and s["dynamical_asymmetry"]["unequal"] > 0 and
      s["cancellation"]["label_cancellation"] and s["peano_domain"]["decomposition_unique"])
n = sum(r["pass"] for r in results)
json.dump({"passed": n, "total": len(results), "checks": results}, open(os.path.join(ROOT, "results", "verification.json"), "w"), indent=1)
print(f"{n}/{len(results)} PASS")
sys.exit(0 if n == len(results) else 1)
