"""AXA-I v004 - Comparative axiomatic regimes of positive-integer nesting.
    python scripts/run_axa4.py      (about 2 minutes; standard library only)"""
import csv, json, math, os, random, sys, time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from axa4_common import *

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
S = {"release": "AXA-I v004"}
T0 = time.time()


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


ROOTS = [(1, 1), (1, 2), (2, 3), (4, 5)]

# ---------------------------------------------------------------- v003 refinements (CORRECTIONS.md)
c = {}
# T18: the hypotheses M|N, N|x, (N perp M)|x do not make the left parenthesization defined
c["T18_example"] = {"x": 18, "N": 2, "M": 2, "N_perp_M": perp(2, 2), "divides_x": 18 % perp(2, 2) == 0,
                    "x_perp_N": perp(18, 2), "left_defined": perp(perp(18, 2), 2) is not None}
cnt = bad = 0
for x in range(1, 3001):
    for N in divisors(x):
        for M in divisors(N):
            K = N * (M + 1) ** 2 // M
            if x % K == 0:
                cnt += 1
                if perp(perp(x, N), M) is None:
                    bad += 1
c["T18_listed_hypotheses_triples_x<=3000"] = {"satisfy_listed_hypotheses": cnt, "left_side_undefined": bad}
# corrected T18: for M | N, (x perp N) perp M is defined iff N*M | x
bad = tot = 0
for x in range(1, 3001):
    for N in divisors(x):
        for M in divisors(N):
            tot += 1
            bad += (perp(perp(x, N), M) is not None) != (x % (N * M) == 0)
c["T18_left_defined_iff_NM_divides_x"] = {"triples": tot, "mismatches": bad}
# T20: N, M | x does not make either order admissible
cnt = bad = 0
for x in range(1, 3001):
    for N in divisors(x):
        for M in divisors(x):
            cnt += 1
            if perp(perp(x, N), M) is None:
                bad += 1
c["T20_ordered_label_pairs_dividing_x_x<=3000"] = {"pairs": cnt, "not_admissible": bad,
                                                 "example": {"x": 4, "labels": [2, 4], "admissible": run_word(4, (2, 4)) is not None}}
# T24: the standard axiom "1 is not a successor" holds on all of Z+; unique predecessor-free state does not
c["T24"] = {"k": {str(k): {"1_has_predecessor": any(2 ** k * y == 1 for y in range(1, 100)),
                           "states_without_predecessor_x<=1000": sum(1 for x in range(1, 1001) if x % 2 ** k)}
                  for k in (2, 3, 4)}}
S["v003_refinements"] = c

# ---------------------------------------------------------------- T25 integral pairs <=> integer K; conserved quantity
mism = 0
for N in range(1, 2001):
    for M in range(1, 2001):
        if (K_value(N, M).denominator == 1) != integral_pair(N, M):
            mism += 1
rows = []
chk = {"K_invariant": True, "linear_recurrence": True, "gcd_divides_K_plus_2": True, "ascent_integral": True}
for rt in ROOTS:
    Kv = K_value(*rt)
    seq = vieta_chain(rt, 10 ** 60)
    for i, (a, b) in enumerate(seq):
        if K_value(a, b) != Kv:
            chk["K_invariant"] = False
        if i + 2 < len(seq) and seq[i + 1][1] != Kv * b - a - 2:
            chk["linear_recurrence"] = False
        if not integral_pair(a, b):
            chk["ascent_integral"] = False
        Mp = (b + 1) ** 2 // a
        if (K_value(a, b) + 2) % math.gcd(a, Mp):
            chk["gcd_divides_K_plus_2"] = False
    ratio = seq[-1][1] / seq[-2][1]
    lam = (float(Kv) + math.sqrt(float(Kv) ** 2 - 4)) / 2
    rows.append((str(rt), int(Kv), " ".join(str(a) for a, _ in seq[:10]), len(seq), f"{ratio:.9f}", f"{lam:.9f}"))
write_csv("vieta_chains.csv", ["root", "K", "first ten terms", "terms computed (< 1e60)", "last ratio a(n+1)/a(n)", "(K+sqrt(K^2-4))/2"], rows)
# the values of K at all minimal pairs (M <= N+2)
roots_found = {(N, M): K_value(N, M) for N in range(1, 2001) for M in range(N, min(N + 3, 2001)) if integral_pair(N, M)}
S["T25"] = {"K_integer_iff_integral_pair_N_M<=2000_mismatches": mism, **chk,
            "minimal_pairs_with_M<=N+2": {str(k): int(v) for k, v in roots_found.items()},
            "chain_terms_below_1e60": {str(rt): len(vieta_chain(rt, 10 ** 60)) for rt in ROOTS}}

# ---------------------------------------------------------------- T26 integral pairs in degree k
rows = []
cl = {}
for k in range(2, 9):
    B = 3000
    P = [(N, M) for N in range(1, B) for M in range(N, B) if math.gcd(N, M) == 1 and integral_pair(N, M, k)]
    cl[k] = P
    rows.append((k, B, len(P), " ".join(map(str, P)) if len(P) <= 12 else "first 8: " + " ".join(map(str, P[:8]))))
write_csv("integral_pairs_by_degree.csv", ["k", "search bound (N<=M<bound)", "number of pairs", "pairs"], rows)
chain_pairs = {p for rt in ROOTS for p in vieta_chain(rt, 3000)}
nested = all(set(cl[k + 1]) <= set(cl[k]) for k in range(2, 8))
five = [(1, 1), (1, 2), (2, 3), (3, 8), (8, 27)]
# proof of the cubic bound: every cubic pair divides (K+2)^3
Kbound = all(((K_value(N, M) + 2) ** 3).numerator % N == 0 and ((K_value(N, M) + 2) ** 3).numerator % M == 0 for N, M in five)
# the finite check of step 3: pairs on each chain below the bound (K+2)^3 whose labels both divide it
step3 = {}
for rt in ROOTS:
    Kv = int(K_value(*rt))
    Bd = (Kv + 2) ** 3
    step3[str(Kv)] = [p for p in vieta_chain(rt, Bd + 1) if Bd % p[0] == 0 and Bd % p[1] == 0 and integral_pair(*p, 3)]
mult = {"k_ge_4": {str(k): [(1, 1), (1, 2), (2, 3)] == cl[k] for k in range(4, 9)}}
S["T26"] = {"k2_pairs_below_3000_equal_chains": set(cl[2]) == chain_pairs, "k3_pairs": cl[3], "k3_equals_five": cl[3] == five,
            "k4_to_8_equal_three": mult, "nested_P_(k+1)_in_P_k": nested, "cubic_pairs_divide_(K+2)^3": Kbound,
            "step3_surviving_pairs_by_K": step3,
            "multipliers_of_the_three_pairs_all_k": all(
                r(1, k) ** 2 == 2 ** (2 * k) and r(1, k) * r(2, k) == 2 * 3 ** k and r(2, k) * r(3, k) == 3 * 2 ** (k + 1)
                for k in range(2, 30))}

# ---------------------------------------------------------------- T27 generalized elementary laws
g = {"strict_growth_N<=2000_k2..8": all(r(N, k) > 1 for N in range(1, 2001) for k in range(2, 9)),
     "identity_multiplier_only_empty_word": True}
# associator
tot = mis = eq = 0
for k in range(2, 6):
    for x in range(1, 2501):
        for N in divisors(x):
            if not admissible(x, N, k):
                continue
            for M in range(1, 40):
                if not admissible(N, M, k):
                    continue
                Kk = N * (M + 1) ** k // M ** (k - 1)
                a = perp(perp(x, N, k), M, k)
                b = perp(x, Kk, k)
                if a is None or b is None:
                    continue
                tot += 1
                eq += a == b
                f = Fraction((N + 1) * (M + 1) ** k, N * (M + 1) ** k + M ** (k - 1)) ** k
                mis += Fraction(a, b) != f or f <= 1
g["associator_cases"] = tot
g["associator_equal_cases"] = eq
g["associator_formula_or_inequality_mismatches"] = mis
# commutation criterion and count
mis = cmis = 0
for k in range(2, 6):
    for x in range(1, 1501):
        labs = [N for N in divisors(x) if admissible(x, N, k)]
        cnt = 0
        for N in labs:
            for M in labs:
                d = run_word(x, (N, M), k) is not None and run_word(x, (M, N), k) is not None
                crit = all((k - 1) * (val(N, p) + val(M, p)) <= val(x, p) for p in primes_of(x))
                mis += d != crit
                cnt += d
        t = 1
        for p in primes_of(x):
            q = val(x, p) // (k - 1)
            t *= (q + 1) * (q + 2) // 2
        cmis += cnt != t
g["commutation_criterion_mismatches_k2..5_x<=1500"] = mis
g["commuting_count_mismatches"] = cmis
# elementary cancellation: reduced denominator is N^(k-1)
g["reduced_denominator_is_N^(k-1)"] = all(r(N, k).denominator == N ** (k - 1) for N in range(1, 1500) for k in range(2, 7))
g["multiplier_injective_in_label_k2..6"] = all(len({r(N, k) for N in range(1, 1500)}) == 1499 for k in range(2, 7))
# multipliers need not be monotone for k >= 3? record (informational)
g["monotone_in_label"] = {str(k): all(r(N, k) < r(N + 1, k) for N in range(1, 500)) for k in range(2, 7)}
S["T27"] = g

# ---------------------------------------------------------------- T28 arbitrary-word iteration law
rng = random.Random(20261214)
tot = bad = inf = 0
xs = [1, 2, 4, 6, 8, 12, 16, 24, 36, 48, 64, 72, 96, 120, 144, 216, 256, 360, 720, 1024, 2310, 5040, 2 ** 12 * 3 ** 6, 7 ** 4 * 2 ** 6]
for k in (2, 3, 4):
    for _ in range(6000):
        L = rng.randint(1, 5)
        w = tuple(rng.choice([1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 20, 27]) for _ in range(L))
        for x in rng.sample(xs, 6):
            f = rounds_formula(x, w, k)
            s = rounds_sim(x, w, k, 60)
            tot += 1
            if f is None:
                inf += 1
                bad += s != 60
            else:
                bad += not (s == f or (s == 60 and f >= 60))
# the pair formula of v003 is the case l = 2
pair_bad = 0
for x in range(1, 200):
    for N in divisors(x):
        for M in range(1, 30):
            a = rounds_formula(x, (N, M), 2)
            b = rounds_sim(x, (N, M), 2, 60)
            pair_bad += not ((a is None and b == 60) or a == b or (b == 60 and a is not None and a >= 60))
S["T28"] = {"random_cases": tot, "predicted_infinite": inf, "mismatches": bad, "pair_case_mismatches": pair_bad}
# integral pairs: infinite iteration iff N | x (the domain invariant is D = N)
bad = tot = 0
pr = [p_ for rt in ROOTS for p_ in vieta_chain(rt, 2000)]
for (N, M) in pr:
    for x in range(1, 1501):
        for (a_, b_) in ((N, M), (M, N)):
            tot += 1
            inf_ = rounds_sim(x, (a_, b_), 2, 40) >= 40
            bad += inf_ != (x % a_ == 0)
S["T28_integral_pairs_infinite_iff_first_label_divides_x"] = {"cases": tot, "mismatches": bad}
ex = (18, (2, 2))
S["T28_order_dependence_example"] = {"word_a": [1, 8], "word_b": [8, 1], "x": 8,
                                      "D_a": word_data((1, 8), 2)[0], "D_b": word_data((8, 1), 2)[0],
                                      "same_rho": word_data((1, 8), 2)[1] == word_data((8, 1), 2)[1],
                                      "rounds_a": rounds_formula(8, (1, 8), 2), "rounds_b": rounds_formula(8, (8, 1), 2)}

# ---------------------------------------------------------------- T29 downward closure and threshold law
def kmax_formula(w):
    """None if infinite; else the largest k with rho_k(w) integral (formula); w a tuple of labels."""
    best = None
    for p in set().union(*[primes_of(N) | primes_of(N + 1) for N in w]):
        t = sum(val(N, p) for N in w)
        sl = sum(val(N + 1, p) - val(N, p) for N in w)
        if sl < 0:
            m = t // (-sl)
            best = m if best is None else min(best, m)
    return best


def integral_word(w, k):
    n = d = 1
    for N in w:
        n *= (N + 1) ** k
        d *= N ** (k - 1)
    return n % d == 0


rng2 = random.Random(7)
tot = bad_seg = bad_f = bad_inf = 0
dist = {}
for _ in range(100000):
    L = rng2.randint(1, 5)
    pool = (1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 15, 16, 20, 24, 27, 32, 35, 48, 63, 80) if rng2.random() < 0.7 else range(1, 81)
    w = tuple(rng2.choice(pool) for _ in range(L))
    ks = [k for k in range(1, 21) if integral_word(w, k)]
    kf = kmax_formula(w)
    tot += 1
    seg = ks == list(range(1, len(ks) + 1))
    bad_seg += not seg
    if kf is None:
        bad_inf += ks != list(range(1, 21))
        dist["inf"] = dist.get("inf", 0) + 1
    else:
        bad_f += (len(ks) != min(kf, 20))
        dist[str(kf)] = dist.get(str(kf), 0) + 1
pairs_k = []
for rt in ROOTS:
    for (a, b) in vieta_chain(rt, 3000):
        pairs_k.append((a, b, str(K_value(a, b)), "inf" if kmax_formula((a, b)) is None else kmax_formula((a, b))))
write_csv("kmax_integral_pairs.csv", ["N", "M", "K", "largest nesting degree with integral multiplier"], sorted(pairs_k))
S["T29"] = {"random_words": tot, "initial_segment_violations": bad_seg, "formula_mismatches": bad_f,
            "infinite_cases_mismatches": bad_inf, "kmax_distribution_sample": dist,
            "pairs_on_chains_below_3000": {f"{a},{b}": k for a, b, _, k in sorted(pairs_k) if k != 2}}
# pairs with infinite k_max: classical (N+1)(M+1)/(NM) integral
S["T29"]["first_power_ratio_pairs"] = [(N, M) for N in range(1, 400) for M in range(N, 400) if ((N + 1) * (M + 1)) % (N * M) == 0]

# ---------------------------------------------------------------- collision identity and atom checks (record only)
rows = []
ok = True
for k in range(2, 13):
    l = r(2, k) ** (k * (k - 1)) * r(3, k) ** (k * k)
    rr = r(1, k) ** (k * k + 2 * k - 1)
    ok &= l == rr
    rows.append((k, k * (k - 1), k * k, k * k + 2 * k - 1, str(l == rr)))
write_csv("collision_identity.csv", ["k", "exponent of r_2", "exponent of r_3", "exponent of r_1", "r_2^a r_3^b = r_1^c"], rows)
atoms = {}
for k in (2, 3, 4):
    singles = {r(N, k): N for N in range(1, 4001)}
    hits = []
    labs = range(1, 121)
    import itertools
    for L in (2, 3):
        for ms in itertools.combinations_with_replacement(labs, L):
            v = Fraction(1)
            for N in ms:
                v *= r(N, k)
            if v in singles:
                hits.append((ms, singles[v]))
    atoms[str(k)] = len(hits)
S["collision_identity_all_k<=12"] = ok
S["single_vs_composite_collisions"] = {"labels_<=120_lengths_2_3_singles_<=4000": atoms}

# ---------------------------------------------------------------- exploratory: integral triples
TRI = {}
rows = []
for k, L in ((2, 150), (3, 150), (4, 150), (5, 150), (6, 150), (4, 400), (6, 400)):
    res = []
    for a in range(1, L + 1):
        for b in range(a, L + 1):
            n1 = (a + 1) ** k * (b + 1) ** k
            d1 = (a * b) ** (k - 1)
            gg = math.gcd(n1, d1)
            n1 //= gg
            d1 //= gg
            for c in range(b, L + 1):
                if (n1 * (c + 1) ** k) % (d1 * c ** (k - 1)) == 0:
                    res.append((a, b, c))
    TRI[(k, L)] = set(res)
    def integ(*ls):
        n = d = 1
        for x in ls:
            n *= (x + 1) ** k
            d *= x ** (k - 1)
        return n % d == 0
    prim = [t for t in res if not (integ(t[0]) or integ(t[1]) or integ(t[2]) or integ(t[0], t[1]) or integ(t[0], t[2]) or integ(t[1], t[2]))]
    rows.append((k, L, len(res), len(prim), " ".join(map(str, prim[:8])), max(max(t) for t in prim) if prim else ""))
write_csv("integral_triples_exploratory.csv",
          ["k", "label bound", "unordered integral triples a<=b<=c", "of which no integral sub-word", "first indecomposable triples", "largest label among them"], rows)
# first-power-ratio triples: prod (1 + 1/N_i) an integer (the k-stable words of length 3), exact by finiteness
stable3 = []
for a in range(1, 4):
    for b in range(a, 4000):
        pnum = (a + 1) * (b + 1)
        qden = a * b
        gg = math.gcd(pnum, qden)
        pnum //= gg
        qden //= gg
        for dd in divisors(pnum):
            if (pnum + dd) % qden == 0:
                c = pnum // dd
                if c >= b and ((a + 1) * (b + 1) * (c + 1)) % (a * b * c) == 0:
                    stable3.append((a, b, c))
stable3 = sorted(set(stable3))
def integ2(ls, k=2):
    n = d = 1
    for x in ls:
        n *= (x + 1) ** k
        d *= x ** (k - 1)
    return n % d == 0
stable_prim = [t for t in stable3 if not any(integ2(sub) for sub in ((t[0],), (t[1],), (t[2],), (t[0], t[1]), (t[0], t[2]), (t[1], t[2])))]
S["stable_triples"] = {"integral_triples_k6_labels<=400_equal_stable_set": TRI[(6, 400)] == set(stable3), "integral_triples_k5_labels<=150_superset_of_stable": set(stable3) <= TRI[(5, 150)], "count_all": len(stable3), "all": stable3, "without_integral_subword": stable_prim}
S["exploratory_triples"] = [list(map(str, r_)) for r_ in rows]

S["seconds_total"] = round(time.time() - T0)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=str)
print(json.dumps(S, indent=1, default=str))
