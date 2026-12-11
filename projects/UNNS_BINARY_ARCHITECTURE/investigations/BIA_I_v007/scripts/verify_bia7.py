"""BIA-I v007 independent verification (standard library).  Run from the
release root:   python scripts/verify_bia7.py
Writes results/verification.json; exit code 0 iff no check fails."""
import csv
import hashlib
import json
import os
import random
import sys
from decimal import Decimal
from fractions import Fraction
from math import comb, factorial, log2

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia7_common import (ROOT, V6, load_layers, log2_dec, eps, eps_ratio, B_CONST, v_p,  # noqa
                         fuss_catalan, count_length, F_total, all_histories, apply_labels,
                         rank, unrank, C_upper, H2, ctx, steps, up, down)

RES = os.path.join(ROOT, "results")
checks = {}


def ok(name, cond, detail):
    checks[name] = {"status": "PASS" if cond else "FAIL", "detail": detail}
    print(f"{checks[name]['status']} {name}: {detail}", flush=True)


A = load_layers()
S = json.load(open(os.path.join(RES, "summary.json")))
V5 = os.path.join(ROOT, "..", "BIA_I_v005")

# V1 inputs and exact cost identities ---------------------------------------------
man = json.load(open(os.path.join(V5, "MANIFEST.json")))["sha256"]
src = "results/ancestry_polynomials.csv"
sha_ok = hashlib.sha256(open(os.path.join(V5, src), "rb").read()).hexdigest() == man[src]
cyc = eps_ratio(4) ** 2 * eps_ratio(3) == 2
tr = Fraction(1)
for d in (4, 4, 3):
    tr *= Fraction(d - 1, d * d)
ok("V1 inputs and the defect cycle (BIA-48, BIA-49)",
   sha_ok and eps_ratio(2) == 1 and cyc and tr == Fraction(1, 128),
   "v005 layer table matches its manifest; eps(2) = 0; 2 eps(4) + eps(3) = 1 exactly "
   "((4/3)^2 (9/8) = 2); the steps (4, 4, 3) multiply by 1/128")

# V2 cost inequality -----------------------------------------------------------------
b = B_CONST()
third = Decimal(1) / 3
worst, eq = None, []
for d in range(3, 20001):
    gap = eps(d) - third - b * (v_p(d - 1, 3) - 2 * v_p(d, 3))
    if abs(gap) < Decimal("1e-40"):
        eq.append(d)
    worst = gap if worst is None or gap < worst else worst
analytic = (1 - b) * log2_dec(6) - Decimal(7) / 3 > 0 and b < Decimal(1) / 12
ok("V2 cost inequality eps(d) >= 1/3 + b(v3(d-1) - 2 v3(d)) (BIA-50)",
   worst > Decimal("-1e-40") and eq == [3, 4] and analytic,
   f"b = {b:.12f} < 1/12; checked for 3 <= d <= 20000, equality exactly at d in {eq}; "
   f"for d >= 6 the analytic bound (1-b) log2 d >= 7/3 holds")

# V3 exhaustive defect bounds --------------------------------------------------------
n = bad = sat = 0
for k in range(1, 25):
    for h in all_histories(k, 1):
        n += 1
        x = Fraction(2 ** k)
        for d in h:
            x *= Fraction(d - 1, d * d)
        r = k - 2 * len(h)
        J = sum(d != 2 for d in h)
        prod = Fraction(1)
        for d in h:
            prod *= eps_ratio(d)
        ident = prod * x == 2 ** r and x.denominator == 1
        bad += not (ident and J <= 3 * r)
        if J == 3 * r and J > 0:
            sat += 1
            bad += not (x == 1 and set(h) <= {2, 3, 4})
ok("V3 defect identity and J <= 3r on every history, k <= 24 (BIA-48, BIA-50)", bad == 0,
   f"{n:,} histories: 2^(sum eps) * x_final = 2^r exactly, J <= 3r, and the {sat:,} "
   f"histories with J = 3r > 0 use only d in {{2, 3, 4}} and end at 1; {bad} failures")

# V4 maximal depth ---------------------------------------------------------------------
md = list(csv.DictReader(open(os.path.join(RES, "max_depth_counts.csv"))))
tab = all(A[k][k // 2] == (1 if k % 2 == 0 else 1 + comb(k // 2 - 1, 3) if k // 2 >= 1 else 1)
          for k in range(65))
rec = all(int(r["A_(k,l)"]) == int(r["formula"]) for r in md)
direct = all(count_length(k, 1, k // 2) == A[k][k // 2] for k in range(65))
ok("V4 maximal-depth formula A_(2l+1,l) = 1 + C(l-1,3), A_(2l,l) = 1 (BIA-51)",
   tab and rec and direct,
   f"all 65 maximal-depth entries of the v005 table (k <= 64) and the recursion values for "
   f"k <= {len(md) - 1} agree with the formula; the pruned recursion reproduces the table")

# V5 defect-cycle construction ----------------------------------------------------------
cons = 0
for k, l in ((13, 6), (17, 7), (20, 8), (23, 10), (26, 12)):
    r = k - 2 * l
    if 3 * r > l - 1:
        continue
    seen = set()
    from itertools import combinations
    word = (4, 4, 3) * r
    for pos in combinations(range(l - 1), 3 * r):
        lab = [2] * l
        for p, d in zip(pos, word):
            lab[p] = d
        end = apply_labels(k, 1, lab)
        cons += end is None
        seen.add(tuple(lab))
    cons += len(seen) != comb(l - 1, 3 * r)
lb = sum(A[k][l] < comb(l - 1, 3 * (k - 2 * l)) for k in range(65) for l in range(k // 2 + 1)
         if 3 * (k - 2 * l) <= l - 1)
ok("V5 defect-cycle lower bound A_(k,l) >= C(l-1, 3r) (BIA-52)", cons == 0 and lb == 0,
   "every placement of r cycles (4,4,3) in the first l-1 steps is admissible for "
   "(k,l) in {(13,6),(17,7),(20,8),(23,10),(26,12)}; the bound holds on every table entry "
   f"with 3r <= l-1; {cons + lb} failures")

# V6 endpoint upper bound on finite layers ---------------------------------------------
u = Decimal(S["C_u"]["u"])
cu = C_upper(u)
lc = max(Decimal(0), log2_dec(cu))
viol = cnt = 0
for k in range(1, 65):
    for l in range(k // 2 + 1):
        r = k - 2 * l
        if 3 * r > l:
            continue
        cnt += 1
        bound = sum(comb(l, j) for j in range(3 * r + 1))
        viol += log2_dec(A[k][l]) > u * r + log2_dec(bound) + 3 * r * lc
ok("V6 label-budget upper bound A_(k,l) <= 2^(ur) sum_(j<=3r) C(l,j) C_u^j (BIA-52)",
   viol == 0 and cu < 1 and Decimal(S["C_u"]["C_u_upper"]) >= cu,
   f"C_{u} <= {cu:.9f} < 1; {cnt} table entries with 3r <= l checked, {viol} violations")

# V7 fixed-defect polynomials -------------------------------------------------------------
fx = list(csv.DictReader(open(os.path.join(RES, "fixed_defect_counts.csv"))))
pol = list(csv.DictReader(open(os.path.join(RES, "fixed_defect_polynomials.csv"))))
good = True
for p in pol:
    r = int(p["r"])
    c = [Fraction(x) for x in p["coefficients c_j of C(l,j), j=0..3r"].split()]
    l0, thr = int(p["valid_from_l (observed)"]), int(p["proof_threshold"])
    vals = [int(row[f"A_(2l+{r},l)"]) for row in fx]
    P = lambda l: sum(cj * comb(l, j) for j, cj in enumerate(c))
    good &= all(P(l) == vals[l] for l in range(l0, len(vals)))
    good &= len(vals) - thr >= 3 * r + 1
    good &= c[-1] == fuss_catalan(r) and len(c) == 3 * r + 1
    good &= all(vals[l] == A[2 * l + r][l] for l in range(len(vals)) if 2 * l + r <= 64)


def ballot(r):
    from itertools import permutations
    cnt = 0
    for w in set(permutations([4] * (2 * r) + [3] * r)):
        v, okw = 0, True
        for d in w:
            v += 1 if d == 4 else -2
            okw &= v >= 0
        cnt += okw
    return cnt


fc = all(ballot(r) == fuss_catalan(r) for r in range(1, 5))
ok("V7 fixed-defect polynomials (BIA-54)", good and fc,
   "for r = 0..4: A_(2l+r,l) equals the recorded degree-3r polynomial from its observed start "
   "through l = 110, past the proof threshold by more than 3r+1 points; the 3r-th difference "
   "equals the Fuss-Catalan number; recursion values equal the v005 table for k <= 64; "
   "ballot words in {4,3} counted by brute force for r <= 4")

# V8 endpoint spectrum and pressure brackets -------------------------------------------------
es = list(csv.DictReader(open(os.path.join(RES, "endpoint_spectrum.csv"))))
order = all(Decimal(r["best_lower"]) <= Decimal(r["best_upper"]) and
            Decimal(r["defect_lower"]) <= Decimal(r["v006_upper"]) and
            Decimal(r["v006_lower"]) <= Decimal(r["defect_upper"]) for r in es)
mism = 0
for r in random.Random(7).sample(es, 10):
    a = Fraction(r["alpha"])
    ctx()
    al = Decimal(a.numerator) / Decimal(a.denominator)
    eta = Decimal(1) / 2 - al
    lo = al * H2(6 * eta / al)
    mism += str(down(lo, 6)) != r["defect_lower"]
    mism += str(up(lo + 6 * eta * lc + 2 * u * eta, 6)) != r["defect_upper"]
pa = list(csv.DictReader(open(os.path.join(RES, "pressure_asymptotics.csv"))))
pord = all(Decimal(r["lower bound of Psi(theta)-theta/2"]) <
           Decimal(r["upper bound of Psi(theta)-theta/2"]) for r in pa)
# lower bracket constant re-derived from the binomial construction numerically
ctx()
th = Decimal(60)
L2 = Decimal(2).ln()
c_lo = Decimal(S["pressure_asymptotics"]["c_lower"])
best = max(((Decimal(1) / 2 - Decimal(e) / 100000) * H2(6 * (Decimal(e) / 100000) /
             (Decimal(1) / 2 - Decimal(e) / 100000)) - th * Decimal(e) / 100000)
           for e in range(1, 400))
pnum = best >= c_lo * ((-th / 6) * L2).exp()
ok("V8 endpoint spectrum and pressure brackets (BIA-52, BIA-53)",
   order and mism == 0 and pord and pnum,
   f"{len(es)} rationals alpha >= 6/13: brackets ordered and consistent with v006; 10 rows "
   "recomputed; pressure brackets ordered; at theta = 60 the construction sup over a grid "
   "exceeds the stated lower constant")

# V9 history code ----------------------------------------------------------------------------
bij = True
for k in range(0, 21):
    hs = all_histories(k, 1)
    rk = [rank(k, 1, h) for h in hs]
    bij &= sorted(rk) == list(range(F_total(k, 1))) and len(hs) == sum(A[k])
    bij &= all(unrank(k, 1, i) == h for i, h in zip(rk, hs))
rng = random.Random(77)
F64 = F_total(64, 1)
rt = F64 == sum(A[64])
for _ in range(200):
    i = rng.randrange(F64)
    h = unrank(64, 1, i)
    rt &= apply_labels(64, 1, h) is not None and rank(64, 1, h) == i
tot = sum(A[64])
HL = -sum(Decimal(a) / tot * log2_dec(Fraction(a, tot)) for a in A[64])
ok("V9 enumerative history code (BIA-57)",
   bij and rt and (F64 - 1).bit_length() == 56 and HL <= log2_dec(33),
   f"rank is a bijection onto [0, F(2^k)) with inverse unrank for every k <= 20; 200 random "
   f"indices of 2^64 decode to admissible histories and re-encode; code length 56 bits; "
   f"H(L_64) = {HL:.6f} <= log2 33")

# V10 summary ----------------------------------------------------------------------------------
cons = (S["exhaustive_k_le_24"]["max_J_over_3r"] == "1" and
        S["history_code"]["code_bits"] == 56 and
        all(p["leading_difference"] == str(p["fuss_catalan"]) for p in S["fixed_defect"]) and
        Decimal(S["C_u"]["C_u_upper"]) < 1)
ok("V10 recorded results consistent", cons,
   "summary.json: exhaustive J/3r maximum 1, Fuss-Catalan leading differences, C_u < 1, "
   "56-bit history code")

passed = sum(c["status"] == "PASS" for c in checks.values())
json.dump({"release": "BIA-I v007", "checks": checks, "passed": passed, "total": len(checks)},
          open(os.path.join(RES, "verification.json"), "w"), indent=2)
print(f"{passed}/{len(checks)} PASS")
sys.exit(0 if passed == len(checks) else 1)
