"""BIA-I v008 generator: saturated words, fixed-defect label statistics,
resource-weighted endpoint and pressure bounds, information revealed by coarse
observations, label content, conditional history code.
Standard library only.  Run from the release root:  python scripts/run_bia8.py"""
import csv
import json
import os
import random
import sys
import time
from decimal import Decimal
from fractions import Fraction
from math import comb, factorial

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia8_common import (ROOT, V7, V6, load_layers, log2_dec, down, up, ctx, fuss_catalan,  # noqa
                         sat_count, fc_lower, exc_multisets, label_multisets, entropy_bits,
                         dist, cnt, rank_len, unrank_len, steps, W_upper, c_opt, KAPPA,
                         PRESSURE_CONST, SECOND_ORDER, REMAINDER_EXP, spec_lower, spec_upper,
                         M_main, press_upper, press_lower, ln2)

RES = os.path.join(ROOT, "results")
LMAX, RMAX = 110, 4
t0 = time.time()
A = load_layers()
S = {"release": "BIA-I v008"}


def say(m):
    print(f"{m} ({time.time() - t0:.0f}s)", flush=True)


def fmt(x, n=6):
    return f"{x:.{n}f}"


# ---- constants -----------------------------------------------------------------------
S["constants"] = {"kappa=3*2^(-2/3)": str(down(KAPPA(), 15)),
                  "pressure_constant=6/(2^(8/3) ln2)": str(down(PRESSURE_CONST(), 15)),
                  "second_order=6log2(e)-16": str(down(SECOND_ORDER(), 15)),
                  "remainder_exponent=6log2(5)-12": str(down(REMAINDER_EXP(), 15))}

# ---- fixed defect: saturated words, label multisets ----------------------------------
v7 = list(csv.reader(open(os.path.join(V7, "results", "fixed_defect_counts.csv"))))[1:]
P = {r: [int(v7[l][r + 1]) for l in range(LMAX + 1)] for r in range(RMAX + 1)}
Sat = {r: [sat_count(r, l) for l in range(LMAX + 1)] for r in range(RMAX + 1)}
rows = []
for r in range(RMAX + 1):
    for l in range(LMAX + 1):
        ms = exc_multisets(2 * l + r, 1, l)
        assert sum(ms.values()) == P[r][l]
        satkey = tuple([3] * r + [4] * (2 * r))
        assert ms.get(satkey, 0) == Sat[r][l] or r == 0
        ctx()
        pj = Fraction(Sat[r][l], P[r][l])
        HW = log2_dec(P[r][l])
        HM = entropy_bits(list(ms.values()))
        rows.append([r, l, P[r][l], Sat[r][l], fc_lower(r, l), fmt(Decimal(pj.numerator) / pj.denominator, 9),
                     fmt(l ** 3 * (1 - Decimal(pj.numerator) / pj.denominator), 6), len(ms),
                     fmt(HW), fmt(abs(HM)), fmt(HW - HM)])
with open(os.path.join(RES, "fixed_defect_saturation.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["r", "l", "A_(2l+r,l)", "saturated S_r(l)", "FC(r) C(l-ceil(r/2),3r)",
                "P(J=3r)", "l^3(1-P(J=3r))", "label multisets", "H(W) bits", "H(M) bits",
                "H(W|M) bits"])
    w.writerows(rows)
say("fixed-defect saturation")


def power_coeffs(vals, D):
    """Power-basis coefficients of the degree-D polynomial through (l, vals[l]),
    l = LMAX-D..LMAX."""
    xs = list(range(LMAX - D, LMAX + 1))
    ys = [Fraction(v) for v in vals[LMAX - D:]]
    coef = [Fraction(0)] * (D + 1)
    for i, xi in enumerate(xs):
        num = [Fraction(1)]
        den = Fraction(1)
        for j, xj in enumerate(xs):
            if j != i:
                num = [Fraction(0)] + num
                for t in range(len(num) - 1):
                    num[t] -= xj * num[t + 1]
                den *= xi - xj
        for t in range(D + 1):
            coef[t] += ys[i] * num[t] / den
    return coef


def ev(coef, x):
    return sum(c * x ** i for i, c in enumerate(coef))


sp = []
for r in range(1, RMAX + 1):
    D = 3 * r
    cs, cp = power_coeffs(Sat[r], D), power_coeffs(P[r], D)
    l0 = 0
    for l in range(LMAX, -1, -1):
        if ev(cs, l) != Sat[r][l]:
            l0 = l + 1
            break
    lead = Fraction(fuss_catalan(r), factorial(D))
    assert cs[D] == lead and cp[D] == lead
    diff = [a - b for a, b in zip(cp, cs)]
    dd = max(i for i, c in enumerate(diff) if c != 0)
    pred = Fraction(fuss_catalan(r - 1), factorial(3 * r - 3))
    assert dd == 3 * r - 3 and diff[dd] == pred
    c_r = pred / lead
    bins = []
    vals = [ev(cs, l) for l in range(D + 1)]
    for j in range(D + 1):
        bins.append(vals[0])
        vals = [b - a for a, b in zip(vals, vals[1:])]
    sp.append({"r": r, "degree": D, "S_r_valid_from_l": l0, "leading": str(lead),
               "deg(P_r-S_r)": dd, "lead(P_r-S_r)": str(diff[dd]),
               "lim l^3(1-P(J=3r))": str(c_r), "binomial_basis": [str(b) for b in bins]})
with open(os.path.join(RES, "saturated_polynomials.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["r", "degree", "S_r valid from l (observed)", "leading coefficient FC(r)/(3r)!",
                "degree of P_r - S_r", "leading coefficient of P_r - S_r = FC(r-1)/(3r-3)!",
                "lim l^3 (1-P(J=3r)) (exact)", "coefficients of C(l,j), j=0..3r"])
    for p in sp:
        w.writerow([p["r"], p["degree"], p["S_r_valid_from_l"], p["leading"],
                    p["deg(P_r-S_r)"], p["lead(P_r-S_r)"], p["lim l^3(1-P(J=3r))"], " ".join(p["binomial_basis"])])
S["saturated_polynomials"] = sp
say("saturated polynomials")

# ---- endpoint spectrum -----------------------------------------------------------------
v7e = list(csv.DictReader(open(os.path.join(V7, "results", "endpoint_spectrum.csv"))))
erows = []
for e in v7e:
    a = Fraction(e["alpha"])
    lo = spec_lower(a)
    hi, u = spec_upper(a)
    blo = max(down(lo, 6), Decimal(e["best_lower"]))
    bhi = min(up(hi, 6), Decimal(e["best_upper"]))
    erows.append([e["alpha"], e["alpha_decimal"], e["best_lower"], e["best_upper"],
                  str(down(lo, 6)), str(up(hi, 6)), u, str(blo), str(bhi),
                  str(up(Decimal(e["best_upper"]) - Decimal(e["best_lower"]), 6)),
                  str(up(bhi - blo, 6))])
with open(os.path.join(RES, "endpoint_spectrum.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["alpha", "alpha_decimal", "v007_best_lower", "v007_best_upper", "v008_lower",
                "v008_upper", "u_used", "best_lower", "best_upper", "v007_width", "v008_width"])
    w.writerows(erows)
say("endpoint spectrum")

arows = []
c2 = SECOND_ORDER()
for j in range(5, 31):
    a = Fraction(1, 2) - Fraction(1, 2 ** j)
    ctx()
    eta = Decimal(1) / Decimal(2 ** j)
    lead = 6 * eta * j
    lo = spec_lower(a)
    hi, u = spec_upper(a)
    ctx()
    M = M_main(eta)
    arows.append([f"2^-{j}", str(a), u, f"{lo:.12e}", f"{hi:.12e}", f"{M:.12e}",
                  fmt((lo - lead) / eta, 6), fmt((hi - lead) / eta, 6), fmt((M - lead) / eta, 6),
                  f"{(hi - M) / eta ** REMAINDER_EXP():.4f}", f"{(M - lo) / eta ** 2:.4f}"])
with open(os.path.join(RES, "endpoint_asymptotics.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["eta", "alpha", "u_used", "s_lower", "s_upper", "M(eta)",
                "(s_lower-6eta log2(1/eta))/eta", "(s_upper-6eta log2(1/eta))/eta",
                "(M-6eta log2(1/eta))/eta", "(s_upper-M)/eta^(6log2 5-12)", "(M-s_lower)/eta^2"])
    w.writerows(arows)
S["second_order_limit"] = str(down(c2, 10))
say("endpoint asymptotics")

# ---- pressure ----------------------------------------------------------------------------
v6p = {Decimal(r["theta"]): r for r in csv.DictReader(open(os.path.join(V6, "results", "pressure.csv")))}
prow = []
K = PRESSURE_CONST()
for th in ["3", "3.5", "4", "5", "6", "8", "10", "15", "20", "30", "40", "50", "60", "80", "100", "150", "200"]:
    T = Decimal(th)
    lo, x = press_lower(T)
    hi = press_upper(T)
    ctx()
    g = ((T / 6) * ln2()).exp()
    r6 = v6p.get(T)
    v7lo = Decimal("0.244955") / g
    v7hi = Decimal("2.398446") / g if T >= Decimal("40.23") else None
    prow.append([th, fmt(down(lo, 12), 12), fmt(up(hi, 12), 12),
                 r6["Psi_lower"] if r6 else "", r6["Psi_upper"] if r6 else "",
                 f"{(lo - T / 2) * g:.9f}", f"{(hi - T / 2) * g:.9f}",
                 f"{v7lo * g:.6f}", f"{v7hi * g:.6f}" if v7hi else "", str(x)])
with open(os.path.join(RES, "pressure_bounds.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["theta", "Psi_lower", "Psi_upper", "v006_Psi_lower", "v006_Psi_upper",
                "2^(theta/6)(Psi_lower-theta/2)", "2^(theta/6)(Psi_upper-theta/2)",
                "v007 constant c_-", "v007 constant c_+ (theta>=40.23)", "x used in lower bound"])
    w.writerows(prow)
S["pressure_limit_constant"] = str(down(K, 12))
say("pressure")

# ---- finite check of the weighted bound on the frozen table --------------------------
chk = {"entries": 0, "u_values": [], "min_log2_slack": None}
mins = None
for u in ("2", "3", "4", "6", "8", "12"):
    W = W_upper(u, Decimal(repr(c_opt(float(u)))))
    ctx()
    lw = log2_dec(1 + W)
    for k in range(65):
        for l, a in enumerate(A[k]):
            if a == 0:
                continue
            chk["entries"] += 1
            slack = Decimal(u) * (k - 2 * l) + l * lw - log2_dec(a)
            assert slack >= 0, (u, k, l)
            mins = slack if mins is None or slack < mins else mins
    chk["u_values"].append(u)
chk["min_log2_slack"] = str(down(mins, 6))
S["weighted_bound_table_check"] = chk
say("weighted bound on table")

# ---- depth-resolved counts, observations ----------------------------------------------
orows = []
for k in range(4, 65, 4):
    D = dist(k, 1)
    assert D == list(A[k][:len(D)]) and all(a == 0 for a in A[k][len(D):])
    joint = [1]                                   # empty history: D1 = none, L = 0
    marg_d1 = [1]
    for d, ne, no in steps(k, 1):
        c = dist(ne, no)
        joint += [x for x in c if x]
        marg_d1.append(sum(c))
    F = sum(D)
    ctx()
    HL, HD, HJ = entropy_bits(D), entropy_bits(marg_d1), entropy_bits(joint)
    lf = log2_dec(F)
    bnd = 2 * log2_dec(k // 2 + 1)
    orows.append([k, F, fmt(lf), fmt(HL), fmt(HD), fmt(HJ), fmt(bnd), fmt(HJ / lf)])
with open(os.path.join(RES, "coarse_observations.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["k", "F(2^k)", "log2 F", "H(L)", "H(D1)", "H(L,D1)", "2 log2(floor(k/2)+1)",
                "H(L,D1)/log2 F"])
    w.writerows(orows)
S["observations_2^64"] = dict(zip(["k", "F", "log2F", "H(L)", "H(D1)", "H(L,D1)", "bound",
                                   "ratio"], [str(x) for x in orows[-1]]))
say("coarse observations (depth-resolved recount of the v005 rows)")

# ---- conditional code given depth, 2^64 ------------------------------------------------
D64 = dist(64, 1)
F64 = sum(D64)
ctx()
E = sum(Decimal(a) / F64 * ((a - 1).bit_length()) for a in D64 if a)
HWL = log2_dec(F64) - entropy_bits(D64)
crow = []
for l, a in enumerate(D64):
    crow.append([l, a, fmt(log2_dec(a)), (a - 1).bit_length()])
random.seed(8)
ex = []
for _ in range(10):
    l = random.choices(range(len(D64)), weights=D64)[0]
    i = random.randrange(D64[l])
    h = unrank_len(64, 1, l, i)
    assert rank_len(64, 1, h) == i
    ex.append([l, i, " ".join(map(str, h))])
with open(os.path.join(RES, "conditional_code.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["l", "A_(64,l)", "log2 A_(64,l)", "conditional code bits ceil(log2 A)"])
    w.writerows(crow)
    w.writerow([])
    w.writerow(["examples: l", "index among histories of length l", "labels d_1 ... d_l"])
    w.writerows(ex)
S["conditional_code_2^64"] = {"fixed_length_bits": (F64 - 1).bit_length(),
                              "E[ceil(log2 A_(64,L))]": fmt(E),
                              "H(W|L)": fmt(HWL),
                              "two_part_bits_E": fmt(E + (32).bit_length())}
say("conditional code")

# ---- label content ------------------------------------------------------------------------
lrows = []
for k in range(2, 41, 2):
    ms = label_multisets(k, 1)
    F = sum(ms.values())
    assert F == sum(A[k])
    ctx()
    HM = entropy_bits(list(ms.values()))
    lf = log2_dec(F)
    lrows.append([k, F, len(ms), fmt(lf), fmt(abs(HM)), fmt(lf - HM), fmt(abs(HM) / lf)])
with open(os.path.join(RES, "label_content.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["k", "F(2^k)", "label multisets", "H(W)=log2 F", "H(M) content", "H(W|M) arrangement",
                "H(M)/H(W)"])
    w.writerows(lrows)
S["label_content_k40"] = dict(zip(["k", "F", "multisets", "H(W)", "H(M)", "H(W|M)", "share"],
                                  [str(x) for x in lrows[-1]]))
say("label content")

json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=2)
print(json.dumps({k: S[k] for k in ("constants", "weighted_bound_table_check", "observations_2^64",
                                    "conditional_code_2^64", "label_content_k40")}, indent=1))
for p in sp:
    print(p["r"], p["S_r_valid_from_l"], p["lim l^3(1-P(J=3r))"])
