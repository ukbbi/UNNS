"""Checks for MICS-I version 004 (intrinsic nesting realizability).  Exit code 1 if any check fails."""
import json, sys, time, random, itertools
from fractions import Fraction as F
from collections import Counter
from math import log2
from sympy import factorint, Matrix, ilcm, igcd
import mpmath as mp
from uns_labels import PRIMES, storm_labels, displacement, in_image, val
from planar4 import planar_threshold
from flats import flats
from labels import points
from tail import Tail
from mics2_core import Config, rank
from numeric import Qnorm

RESULTS = {}; ALL = True
def step(name):
    def deco(f):
        global ALL
        t = time.time()
        try:
            res = f(); ok = True
        except AssertionError as e:
            res = {"assertion": str(e)}; ok = False
        except Exception as e:
            res = {"error": repr(e)}; ok = False
        ALL &= ok; RESULTS[name] = {"pass": ok, "data": res}
        print(f"{name:34s} {'PASS' if ok else 'FAIL'}  {str(res)[:300]}  ({time.time()-t:.0f} s)", flush=True)
        return f
    return deco

def primes_of(A): return tuple(sorted({p for n in A for m in (n, n + 1) for p in factorint(m)}))
def rel(pts):
    M = Matrix([[1] * len(pts)] + [[p[c] for p in pts] for c in range(len(pts[0]))])
    ns = M.nullspace(); assert len(ns) == 1
    v = ns[0]; den = ilcm(*[x.q for x in v]); a = [int(x * den) for x in v]; g = igcd(*a)
    return [x // g for x in a]

@step("inverse_criterion")
def _():
    counts = {}
    for k in (1, 2, 3, 4, 5, 6, 7, 8):
        pr = PRIMES[:k]; counts[pr[-1]] = len(storm_labels(pr))
    pr = PRIMES; L = storm_labels(pr); assert len(L) == 1502 and max(L) == 1109496723125
    for n in L:
        w = displacement(n, pr); assert in_image(w, pr) is not None and in_image(w, pr) == n, n
    rnd = random.Random(1); hits = 0
    for _ in range(20000):
        w = tuple(rnd.choice([0, 0, 0, -1, -2, 2, 4, 1]) for _ in range(6))
        n = in_image(w, PRIMES[:6])
        if n:
            hits += 1; assert displacement(n, PRIMES[:6]) == w
        else:
            pass
    return {"labels_47": len(L), "largest": max(L), "counts_by_largest_prime": counts, "random_hits": hits}

@step("fresh_prime_rank_raising")
def _():
    rnd = random.Random(2); tested = 0
    for _ in range(300):
        A = rnd.sample(range(1, 400), rnd.randint(2, 6)); P = primes_of(A)
        p = rnd.choice([q for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59) if all(n % q and (n + 1) % q for n in A)])
        PP = tuple(sorted(set(P) | set(primes_of([p]))))
        rk = lambda S: rank([[x - y for x, y in zip(displacement(n, PP), displacement(S[0], PP))] for n in S[1:]]) if len(S) > 1 else 0
        assert rk(A + [p]) == rk(A) + 1; tested += 1
    return {"tested": tested}

def brute_levels(a):
    """exact minimum of V/rho over level vectors d >= 0, min d = 0, sum a_i d_i = 0, by enumerating the extreme rays of each ordering cell"""
    a = [F(x) for x in a]; best = None
    for s in itertools.permutations(range(4)):
        al = [a[i] for i in s]            # level of s[0] is 0
        rays = [(0, 0, 1), (0, 1, 1), (1, 1, 1)]
        cand = []
        for r in rays:
            if al[1] * r[0] + al[2] * r[1] + al[3] * r[2] == 0: cand.append(r)
        for r, t in itertools.combinations(rays, 2):
            x = sum(al[1 + j] * r[j] for j in range(3)); y = sum(al[1 + j] * t[j] for j in range(3))
            if x * y < 0: cand.append(tuple(F(r[j]) * abs(y) + F(t[j]) * abs(x) for j in range(3)))
        for d in cand:
            S = d[0] + d[1]; rho = S - d[2]
            if rho > 0:
                v = F(S) / 2 / rho
                best = v if best is None or v < best else best
    return best

@step("planar_formula")
def _():
    rnd = random.Random(3); n = 0; agree = 0; bounded = 0
    for _ in range(30000):
        a = [rnd.randint(-9, 9) for _ in range(3)]; a.append(-sum(a))
        if not all(a): continue
        n += 1
        f = planar_threshold(a); b = brute_levels(a)
        assert f == b, (a, f, b)
        if f is None:
            bounded += 1
            assert len({abs(x) for x in a}) == 1 and sorted(x > 0 for x in a) == [False, False, True, True], a
    assert bounded > 0
    # exhaustive: bounded relations with entries in [-9, 9] are exactly (1,1,-1,-1) up to order and sign
    for a in itertools.product(range(-9, 10), repeat=3):
        if not all(a) or sum(a) == 0: continue
        b = list(a) + [-sum(a)]
        if abs(b[3]) > 9: continue
        if brute_levels(b) is None:
            assert len({abs(x) for x in b}) == 1 and sorted(x > 0 for x in b) == [False, False, True, True], b
    # comparison with the exact exponents of the arrangement (Config) on random planar sets
    mism = 0; tested = 0
    for _ in range(300):
        W = [(rnd.randint(-6, 6), rnd.randint(-6, 6)) for _ in range(4)]
        if len(set(W)) < 4 or rank([[1, *w] for w in W]) != 3: continue
        pts = [list(w) for w in W]
        a = rel(pts)
        if not all(a): continue
        tested += 1
        q = Config(pts).exponents()[0]; f = planar_threshold(a)
        if q != f: mism += 1
    assert mism == 0
    return {"relations": n, "bounded_relations": bounded, "config_comparisons": tested, "mismatches": mism}

@step("collinear_triple_constant_curvature")
def _():
    mp.mp.dps = 40
    W = [(0, 0), (1, 0), (2, 0), (0, 1)]
    vals = [Qnorm(W, [1, 2, 1, 1], th) for th in [(0, 0), (3, -1), (-4, 2)]]
    assert all(v < mp.mpf(10) ** -30 for v in vals)
    return {"max_norm": float(max(vals))}

@step("rank2_census_primes_29")
def _():
    P = json.load(open("planes_29.json")); out = []
    for ls in P:
        pr = primes_of(ls); pts = points(ls, pr); assert len(pts[0]) == 2 and len(ls) == 4
        a = rel(pts); q = planar_threshold(a)
        T = Tail(pts); qt, k = T.critical_pair_exact()
        assert (q is None and qt is None) or q == qt
        assert sorted(x > 0 for x in a) == [False, False, True, True]
        qc, G, _, _ = Config(pts).exponents(); assert qc == q
        out.append({"labels": ls, "relation": a, "q": str(q), "k": k, "Gamma": str(G), "primes": list(pr)})
    json.dump(out, open("rank2_census_29.json", "w"))
    c = Counter(o["q"] for o in out)
    return {"planes": len(out), "thresholds": dict(c), "k": dict(Counter(o["k"] for o in out))}

@step("parallelograms")
def _():
    mp.mp.dps = 120
    rr = lambda m: F((m + 1) ** 2, m)
    sols = json.load(open("parallelograms_N15000.json")); res = []
    for a, b in sols:
        assert rr(a[0]) * rr(a[1]) == rr(b[0]) * rr(b[1])
        ls = sorted(set(a) | set(b)); pr = primes_of(ls); pts = points(ls, pr)
        assert len(pts[0]) == 2 and len(ls) == 4
        r_ = rel(pts); assert sorted(r_) == [-1, -1, 1, 1]
        qt, k = Tail(pts).critical_pair_exact(); assert qt is None
        mx = max(Qnorm(pts, [1] * 4, th) for th in [(0, 0), (6, 2), (-9, 3), (7, -12), (-15, -15)])
        res.append({"labels": ls, "max_Qnorm_sample": float(mx), "primes": list(pr)})
    return res

@step("pyramid_families")
def _():
    out = []
    for base, apex, exp in (([1, 3, 4, 9], [11, 13, 17], (F(3, 2), 2)), ([1, 4, 7, 49], [3, 11, 13], (F(3, 2), 3)), ([4, 32, 81, 450], [7, 13, 17], (F(3, 2), 1))):
        A = list(base)
        for p in apex:
            assert all(n % p and (n + 1) % p for n in A); A.append(p)
            pts = points(A, primes_of(A)); q, k = Tail(pts).critical_pair_exact()
            assert (q, k) == exp, (A, q, k)
            out.append((list(A), len(pts[0]), str(q), k))
    return out

@step("rank3_census_primes_13")
def _():
    if "--skip-rank3" in sys.argv: return {"skipped": True}
    pr = PRIMES[:6]; L = storm_labels(pr); assert len(L) == 68
    Fl = [sorted(L[i] for i in s) for s in flats(L, pr, 3) if len(s) >= 5]
    assert len(Fl) == 1843
    res = []
    for ls in Fl:
        pts = points(ls, primes_of(ls)); q, k = Tail(pts).critical_pair_exact()
        N = max(ls); r = 3
        assert float(q - 1) >= 0.5 / (r ** (r / 2) * (3 * log2(N + 1)) ** r)     # height bound with H <= 3 log2(N+1)
        res.append({"labels": ls, "q": str(q), "k": k})
    json.dump(res, open("rank3_census_13.json", "w"))
    return {"alphabets": len(res), "k": dict(Counter(o["k"] for o in res)), "k3_all_contain_1_4_7_49": all({1, 4, 7, 49} <= set(o["labels"]) for o in res if o["k"] == 3),
            "min_q": str(min(F(o["q"]) for o in res))}

print("all pass" if ALL else "FAILURES", flush=True)
json.dump(RESULTS, open("verify_mics_i_v004.json", "w"), indent=1, default=str)
sys.exit(0 if ALL else 1)
