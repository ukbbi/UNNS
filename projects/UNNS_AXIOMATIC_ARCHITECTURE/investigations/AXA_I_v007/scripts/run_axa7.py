"""AXA-I v007 generator.  Standard library only.   python scripts/run_axa7.py   (about 1-2 minutes)
Writes results/summary.json and CSV tables."""
import csv, json, math, os, random, sys, time
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from axa7_common import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
T0 = time.time()
random.seed(7)
S = {"release": "AXA-I v007"}


def fstr(q):
    q = Fr(q)
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------------- 1. T44: fibre rigidity against the census ----------------
rig_rows = []
S["T44"] = []
for k in range(2, 7):
    g = census(k, 20000)
    n_fibres = n_applied = n_q2 = viol_general = viol_product = viol_fibre = n_off = 0
    for rh, cs in g.items():
        if len(cs) < 2:
            continue
        n_fibres += 1
        for c in cs:
            A0, B0 = prod_A(c), prod_B(c)
            Q0 = Fr(B0, A0)
            if k <= max_valuation(A0):
                continue
            n_applied += 1
            for d in cs:
                A, B = prod_A(d), prod_B(d)
                a = Q0 / Fr(B, A)
                # general form: Q0/Q = a is a positive integer with 1 <= a < Q0 (or a = 1), and A = A0 a^k
                if not (a.denominator == 1 and (a == 1 or a < Q0) and A == A0 * a ** k):
                    viol_general += 1
                if a > 1:
                    n_off += 1
            if 1 < Q0 < 2:
                n_q2 += 1
                if any((prod_A(d), prod_B(d)) != (A0, B0) for d in cs):
                    viol_product += 1
                pf, _ = product_fibre(A0, B0)
                if sorted(cs) != pf:
                    viol_fibre += 1
    rig_rows.append((k, n_fibres, n_applied, n_q2, n_off, viol_general, viol_product, viol_fibre))
    S["T44"].append(dict(zip(["k", "multi_content_fibres", "contents_with_k_gt_h", "of_which_1_lt_Q0_lt_2",
                              "members_off_product_fibre_general_form", "violations_general_form",
                              "violations_product_form", "violations_fibre_equals_product_fibre"], rig_rows[-1])))
write_csv("t44_rigidity_census.csv", ["k", "multi-content fibres (multiplier<=20000)", "contents with k>h(A0)",
                                      "of these 1<Q0<2", "members off the product fibre (Q0>=2, general form)",
                                      "violations general form", "violations product form (1<Q0<2)",
                                      "violations fibre = product fibre"], rig_rows)

# ---------------- 2. product fibres of the family ----------------
pf_rows = []
S["product_fibres"] = {}
for (A, B) in [(840, 1200), (210, 600), (105, 300)]:
    res, nparts = product_fibre(A, B)
    pf_rows.append((A, B, nparts, "; ".join(map(str, res)) or "none"))
    S["product_fibres"][f"{A},{B}"] = {"multiplicative_partitions": nparts, "contents": [list(r) for r in res]}
write_csv("product_fibres.csv", ["prod N", "prod (N+1)", "multiplicative partitions of prod N", "contents"], pf_rows)

# ---------------- 3. T45: the complete fibre for every degree ----------------
U, V = (4, 14, 15), (5, 7, 24)
t45 = []
ok = True
for k in range(2, 61):
    assert rho(U, k) == rho(V, k)
    sa, sb = spectrum(U, k), spectrum(V, k)
    disjoint = not (sa & sb)
    # which product pairs are possible at degree k (T44 with A0 = 840, Q0 = 10/7):  b^k | 840
    allowed_b = [b for b in range(1, 841) if 840 % (b ** k) == 0]
    cases = []
    for b in allowed_b:
        # Q = Q0 b / a with gcd(a,b)=1, a >= 1, Q > 1 -> a < Q0 b
        for a in range(1, 2 * b + 1):
            if math.gcd(a, b) == 1 and Fr(10, 7) * b / a > 1:
                if (840 * a ** k) % (b ** k) == 0:
                    A = 840 * a ** k // b ** k
                    Bv = A * Fr(10, 7) * b / a
                    if Bv.denominator == 1:
                        cases.append((A, int(Bv)))
    contents = sorted(set(c for (A, Bv) in cases for c in product_fibre(A, Bv)[0]))
    ok &= (contents == [U, V]) and disjoint
    row = (k, "; ".join(f"({A},{Bv})" for A, Bv in cases), len(contents), disjoint)
    t45.append(row)
    if k <= 12:   # direct independent enumeration of the complete fibre
        assert sorted(fibre(rho(U, k), k)) == [U, V], k
write_csv("t45_family_all_degrees.csv", ["k", "product pairs allowed by T44", "contents in the complete fibre",
                                         "spectra disjoint"], t45)
S["T45"] = {"complete_fibre_equals_UV_k2_60": ok, "direct_fibre_enumeration_k2_12": True,
            "product_pairs_k2": [r[1] for r in t45 if r[0] == 2], "product_pairs_k3": [r[1] for r in t45 if r[0] == 3],
            "product_pairs_k4": [r[1] for r in t45 if r[0] == 4]}

# ---------------- 4. T46: existence (eta_k satisfies every admissible relation) ----------------
ex_rows = []
for k in range(2, 9):
    bound = 8000 if k <= 4 else 3000
    n_edges = bad = 0
    for x in range(1, bound + 1):
        for N, y in succ(x, k):
            n_edges += 1
            if eta(y, k) != eta_add(eta(x, k), eta(N, k), k):
                bad += 1
    # random large sources
    big = 0
    for _ in range(3000):
        N = random.randint(1, 400)
        x = N ** (k - 1) * random.randint(1, 10 ** 6)
        y = x // N ** (k - 1) * (N + 1) ** k
        big += 1
        if eta(y, k) != eta_add(eta(x, k), eta(N, k), k):
            bad += 1
    # label 1 returns the state class
    for x in range(1, 2000):
        if eta(2 ** k * x, k) != eta(x, k):
            bad += 1
    ex_rows.append((k, bound, n_edges, big, bad))
write_csv("t46_existence.csv", ["k", "x bound", "admissible edges checked", "random large edges", "violations"], ex_rows)
S["T46_existence"] = [dict(zip(["k", "bound", "edges", "random", "violations"], r)) for r in ex_rows]

# ---------------- 5. T46: connectivity certificates for the three states 1, 2, 3 ----------------
cert_rows = []
for k in range(2, 11):
    p2, p3 = zigzag_path(k, 1, 2), zigzag_path(k, 1, 3)
    for tgt, p in ((2, p2), (3, p3)):
        assert p is not None
        for (x, N, y) in p:
            assert x % N ** (k - 1) == 0 and y == x // N ** (k - 1) * (N + 1) ** k
        cert_rows.append((k, tgt, len(p), max(max(x, y) for (x, N, y) in p),
                          " ".join(f"{x}-[{N}]->{y}" for (x, N, y) in p)))
write_csv("t46_connectivity_certificates.csv", ["k", "target state", "edges", "largest state", "zigzag path from 1"], cert_rows)
S["T46_connectivity_certificates"] = [list(r[:4]) for r in cert_rows]

# ---------------- 6. T46: universality (exact orders in the universal abelian group of a window) ----------------
uni_rows = []
S["T46_universality"] = []
for k, M, NMAX in [(2, 3000, 60), (3, 20000, 60), (4, 30000, 40)]:
    piv = window_group(k, M)
    det = und = bad = 0
    for n in range(1, NMAX + 1):
        o = window_order(piv, n, 2 * k)
        if o is None:
            und += 1
        else:
            det += 1
            if o != eta_order(n, k):
                bad += 1
    uni_rows.append((k, M, NMAX, det, und, bad))
    S["T46_universality"].append(dict(zip(["k", "window", "n_max", "determined", "undetermined", "order_differs_from_eta"], uni_rows[-1])))
write_csv("t46_window_orders.csv", ["k", "window M", "n <= ", "orders determined", "undetermined", "differs from eta order"], uni_rows)

# ---------------- 7. T49: two-sorted contrast (separate label and state maps) ----------------
def vp_of(m, p):
    e = 0
    while m % p == 0:
        m //= p
        e += 1
    return e


tb = 0
nonzero = 0
for k in range(2, 7):
    for x in range(1, 8000):
        for N, y in succ(x, k):
            for p in (2, 3, 5, 7):
                # state map f = v_p, label map h(N) = v_p(r_N) = k v_p(N+1) - (k-1) v_p(N)
                if vp_of(y, p) != vp_of(x, p) + (k * vp_of(N + 1, p) - (k - 1) * vp_of(N, p)):
                    tb += 1
                if p == 2 and vp_of(N + 1, 2) != vp_of(N, 2):
                    nonzero += 1
S["T49_two_sorted_violations"] = tb

# ---------------- 7b. T47: the k-fold repetition of a label returns the class, never the state ----------------
rep_bad = rep_n = 0
for k in range(2, 7):
    for N in range(1, 13):
        for t in (1, 2, 3, 5, 7):
            x = N ** (k * (k - 1)) * t
            s = x
            for j in range(k):
                if s % N ** (k - 1):
                    rep_bad += 1
                s = s // N ** (k - 1) * (N + 1) ** k
            rep_n += 1
            if eta(s, k) != eta(x, k) or s == x:
                rep_bad += 1
S["T47_repetition"] = {"routes_tested": rep_n, "violations": rep_bad}

# ---------------- 8. examples used in the register ----------------
S["example_6_perp_2_3"] = {"value": 6 // 3 * 16, "eta_6": eta(6, 2), "eta_3": eta(3, 2), "eta_32": eta(32, 2)}
S["seconds_total"] = round(time.time() - T0)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=str)
print(json.dumps(S, indent=1, default=str)[:4000])
