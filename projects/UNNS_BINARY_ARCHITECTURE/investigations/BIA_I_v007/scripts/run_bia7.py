"""BIA-I v007 generator: ancestry defects, maximal-depth and fixed-defect
counts, endpoint spectrum and pressure bounds, enumerative history code.
Standard library only.  Run from the release root:  python scripts/run_bia7.py"""
import csv
import json
import os
import random
import sys
import time
from decimal import Decimal
from fractions import Fraction
from math import comb

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia7_common import (ROOT, V6, load_layers, log2_dec, down, up, ctx, eps, B_CONST,  # noqa
                         fuss_catalan, count_length, F_total, all_histories, rank, unrank,
                         C_upper, H2, lagrange_eval, v_p)

RES = os.path.join(ROOT, "results")
LMAX, RMAX, U = 110, 4, Decimal("5.2")
t0 = time.time()
A = load_layers()
S = {"release": "BIA-I v007"}


def say(m):
    print(f"{m} ({time.time() - t0:.0f}s)", flush=True)


# ---- excess costs ------------------------------------------------------------
ctx()
S["eps"] = {str(d): f"{down(eps(d), 9):f}" for d in range(2, 9)}
S["b"] = str(down(B_CONST(), 12))

# ---- exhaustive defect statistics, k <= 24 -----------------------------------
stats = {"histories": 0, "max_J_over_3r": "0", "saturating": 0}
mx = Fraction(0)
for k in range(1, 25):
    for h in all_histories(k, 1):
        stats["histories"] += 1
        r = k - 2 * len(h)
        J = sum(d != 2 for d in h)
        if r > 0:
            mx = max(mx, Fraction(J, 3 * r))
        stats["saturating"] += (J == 3 * r and J > 0)
stats["max_J_over_3r"] = str(mx)
S["exhaustive_k_le_24"] = stats
say("exhaustive defect statistics")

# ---- fixed-defect counts -------------------------------------------------------
fixed = {r: [count_length(2 * l + r, 1, l) for l in range(LMAX + 1)] for r in range(RMAX + 1)}
with open(os.path.join(RES, "fixed_defect_counts.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["l"] + [f"A_(2l+{r},l)" for r in range(RMAX + 1)])
    for l in range(LMAX + 1):
        w.writerow([l] + [fixed[r][l] for r in range(RMAX + 1)])
say("fixed-defect counts")

# ---- maximal depth -------------------------------------------------------------
with open(os.path.join(RES, "max_depth_counts.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["k", "l=floor(k/2)", "A_(k,l)", "formula", "source"])
    for k in range(0, 2 * LMAX + 2):
        l = k // 2
        val = fixed[k % 2][l]
        form = 1 if k % 2 == 0 else 1 + (comb(l - 1, 3) if l >= 1 else 0)
        w.writerow([k, l, val, form, "v005 table and recursion" if k <= 64 else "recursion"])

# ---- polynomials -----------------------------------------------------------------
polys = []
for r in range(RMAX + 1):
    D = 3 * r
    xs = list(range(LMAX - D, LMAX + 1))
    ys = fixed[r][LMAX - D:]
    P = [lagrange_eval(xs, ys, l) for l in range(LMAX + 1)]
    l0 = 0
    for l in range(LMAX, -1, -1):
        if P[l] != fixed[r][l]:
            l0 = l + 1
            break
    vals = [lagrange_eval(xs, ys, l) for l in range(D + 1)]
    coeffs = []
    for j in range(D + 1):
        coeffs.append(vals[0])
        vals = [b - a for a, b in zip(vals, vals[1:])]
    bound = (r + 2) * (3 * r + 1) + 3 * r
    polys.append({"r": r, "degree": D, "l0_observed": l0, "l_bound_proof": bound,
                  "leading_difference": str(coeffs[-1]), "fuss_catalan": fuss_catalan(r),
                  "binomial_basis_coefficients": [str(c) for c in coeffs]})
with open(os.path.join(RES, "fixed_defect_polynomials.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["r", "degree", "valid_from_l (observed)", "proof_threshold", "D-th difference",
                "Fuss-Catalan C(3r,r)/(2r+1)", "coefficients c_j of C(l,j), j=0..3r"])
    for p in polys:
        w.writerow([p["r"], p["degree"], p["l0_observed"], p["l_bound_proof"],
                    p["leading_difference"], p["fuss_catalan"],
                    " ".join(p["binomial_basis_coefficients"])])
S["fixed_defect"] = polys
say("polynomials")

# ---- endpoint spectrum -------------------------------------------------------------
cu = C_upper(U)
S["C_u"] = {"u": str(U), "C_u_upper": str(up(cu, 12))}
lcu = max(Decimal(0), log2_dec(cu))
v6 = list(csv.DictReader(open(os.path.join(V6, "results", "spectrum_bounds.csv"))))
rows = []
for r6 in v6:
    a = Fraction(r6["alpha"])
    if a < Fraction(6, 13) or a >= Fraction(1, 2):
        continue
    ctx()
    al = Decimal(a.numerator) / Decimal(a.denominator)
    eta = Decimal(1) / 2 - al
    lo = al * H2(6 * eta / al)
    hi = lo + 6 * eta * lcu + 2 * U * eta
    blo = max(down(lo, 6), Decimal(r6["s_lower"]))
    bhi = min(up(hi, 6), Decimal(r6["s_upper"]))
    rows.append([r6["alpha"], r6["alpha_decimal"], str(down(lo, 6)), str(up(hi, 6)),
                 r6["s_lower"], r6["s_upper"], str(blo), str(bhi)])
with open(os.path.join(RES, "endpoint_spectrum.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["alpha", "alpha_decimal", "defect_lower", "defect_upper", "v006_lower",
                "v006_upper", "best_lower", "best_upper"])
    w.writerows(rows)
say("endpoint spectrum")

# ---- pressure asymptotics -----------------------------------------------------------
ctx()
L2 = Decimal(2).ln()
c = 6 / (Decimal(1).exp() * L2)
c_lo = c / 13
c_hi = ((U / 3) * L2).exp() / (2 * L2)
theta0 = up(Decimal("1.547") * 26, 2)
S["pressure_asymptotics"] = {"c_lower": str(down(c_lo, 6)), "c_upper": str(up(c_hi, 6)),
                             "lower_valid_theta_ge": "0", "upper_valid_theta_ge": str(theta0)}
prow = []
for th in (41, 50, 60, 80, 100):
    g = ((-Decimal(th) / 6) * L2).exp()
    prow.append([th, f"{g:.6e}", f"{c_lo * g:.6e}", f"{c_hi * g:.6e}"])
with open(os.path.join(RES, "pressure_asymptotics.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["theta", "2^(-theta/6)", "lower bound of Psi(theta)-theta/2",
                "upper bound of Psi(theta)-theta/2"])
    w.writerows(prow)
say("pressure asymptotics")

# ---- history code -----------------------------------------------------------------
random.seed(7)
hrows = []
for i, h in enumerate(sorted(all_histories(4, 1), key=lambda h: rank(4, 1, h))):
    hrows.append([16, i, " ".join(map(str, h)) or "(empty)", len(h)])
F64 = F_total(64, 1)
for _ in range(12):
    idx = random.randrange(F64)
    h = unrank(64, 1, idx)
    hrows.append(["2^64", idx, " ".join(map(str, h)), len(h)])
with open(os.path.join(RES, "history_code_examples.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["x", "index", "labels d_1 ... d_l (backward)", "length"])
    w.writerows(hrows)
tot = sum(A[64])
HL = -sum(Decimal(a) / tot * log2_dec(Fraction(a, tot)) for a in A[64])
S["history_code"] = {"F(2^64)": F64, "code_bits": (F64 - 1).bit_length(),
                     "log2_F": str(down(log2_dec(F64), 6)),
                     "depth_entropy_H(L_64)": str(down(HL, 6)),
                     "depth_entropy_bound": str(up(log2_dec(33), 6))}
say("history code")
json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=2)
print(json.dumps({k: S[k] for k in ("exhaustive_k_le_24", "C_u", "pressure_asymptotics",
                                    "history_code")}, indent=1))
for p in polys:
    print(p["r"], p["l0_observed"], p["l_bound_proof"], p["leading_difference"], p["fuss_catalan"])
