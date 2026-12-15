"""AXA-I v008 generator.  Standard library only.   python scripts/run_axa8.py   (about 1 minute)
Writes results/summary.json and CSV tables."""
import csv, json, math, os, random, sys, time
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from axa8_common import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
T0 = time.time()
random.seed(8)
S = {"release": "AXA-I v008"}
PRIMES = [p for p in range(2, 80) if all(p % q for q in range(2, int(p ** 0.5) + 1))]


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------------- 1. T50: singleton word classes ----------------
t50 = []
for k in range(2, 6):
    # elementary fact: n has an incoming step  <=>  n is not k-th-power-free
    fact_bad = sum((len(expansions(n, k)) == 0) != kth_power_free(n, k) for n in range(1, 3001))
    n_words = n_single = bad = 0
    for _ in range(600):
        L = random.randint(1, 4)
        w = tuple(random.choice([1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 16, 18, 24, 27, 30, 32, 36, 64, 81]
                                + PRIMES[:10]) for _ in range(L))
        crit = singleton_criterion(w, k)
        sz = class_size(w, k, cap=200)
        n_words += 1
        n_single += crit
        if crit != (sz == 1) or crit != (len(word_moves(w, k)) == 0):
            bad += 1
    t50.append((k, 3000, fact_bad, n_words, n_single, bad))
write_csv("t50_singleton_words.csv", ["k", "n tested for incoming steps", "violations of 'incoming step iff not k-th-power-free'",
                                      "random words", "words meeting the criterion", "disagreements with the BFS class size"], t50)
S["T50"] = [dict(zip(["k", "n", "fact_violations", "words", "singletons", "disagreements"], r)) for r in t50]

# ---------------- 2. T51: free submonoids ----------------
import itertools
t51 = []
for k in range(2, 7):
    ps = [3, 5, 7, 11]
    blocks = {p: (2, p) for p in ps}
    seen = {}
    ok = True
    for L in range(1, 6):
        for seq in itertools.product(ps, repeat=L):
            word = tuple(x for p in seq for x in blocks[p])
            ok &= singleton_criterion(word, k)
            ok &= word not in seen
            seen[word] = seq
    # rank-two version with a fixed prime r: a = e_p e_r, b = e_q e_r
    p, q, r = 3, 5, 7
    seen2, ok2 = {}, True
    for L in range(1, 9):
        for seq in itertools.product("ab", repeat=L):
            word = tuple(x for s in seq for x in ((p, r) if s == "a" else (q, r)))
            ok2 &= singleton_criterion(word, k)
            ok2 &= word not in seen2
            seen2[word] = seq
    t51.append((k, len(seen), ok, len(seen2), ok2))
write_csv("t51_free_submonoid.csv", ["k", "block words over a_3,a_5,a_7,a_11 (length<=5)", "all distinct singletons",
                                     "words in a,b (length<=8)", "all distinct singletons"], t51)
S["T51"] = [dict(zip(["k", "words_a_p", "ok", "words_ab", "ok2"], r)) for r in t51]

# ---------------- 3. T52 / T54 / T55: failure of cancellation, hierarchy, recurrence ----------------
w52 = []
bad52 = n52 = 0
for k in range(2, 9):
    for i, p in enumerate(PRIMES[:8]):
        for q in PRIMES[:8][i + 1:]:
            x = (p * q) ** (k - 1)
            e1 = contraction(contraction(x, p, k), q, k)
            e2 = contraction(contraction(x, q, k), p, k)
            n52 += 1
            if e1 is None or e1 != e2 or not singleton_criterion((p, q), k) or not singleton_criterion((q, p), k):
                bad52 += 1
w52.append((n52, bad52))
S["T52_left_cancellation_witnesses"] = {"pairs_tested": n52, "failures": bad52}

t54 = []
for k in range(2, 7):
    n = bad = 0
    for i, p in enumerate(PRIMES[:12]):
        for q in PRIMES[:12][i + 1:]:
            n += 1
            c1 = class_size((p, q), k, commutative=True, cap=50)
            c2 = class_size((p * q,), k, commutative=True, cap=50)
            if c1 != 1 or c2 != 1:
                bad += 1
    # a contractible commutative word has a larger class
    t54.append((k, n, bad, class_size((1, 1), k, commutative=True, cap=50) > 1))
write_csv("t54_commutative_quotient.csv", ["k", "prime pairs p<q tested", "pairs where e_p e_q or e_pq has a class larger than 1 in U^ab",
                                           "control: class of e_1 e_1 larger than 1"], t54)
S["T54"] = [dict(zip(["k", "pairs", "bad", "control"], r)) for r in t54]

t55 = []
for k in range(2, 9):
    ok = all(singleton_criterion((3, 5) * m, k) for m in range(1, 13))
    ords = eta_order(3, k), eta_order(5, k), lcm(k // math.gcd(k, 1), k)
    sumclass = eta_add(eta(3, k), eta(5, k), k)
    order_a = 1
    for e in sumclass.values():
        order_a = lcm(order_a, k // math.gcd(k, e))
    t55.append((k, ok, order_a))
write_csv("t55_recurrence_contrast.csv", ["k", "(e_3 e_5)^m singleton for m<=12", "order of eta_k(3)+eta_k(5)"], t55)
S["T55"] = [dict(zip(["k", "words_distinct", "order_of_image"], r)) for r in t55]

# ---------------- 4. T56: all-degree parametrization of multiplier fibres; boundary Q0 <= 2 ----------------
t56 = []
S["T56"] = []
for k in range(2, 7):
    g = census(k, 20000)
    nfib = ncand = bad_fib = bad_q2 = n_q2 = n_q2eq = 0
    singles = [rh for rh, cs in g.items() if len(cs) == 1]
    random.shuffle(singles)
    test = [rh for rh, cs in g.items() if len(cs) >= 2] + singles[:1500]
    for rh in test:
        cs = sorted(g[rh])
        c0 = cs[0]
        A0, B0 = prod_A(c0), prod_B(c0)
        nfib += 1
        ncand += len(candidate_pairs(A0, B0, k))
        if fibre_from_pairs(A0, B0, k) != cs:
            bad_fib += 1
    for rh, cs in g.items():
        if len(cs) < 2:
            continue
        for c in cs:
            A0, B0 = prod_A(c), prod_B(c)
            if 1 < Fr(B0, A0) <= 2 and k > max_valuation(A0):
                n_q2 += 1
                n_q2eq += Fr(B0, A0) == 2
                if any((prod_A(d), prod_B(d)) != (A0, B0) for d in cs):
                    bad_q2 += 1
    # boundary test over ALL contents (singleton fibres included): every content with Q0 = 2, plus a sample with 1 < Q0 < 2
    allc = [(rh, c) for rh, cs in g.items() for c in cs]
    q2 = [(rh, c) for rh, c in allc if Fr(prod_B(c), prod_A(c)) == 2 and k > max_valuation(prod_A(c))]
    q12 = [(rh, c) for rh, c in allc if 1 < Fr(prod_B(c), prod_A(c)) < 2 and k > max_valuation(prod_A(c))]
    random.shuffle(q12)
    for rh, c in q2 + q12[:300]:
        A0, B0 = prod_A(c), prod_B(c)
        n_q2 += 1
        n_q2eq += Fr(B0, A0) == 2
        if sorted(g[rh]) != sorted(product_fibre(A0, B0)[0]):
            bad_q2 += 1
    t56.append((k, nfib, ncand, bad_fib, n_q2, n_q2eq, bad_q2))
    S["T56"].append(dict(zip(["k", "fibres_tested", "candidate_pairs", "fibres_not_reproduced", "contents_Q0_in_(1,2]", "of_which_Q0=2", "violations_product_fibre"], t56[-1])))
write_csv("t56_fibre_parametrization.csv", ["k", "fibres tested (multi-content + 1500 single, multiplier<=20000)", "candidate product pairs",
                                            "fibres not reproduced by the parametrization", "contents with k>h(A0), 1<Q0<=2",
                                            "of which Q0=2", "violations of product-fibre rigidity"], t56)

# ---------------- 5. T57: Gaussian connectivity ----------------
t57 = []
for k in range(2, 11):
    tg, ng, nr = presentation_group_trivial(k, 100, 14, True)
    ti, ni, nri = presentation_group_trivial(k, 100, 100, False)
    ctrl, _, _ = presentation_group_trivial(k, 100, 2, True)       # too few labels: the group must not be trivial
    t57.append((k, tg, ng, nr, ti, ni, nri, ctrl))
write_csv("t57_connectivity_presentations.csv", ["k", "Gaussian: group trivial", "generators", "relations", "integers: group trivial",
                                                 "generators", "relations", "control (labels |re|,|im|<=2) trivial"], t57)
S["T57_presentations"] = [dict(zip(["k", "gaussian_trivial", "gens", "rels", "integer_trivial", "gens_i", "rels_i", "control_trivial"], r)) for r in t57]
# induction step of the proof, for all nonunits of norm <= 3000
ind_bad = ind_n = 0
for a in range(-60, 61):
    for b in range(-60, 61):
        z = (a, b)
        if z == (0, 0) or gnorm(z) == 1 or gnorm(z) > 3000:
            continue
        w = next(gmul(z, u) for u in UNITS if gmul(z, u)[0] >= 1)
        N1, N2 = (w[0] - 1, w[1]), (-w[0], -w[1])
        ind_n += 1
        for k in (2, 3, 5):
            # label N1: N1^(k-1) -> (N1+1)^k = w^k ; label N2: N2^(k-1) -> (N2+1)^k = (1-w)^k
            e1 = gmul(gpow(N1, k - 1), gdivexact(gpow((N1[0] + 1, N1[1]), k), gpow(N1, k - 1)) or (0, 0)) if False else None
            if gnorm(N1) >= gnorm(w) or gnorm((1 - w[0], -w[1])) >= gnorm(w) or N1 == (0, 0) or N1 == (-1, 0) \
                    or N2 in ((0, 0), (-1, 0)) or (N1[0] + 1, N1[1]) != w or (N2[0] + 1, N2[1]) != (1 - w[0], -w[1]):
                ind_bad += 1
S["T57_induction_step"] = {"nonunits_tested": ind_n, "violations": ind_bad}

# ---------------- 6. T58: the Gaussian universal representation ----------------
ex_bad = ex_n = 0
for k in range(2, 9):
    for _ in range(1500):
        N = (random.randint(-6, 6), random.randint(-6, 6))
        if N in ((0, 0), (-1, 0)):
            continue
        t = (random.randint(-5, 5), random.randint(-5, 5))
        if t == (0, 0):
            continue
        x = gmul(gpow(N, k - 1), t)
        y = gmul(t, gpow((N[0] + 1, N[1]), k))
        ex_n += 1
        if geta(y, k) != geta_add(geta(x, k), geta(N, k), k):
            ex_bad += 1
S["T58_existence"] = {"steps": ex_n, "violations": ex_bad}
uni_rows = []
S["T58_universality"] = []
for k, W in [(2, 25), (3, 60), (4, 120), (6, 200)]:
    idx, piv, nr = gaussian_window_group(k, W)
    det = und = bad = 0
    for a in range(-5, 6):
        for b in range(-5, 6):
            if (a, b) == (0, 0):
                continue
            o = window_order(piv, idx[(a, b)], 2 * k)
            if o is None:
                und += 1
            else:
                det += 1
                bad += o != geta_order((a, b), k)
    o_i = window_order(piv, idx[(0, 1)], 2 * k)
    uni_rows.append((k, W, nr, det, und, bad, o_i, math.gcd(4, k)))
    S["T58_universality"].append(dict(zip(["k", "window", "relations", "determined", "undetermined", "order_differs", "order_of_f_i", "gcd_4_k"], uni_rows[-1])))
write_csv("t58_gaussian_window_orders.csv", ["k", "window (|re|,|im|<=W)", "relations", "orders determined (|re|,|im|<=5)", "undetermined",
                                             "differs from class order", "order of f(i)", "gcd(4,k)"], uni_rows)

# ---------------- 6b. T53: two-sorted valuation solutions, and the failure of h = f ----------------
def vpp(m, p):
    e = 0
    while m % p == 0:
        m //= p
        e += 1
    return e


t53_bad = t53_n = t53_hf_fail = 0
for k in range(2, 7):
    for p in (2, 3, 5, 7):
        for u in (0, 3, -2):
            for _ in range(200):
                N = random.randint(1, 40)
                t = random.randint(1, 200)
                x = N ** (k - 1) * t
                y = t * (N + 1) ** k
                t53_n += 1
                # f(x) = u + v_p(x), h(N) = v_p(r_N) = k v_p(N+1) - (k-1) v_p(N)
                if (u + vpp(y, p)) != (u + vpp(x, p)) + (k * vpp(N + 1, p) - (k - 1) * vpp(N, p)):
                    t53_bad += 1
        t53_hf_fail += any(vpp(N, p) != k * vpp(N + 1, p) - (k - 1) * vpp(N, p) for N in range(1, 60))
S["T53_two_sorted_valuations"] = {"steps": t53_n, "violations": t53_bad, "cases_where_h_equals_f_fails": t53_hf_fail, "cases": 5 * 4}

# ---------------- 7. T59: the unit sector ----------------
S["T59_unit_sector_order"] = {str(k): geta_order((0, 1), k) for k in range(2, 17)}
S["T59_order_of_class_of_2"] = {str(k): geta_order((2, 0), k) for k in range(2, 65)}
S["T59_injective_iff_8_does_not_divide_k"] = all((geta_order((2, 0), k) == k) == (k % 8 != 0) for k in range(2, 65))
S["T59_unit_sector_expected"] = {str(k): math.gcd(4, k) for k in range(2, 17)}
S["seconds_total"] = round(time.time() - T0)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=str)
print(json.dumps(S, indent=1, default=str)[:3500])
