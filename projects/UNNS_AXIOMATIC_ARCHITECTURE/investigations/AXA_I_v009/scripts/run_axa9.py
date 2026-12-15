"""AXA-I v009 generator.  Standard library only.   python scripts/run_axa9.py   (about 1 minute)
Writes results/summary.json and CSV tables."""
import csv, json, math, os, random, sys, time
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from axa9_common import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
T0 = time.time()
random.seed(9)
S = {"release": "AXA-I v009"}


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------------- T60: abstract isomorphism criterion G_k ~ G_k^G  iff  8 does not divide k ----------------
rows, bad = [], 0
for k in range(2, 65):
    a = v2(k)
    g = math.gcd(4, k)
    pG = killed_by_4_divisible_by_2([k, k])               # property of the summands of G_k  (direct sums: P holds iff it holds on every summand)
    pGG = killed_by_4_divisible_by_2([g, k, k])           # Gaussian group = Z/gcd(4,k) + copies of Z/k
    two_part_equal = (2 ** min(a, 2) == 2 ** a)           # 2-part of gcd(4,k) equals 2-part of k  (absorption, a <= 2)
    predicted_iso = (k % 8 != 0)
    # criterion used in the proof: for 8 | k, P(G_k) holds and P(G_G) fails; for 8 does not divide k, absorption applies
    ok = (not (k % 8 == 0)) or (pG and not pGG)
    ok &= (k % 8 == 0) or two_part_equal
    bad += not ok
    rows.append((k, a, g, pG, pGG, two_part_equal, predicted_iso, ok))
write_csv("t60_gaussian_isomorphism_criterion.csv",
          ["k", "v2(k)", "gcd(4,k)", "P(Z/k+Z/k): 4-torsion inside 2G", "P(Z/gcd(4,k)+Z/k+Z/k)", "2-part of gcd(4,k) = 2-part of k",
           "isomorphic (8 does not divide k)", "consistent with proof"], rows)
S["T60"] = {"degrees": 63, "inconsistent": bad}

# ---------------- T61: Hensel surjectivity of the unit coordinate of dyadic multipliers ----------------
fam = ev = fail = 0
NB = 10
for k in range(2, 13):
    for t in range(1, 7):
        fam += 1
        img = set()
        for u in range(1, 1 << NB, 2):
            ev += 1
            img.add(unit_map(k, t, u, NB))
        fail += len(img) != (1 << (NB - 1))               # bijection of the odd residues mod 2^NB
solve_n = solve_bad = 0
for _ in range(3000):
    k = random.randint(2, 20)
    t = random.randint(1, 8)
    n = 30
    b = random.randrange(1, 1 << n, 2)
    u = (hensel_even if k % 2 == 0 else hensel_odd)(k, t, b, n)
    solve_n += 1
    solve_bad += (unit_map(k, t, u, n) != b % (1 << n)) or u % 2 == 0
S["T61"] = {"families": fam, "evaluations": ev, "non_bijective_families": fail, "hensel_solves": solve_n, "hensel_failures": solve_bad}

# ---------------- T62: dyadic connectivity ----------------
# (a) constructive routes, proof 2: same-valuation states are joined through a state of larger valuation by Hensel labels
route_n = route_bad = 0
NN = 60
for _ in range(1500):
    k = random.randint(2, 10)
    a = random.randint(0, 6)
    x = (random.randrange(1, 1 << 40, 2)) << a
    y = (random.randrange(1, 1 << 40, 2)) << a
    ok = True
    for tgt in (x, y):
        if k % 2 == 0:
            z = (random.randrange(1, 1 << 40, 2)) << (a + k - 1)       # v(z) = a + k - 1 >= (k - 1) v(N), N = 2u
            b = (tgt >> a) * pow(z >> (a + k - 1), -1, 1 << NN) % (1 << NN)    # unit b with  z r_N = tgt  <=>  (1+2u)^k / u^(k-1) = b
            u = hensel_even(k, 1, b, NN)
            lhs = (z >> (k - 1)) * pow(1 + 2 * u, k, 1 << NN) % (1 << NN)
            rhs = tgt * pow(u, k - 1, 1 << NN) % (1 << NN)
            ok &= lhs == rhs and v2(z) >= (k - 1) * v2(2 * u)
        else:
            z = (random.randrange(1, 1 << 40, 2)) << (a + k)           # v(z) = a + k;  N = 2u - 1 odd, admissible everywhere
            b = (z >> (a + k)) * pow(tgt >> a, -1, 1 << NN) % (1 << NN)
            u = hensel_odd(k, 1, b, NN)
            lhs = tgt * (1 << k) * pow(u, k, 1 << NN) % (1 << NN)
            rhs = z * pow(2 * u - 1, k - 1, 1 << NN) % (1 << NN)
            ok &= lhs == rhs
    route_n += 1
    route_bad += not ok
# (b) valuation ladder: label 1 then label 2:  a -> a + k -> a + 1
lad_bad = 0
for k in range(2, 33):
    for a in range(0, 40):
        v_after1 = a + k
        adm2 = v_after1 >= (k - 1)                           # 2^(k-1) | state
        v_after2 = v_after1 + (-(k - 1))                     # v(r_2) = -(k-1), 3 is a unit
        lad_bad += not (adm2 and v_after2 == a + 1)
# (c) algebra of the congruence proof (proof 1)
alg_bad = 0
for k in range(2, 61):
    rows_ = [{0: k, 1: -(k - 1)}, {0: k - 1, 1: -k}]           # a^k = b^(k-1), a^(k-1) = b^k  (additive notation on <a,b>)
    piv = lattice_echelon(rows_)
    alg_bad += not lattice_member(piv, {0: 2 * k - 1})         # a^(2k-1) = 1
    alg_bad += not lattice_member(piv, {0: 1, 1: 1})           # a b = 1
odd_bad = 0
for k in range(2, 41):
    m = 2 * k - 1
    mod = 1 << 13
    odd_bad += len({pow(u, m, mod) for u in range(1, mod, 2)}) != (mod >> 1)
S["T62"] = {"hensel_routes": route_n, "route_failures": route_bad, "ladder_failures": lad_bad,
            "algebra_failures": alg_bad, "odd_power_bijectivity_failures": odd_bad}

# ---------------- T63: universal dyadic representation ----------------
ex_n = ex_bad = 0
for _ in range(6000):
    k = random.randint(2, 16)
    N = Fr(random.choice([-1, 1]) * random.randint(1, 60), random.randrange(1, 40, 2))
    if N in (0, -1):
        continue
    t = Fr(random.choice([-1, 1]) * random.randint(1, 60), random.randrange(1, 40, 2))
    x = N ** (k - 1) * t
    y = t * (N + 1) ** k
    if y == 0:
        continue
    ex_n += 1
    ex_bad += class2(y, k) != class2(x * N, k)
# lemma: H(u+1)=H(u), H(1+1/u)=H(1/u)=-H(u), u+1 = u(1+1/u)  =>  H(u)=0  (symbols x=H(u), y=H(u+1), w=H(1+1/u))
piv = lattice_echelon([{1: 1, 0: -1}, {2: 1, 0: 1}, {1: 1, 0: -1, 2: -1}])
lemma_ok = all(lattice_member(piv, {g: 1}) for g in (0, 1, 2))
S["T63"] = {"existence_steps": ex_n, "existence_failures": ex_bad, "unit_lemma_trivial": lemma_ok}

# ---------------- T64: structure of Q_2^x / (Q_2^x)^k ----------------
rows, bad = [], 0
for k in range(2, 65):
    a = v2(k)
    order, expo, t2 = two_adic_unit_index(k)
    pred_order = 1 if a == 0 else 2 ** (a + 1)
    pred_exp = 1 if a == 0 else 2 ** a
    pred_t2 = 1 if a == 0 else 4
    total = k * order
    formula = k * math.gcd(2, k) * 2 ** a
    ok = (order, expo, t2) == (pred_order, pred_exp, pred_t2) and total == formula
    # the subgroup of unit k-th powers is exactly 1 + 2^(a+2) Z_2 (a >= 1)
    n = a + 3
    if a >= 1:
        ok &= kpow_units(k, n) == {u for u in range(1, 1 << n, 2) if u % (1 << (a + 2)) == 1}
    bad += not ok
    rows.append((k, a, order, expo, t2, total, formula, ok))
write_csv("t64_dyadic_power_class_group.csv",
          ["k", "v2(k)", "|Z_2^x/(Z_2^x)^k|", "exponent", "elements killed by 2", "|G_k^(2)|", "k*gcd(2,k)*2^v2(k)", "consistent"], rows)
S["T64"] = {"degrees": 63, "inconsistent": bad}

# ---------------- T65: the integer sector under dyadic completion ----------------
crit_n = crit_bad = 0
for k in range(2, 25):
    a = v2(k)
    for n in range(1, 3001):
        v = v2(n)
        u = n >> v
        crit_n += 1
        brute = class2(Fr(n), k) == class2(Fr(1), k)
        crit = (v % k == 0) and (a == 0 or u % (1 << (a + 2)) == 1)
        crit_bad += brute != crit
surj_bad = 0
cnt = []
for k in range(2, 25):
    a = v2(k)
    classes = set()
    for v in range(k):
        for u in range(1, 1 << (a + 3), 2):
            classes.add(class2(Fr((1 << v) * u), k))
    size = k * math.gcd(2, k) * 2 ** a
    surj_bad += len(classes) != size
    cnt.append((k, len(classes), size))
odd_ker_bad = 0
for k in (3, 5, 7, 9, 15, 21):
    for p in [q for q in range(3, 400) if all(q % r for r in range(2, int(q ** 0.5) + 1))]:
        odd_ker_bad += class2(Fr(p), k) != class2(Fr(1), k)
    odd_ker_bad += class2(Fr(2), k)[0] != 1
inf_ker = {}
for k in range(2, 25):
    a = v2(k)
    inf_ker[k] = sum(1 for p in range(3, 20000) if all(p % r for r in range(2, int(p ** 0.5) + 1)) and (a == 0 or p % (1 << (a + 2)) == 1))
S["T65"] = {"criterion_tests": crit_n, "criterion_failures": crit_bad, "surjectivity_failures": surj_bad,
            "odd_kernel_failures": odd_ker_bad, "primes_in_kernel_below_20000_min": min(inf_ker.values())}

# ---------------- T66: collapse at zero ----------------
t66 = []
for k in range(2, 7):
    M = 250
    idx = {x: x for x in range(0, M + 1)}
    rows_full, rows_nz = [], []
    for m in range(0, M + 1):
        for N in range(0, M + 1):
            x, y = m * N ** (k - 1), m * (N + 1) ** k
            if x <= M and y <= M:
                r = {}
                for c, v in ((y, 1), (x, -1), (N, -1)):
                    r[c] = r.get(c, 0) + v
                r = {c: v for c, v in r.items() if v}
                if r:
                    rows_full.append(r)
                    if m >= 1 and N >= 1:
                        rows_nz.append(r)
    pf = lattice_echelon(rows_full)
    pn = lattice_echelon(rows_nz)
    full_trivial = all(lattice_member(pf, {g: 1}) for g in range(0, M + 1))
    nz_nontrivial = not all(lattice_member(pn, {g: 1}) for g in range(1, M + 1))
    t66.append((k, len(rows_full), full_trivial, len(rows_nz), nz_nontrivial))
write_csv("t66_collapse_at_zero.csv", ["k", "relations with zero included", "abelian presented group trivial",
                                       "relations on nonzero states", "nonzero presented group nontrivial (control)"], t66)
S["T66"] = [dict(zip(["k", "rels_full", "full_trivial", "rels_nonzero", "nonzero_nontrivial"], r)) for r in t66]

S["seconds_total"] = round(time.time() - T0)
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=1, default=str)
print(json.dumps(S, indent=1, default=str))
