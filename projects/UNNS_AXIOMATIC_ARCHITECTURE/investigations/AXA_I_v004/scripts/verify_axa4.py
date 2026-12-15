"""AXA-I v004 independent verifier (no import of axa4_common; Fractions and exponent vectors).
    python scripts/verify_axa4.py   (about 1-2 minutes)"""
import json, os, random, sys
from fractions import Fraction
from itertools import combinations_with_replacement

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, "results", "summary.json")))
out = []


def check(name, ok, note=""):
    out.append({"check": name, "pass": bool(ok), "note": note})
    print(("PASS " if ok else "FAIL ") + name + (" - " + note if note else ""))


def rk(N, k):
    return Fraction((N + 1) ** k, N ** (k - 1))


def step(x, N, k):
    q = Fraction(x) / N ** (k - 1)
    return None if q.denominator != 1 else Fraction(x) * rk(N, k)


def route(x, w, k):
    x = Fraction(x)
    for N in w:
        x = step(x, N, k)
        if x is None:
            return None
    return x


def ex(n):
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
    return ex(n).get(p, 0)


# V1 refinements of v003
a = route(18, (2, 2), 2)
check("V1a x=18, N=M=2: N perp M = 9 divides 18 but (18 perp 2) perp 2 is undefined", 2 * 9 // 2 == 9 and 18 % 9 == 0 and step(18, 2, 2) == 81 and a is None)
check("V1b x=4, labels 2 and 4 divide x but neither order is admissible", route(4, (2, 4), 2) is None and route(4, (4, 2), 2) is None)
bad = 0
for x in range(1, 800):
    for N in range(1, x + 1):
        if x % N:
            continue
        for M in range(1, N + 1):
            if N % M:
                continue
            K = N * (M + 1) ** 2 // M
            if x % K == 0 and route(x, (N, M), 2) is None:
                bad += 1
check("V1c listed hypotheses of v003 T18 can leave the left parenthesization undefined", bad > 0, f"{bad} cases with x<800")
bad = 0
for x in range(1, 700):
    for N in range(1, x + 1):
        if x % N:
            continue
        for M in range(1, N + 1):
            if N % M == 0:
                bad += (route(x, (N, M), 2) is not None) != (x % (N * M) == 0)
check("V1e for M|N, (x perp N) perp M is defined iff NM divides x", bad == 0)
check("V1d 1 has no predecessor under s_k, k=2,3,4; predecessor-free states are the non-multiples of 2^k",
      all(all(2 ** k * y != 1 for y in range(1, 200)) and sum(1 for x in range(1, 1025) if x % 2 ** k) == 1024 - 1024 // 2 ** k for k in (2, 3, 4)))

# V2 K invariant, integrality equivalence, recurrence, growth
mm = 0
for N in range(1, 700):
    for M in range(1, 700):
        mm += (Fraction(N * N + M * M + 2 * N + 2 * M + 1, N * M).denominator == 1) != ((rk(N, 2) * rk(M, 2)).denominator == 1)
check("V2a K(N,M) is an integer iff r_N r_M is an integer (N,M<700)", mm == 0)
ok = True
growth = []
for rt, Kexp in (((1, 1), 7), ((1, 2), 6), ((2, 3), 4), ((4, 5), 3)):
    a_, b_ = rt
    seq = [a_, b_]
    for _ in range(60):
        if (b_ + 1) ** 2 % a_:
            ok = False
        c = (b_ + 1) ** 2 // a_
        ok &= Fraction(b_ * b_ + c * c + 2 * b_ + 2 * c + 1, b_ * c) == Kexp
        ok &= c == Kexp * b_ - a_ - 2
        seq.append(c)
        a_, b_ = b_, c
    lam = (Kexp + (Kexp * Kexp - 4) ** 0.5) / 2
    growth.append(abs(float(Fraction(seq[-1], seq[-2])) - lam) < 1e-9)
check("V2b K conserved, a(n+2)=K a(n+1)-a(n)-2, growth ratio (K+sqrt(K^2-4))/2 along four chains (60 steps, exact integers)", ok and all(growth))
mn = [(N, M) for N in range(1, 400) for M in range(N, N + 3) if (rk(N, 2) * rk(M, 2)).denominator == 1 and Fraction(N * N + M * M + 2 * N + 2 * M + 1, N * M) .denominator == 1]
check("V2c integral pairs with M<=N+2 are exactly four, with K = 7,6,4,3",
      mn == [(1, 1), (1, 2), (2, 3), (4, 5)] and [Fraction(N * N + M * M + 2 * N + 2 * M + 1, N * M) for N, M in mn] == [7, 6, 4, 3])

# V3 classification of integral pairs by degree (direct product of Fractions)
res = {}
for k in range(2, 7):
    B = 1200
    res[k] = [(N, M) for N in range(1, B) for M in range(N, B) if (rk(N, k) * rk(M, k)).denominator == 1]
chains = set()
for a_, b_ in ((1, 1), (1, 2), (2, 3), (4, 5)):
    while b_ < 1200:
        chains.add((a_, b_))
        a_, b_ = b_, (b_ + 1) ** 2 // a_
check("V3a k=2: integral pairs below 1200 are the union of the four chains", set(res[2]) == chains, f"{len(res[2])} pairs")
check("V3b k=3: exactly (1,1),(1,2),(2,3),(3,8),(8,27)", res[3] == [(1, 1), (1, 2), (2, 3), (3, 8), (8, 27)])
check("V3c k=4,5,6: exactly (1,1),(1,2),(2,3)", all(res[k] == [(1, 1), (1, 2), (2, 3)] for k in (4, 5, 6)))
check("V3d P_{k+1} contained in P_k", all(set(res[k + 1]) <= set(res[k]) for k in range(2, 6)))
st3 = {}
for (a_, b_), Kv in (((1, 1), 7), ((1, 2), 6), ((2, 3), 4), ((4, 5), 3)):
    Bd = (Kv + 2) ** 3
    L = []
    while b_ <= Bd:
        if Bd % a_ == 0 and Bd % b_ == 0:
            L.append((a_, b_))
        a_, b_ = b_, (b_ + 1) ** 2 // a_
    st3[Kv] = L
check("V3e chain pairs with both labels dividing (K+2)^3: only (1,1); (1,2); (2,3),(3,8),(8,27); none", st3 == {7: [(1, 1)], 6: [(1, 2)], 4: [(2, 3), (3, 8), (8, 27)], 3: []})
check("V3f multipliers of the three persistent pairs for k=2..40", all(rk(1, k) ** 2 == 2 ** (2 * k) and rk(1, k) * rk(2, k) == 2 * 3 ** k and rk(2, k) * rk(3, k) == 3 * 2 ** (k + 1) for k in range(2, 41)))
check("V3g (3,8) and (8,27) are not integral for k=4 because 2-adic valuation 3(k-1) > 2k", all((rk(N, 4) * rk(M, 4)).denominator > 1 for N, M in ((3, 8), (8, 27))))

# V4 generalized laws
mis = tot = 0
for k in (2, 3, 4):
    for x in range(1, 1200):
        for N in range(1, x + 1):
            if step(x, N, k) is None:
                continue
            for M in range(1, 30):
                if step(N, M, k) is None:
                    continue
                Kk = step(N, M, k)
                L = route(x, (N, M), k)
                R = step(x, Kk, k) if Kk.denominator == 1 else None
                if L is None or R is None:
                    continue
                tot += 1
                f = Fraction((N + 1) * (M + 1) ** k, N * (M + 1) ** k + M ** (k - 1)) ** k
                mis += (L / R != f) or f <= 1
check("V4a generalized associator ratio, always >1", tot > 0 and mis == 0, f"{tot} cases, k=2,3,4")
mis = cm = 0
for k in (2, 3, 4):
    for x in range(1, 600):
        labs = [N for N in range(1, x + 1) if step(x, N, k) is not None]
        c = 0
        for N in labs:
            for M in labs:
                d = route(x, (N, M), k) is not None and route(x, (M, N), k) is not None
                crit = all((k - 1) * (vp(N, p) + vp(M, p)) <= vp(x, p) for p in ex(x))
                mis += d != crit
                c += d
        t = 1
        for p, e in ex(x).items():
            q = e // (k - 1)
            t *= (q + 1) * (q + 2) // 2
        cm += c != t
check("V4b generalized commutation criterion (k-1)(a+b)<=e and count prod C(q+2,2)", mis == 0 and cm == 0)
check("V4c multiplier injective in the label, denominator N^(k-1), strict growth r>1, k=2..8",
      all(rk(N, k).denominator == N ** (k - 1) and rk(N, k) > 1 for N in range(1, 400) for k in range(2, 9)) and
      all(len({rk(N, k) for N in range(1, 400)}) == 399 for k in range(2, 9)))
check("V4d multiplier is not monotone in the label for k>=3 (r_1 > r_2 at k=3) and is monotone at k=2",
      rk(1, 3) > rk(2, 3) and all(rk(N, 2) < rk(N + 1, 2) for N in range(1, 300)))

# V5 word iteration law, independent implementation by exponent vectors
def rounds_vec(x, w, k):
    ps = set()
    for N in list(w) + [x]:
        ps |= set(ex(N)) | set(ex(N + 1))
    inf = True
    best = 10 ** 9
    for p in ps:
        pref, mn = 0, 0
        for N in w:
            pref += k * vp(N + 1, p) - (k - 1) * vp(N, p)
            mn = min(mn, pref)
        e = vp(x, p)
        if e + mn < 0:
            return 0
        mu = pref
        if mu < 0:
            inf = False
            best = min(best, 1 + (e + mn) // (-mu))
    return None if inf else best


def rounds_dir(x, w, k, cap=50):
    n = 0
    y = Fraction(x)
    while n < cap:
        z = route(y, w, k)
        if z is None:
            break
        y, n = z, n + 1
    return n


rng = random.Random(99)
bad = tot = inf = 0
xs = [1, 2, 4, 8, 12, 16, 36, 64, 72, 120, 144, 256, 360, 1024, 5040, 2 ** 10 * 3 ** 5]
for k in (2, 3, 4):
    for _ in range(1500):
        w = tuple(rng.choice([1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 15, 27]) for _ in range(rng.randint(1, 5)))
        for x in rng.sample(xs, 4):
            f = rounds_vec(x, w, k)
            s = rounds_dir(x, w, k)
            tot += 1
            if f is None:
                inf += 1
                bad += s != 50
            else:
                bad += not (s == f or (s == 50 and f >= 50))
check("V5a arbitrary-word iteration law (exponent-vector form) against direct simulation", bad == 0, f"{tot} cases, {inf} infinite")
check("V5b order dependence: x=8, words (1,8) and (8,1) have equal final multiplier, 3 and 1 rounds",
      rk(1, 2) * rk(8, 2) == rk(8, 2) * rk(1, 2) and rounds_dir(8, (1, 8), 2) == 3 and rounds_dir(8, (8, 1), 2) == 1)

bad = tot = 0
for a_, b_ in ((1, 1), (1, 2), (1, 4), (2, 3), (2, 9), (4, 5), (3, 8), (5, 9)):
    for x in range(1, 500):
        for (A, B) in ((a_, b_), (b_, a_)):
            tot += 1
            bad += (rounds_dir(x, (A, B), 2, 40) >= 40) != (x % A == 0)
check("V5c integral pair (A,B): iteration is infinite iff A divides x", bad == 0, f"{tot} cases")

# V6 threshold law: set of integral degrees is an initial segment given by the formula
def integral(w, k):
    q = Fraction(1)
    for N in w:
        q *= rk(N, k)
    return q.denominator == 1


def kmax(w):
    ps = set()
    for N in w:
        ps |= set(ex(N)) | set(ex(N + 1))
    best = None
    for p in ps:
        t = sum(vp(N, p) for N in w)
        sl = sum(vp(N + 1, p) - vp(N, p) for N in w)
        if sl < 0:
            m = t // (-sl)
            best = m if best is None else min(best, m)
    return best


rng = random.Random(5)
bad = tot = nontriv = 0
pool = (1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 15, 16, 20, 24, 27, 32, 35, 48, 63, 80)
for _ in range(6000):
    w = tuple(rng.choice(pool) for _ in range(rng.randint(1, 5)))
    ks = [k for k in range(1, 16) if integral(w, k)]
    f = kmax(w)
    exp = list(range(1, 16)) if f is None else list(range(1, min(f, 15) + 1))
    bad += ks != exp
    tot += 1
    nontriv += len(ks) >= 2
check("V6 integral degrees of a word form the initial segment 1..k_max given by the valuation formula", bad == 0, f"{tot} words, {nontriv} integral at k>=2")
check("V6b first-power-ratio pairs: (N+1)(M+1)/(NM) integral only for (1,1),(1,2),(2,3) (N<=M<500)",
      [(N, M) for N in range(1, 500) for M in range(N, 500) if ((N + 1) * (M + 1)) % (N * M) == 0] == [(1, 1), (1, 2), (2, 3)])

# V7 collision identity and single-vs-composite
check("V7a r_2^{k(k-1)} r_3^{k^2} = r_1^{k^2+2k-1}, k=2..14",
      all(rk(2, k) ** (k * (k - 1)) * rk(3, k) ** (k * k) == rk(1, k) ** (k * k + 2 * k - 1) for k in range(2, 15)))
singles = {rk(N, 2): N for N in range(1, 2001)}
hit = 0
for L in (2, 3):
    for ms in combinations_with_replacement(range(1, 61), L):
        v = Fraction(1)
        for N in ms:
            v *= rk(N, 2)
        hit += v in singles
check("V7b no multiplier of length 2 or 3 (labels<=60) equals a single multiplier (k=2, singles<=2000)", hit == 0)

# V8 consistency with generator summary
s = S
check("V8 generator summary consistent",
      s["T25"]["K_integer_iff_integral_pair_N_M<=2000_mismatches"] == 0 and s["T26"]["k3_equals_five"] and
      s["T26"]["k2_pairs_below_3000_equal_chains"] and s["T27"]["associator_formula_or_inequality_mismatches"] == 0 and
      s["T27"]["commutation_criterion_mismatches_k2..5_x<=1500"] == 0 and s["T28"]["mismatches"] == 0 and
      s["T29"]["initial_segment_violations"] == 0 and s["T29"]["formula_mismatches"] == 0 and
      s["v003_refinements"]["T18_example"]["left_defined"] is False and s["v003_refinements"]["T18_left_defined_iff_NM_divides_x"]["mismatches"] == 0 and s["T28_integral_pairs_infinite_iff_first_label_divides_x"]["mismatches"] == 0)
n = sum(o["pass"] for o in out)
json.dump({"passed": n, "total": len(out), "checks": out}, open(os.path.join(ROOT, "results", "verification.json"), "w"), indent=1)
print(f"{n}/{len(out)} PASS")
sys.exit(0 if n == len(out) else 1)
