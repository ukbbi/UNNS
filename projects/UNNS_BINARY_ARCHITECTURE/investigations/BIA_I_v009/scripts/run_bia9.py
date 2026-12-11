"""BIA-I v009 generator: coupled prime-resource efficiencies, prime cycles,
saturated spectrum along rays, quadratic endpoint law, generating-function
pressure bounds.  Standard library only.
Run from the release root:  python scripts/run_bia9.py"""
import csv
import json
import os
import sys
import time
from decimal import Decimal
from fractions import Fraction
from math import comb, log2

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia9_common import (W7, three_smooth_twins, ROOT, V8, load_layers, log2_dec, down, up, ctx, ln2, eps, delta,  # noqa
                         fuss_catalan, sat_count, KAPPA, PRESSURE_CONST, SECOND_ORDER, BETA,
                         RHO_STAR, QUAD, PRESS2, rho_tilde, W2_upper, c3_of, c5_of, M_alpha,
                         spec_upper2, hoeffding_lower, P_sat, press_lower2, press_upper2)

RES = os.path.join(ROOT, "results")
t0 = time.time()
A = load_layers()
S = {"release": "BIA-I v009"}


def say(m):
    print(f"{m} ({time.time() - t0:.0f}s)", flush=True)


def fmt(x, n=6):
    return f"{x:.{n}f}"


ctx()
S["constants"] = {"beta=(144/125)^(1/3)(32/27)^(2/9)": str(down(BETA(), 15)),
                  "rho_star=2^(-8/9)": str(down(RHO_STAR(), 15)),
                  "quadratic=-48/ln2": str(down(QUAD(), 12)),
                  "pressure_second=-kappa^2/(3 ln2)": str(down(PRESS2(), 12)),
                  "remainder_exponent_spectrum": "8/3",
                  "remainder_exponent_pressure": "4/9 (in 2^(-theta))"}

# ---- coupled efficiencies -----------------------------------------------------------------------
q = Decimal(32) / 27
rows = []
mx = {"v008 (c5=1)": (Decimal(0), 0), "review (9/8)": (Decimal(0), 0), "optimal (beta)": (Decimal(0), 0)}
m7 = (Decimal(0), 0)
w7 = W7()
for d in range(3, 20001):
    vals = [rho_tilde(d, 1), rho_tilde(d, Decimal(9) / 8), rho_tilde(d, BETA())]
    v7 = rho_tilde(d, BETA(), w7)
    if d >= 5:
        for key, v in zip(mx, vals):
            if v > mx[key][0]:
                mx[key] = (v, d)
    if d >= 9 and v7 > m7[0]:
        m7 = (v7, d)
    if d <= 30 or d in (36, 46, 76, 126, 226, 626):
        rows.append([d, delta(d, 3), delta(d, 5), delta(d, 7), fmt(eps(d)), fmt(vals[0]), fmt(vals[1]),
                     fmt(vals[2]), fmt(v7)])
with open(os.path.join(RES, "coupled_efficiencies.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["d", "Delta3", "Delta5", "Delta7", "eps(d)", "rho (prime 3 only, v008)", "rho~ (9/8, review)",
                "rho~ (beta, optimal)", "rho~ (beta and w7)"])
    w.writerows(rows)
S["sup_over_d_ge_5_d_le_20000"] = {k: {"value": str(down(v, 9)), "at_d": d} for k, (v, d) in mx.items()}
ctx()
S["prime7_level"] = {"w7": str(down(w7, 12)), "rho7=rho8=2^(-10/9)": str(down(rho_tilde(7, BETA(), w7), 12)),
                     "sup_over_9_le_d_le_20000": {"value": str(down(m7[0], 9)), "at_d": m7[1]}}
S["three_smooth_twin_centres_below_1e30"] = three_smooth_twins()
say("coupled efficiencies")

# ---- prime cycles (p+1, p+1, p) ----------------------------------------------------------------------
pc = []
for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
    cyc = (p + 1, p + 1, p)
    ctx()
    se = sum(eps(d) for d in cyc)
    d3 = sum(delta(d, 3) for d in cyc)
    dp = sum(delta(d, p) for d in cyc)
    other = sorted({pp for d in cyc for pp in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
                    if pp not in (3, p) and delta(d, pp) != 0})
    rho3 = ((-se) * ln2() + q.ln() * d3 / 3).exp()
    rho = rho3 ** (Decimal(1) / 3)
    pc.append([p, " ".join(map(str, cyc)), fmt(se), d3, dp, " ".join(map(str, other)) or "-",
               fmt(rho), fmt(3 * log2_dec(1 / rho) if p != 3 else Decimal(1), 4)])
with open(os.path.join(RES, "prime_cycles.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["p", "cycle", "sum eps", "sum Delta3", "sum Delta_p", "other primes moved",
                "efficiency (rho_c)^(1/3) with c3 weights", "order 3 log2(1/rho)"])
    w.writerows(pc)
say("prime cycles")

# ---- saturated spectrum along rays ----------------------------------------------------------------
srows = []
for (p, qq, nmax) in ((10, 23, 20), (4, 9, 40), (7, 15, 30), (15, 32, 14), (31, 64, 7)):
    a = Fraction(p, qq)
    Mv = M_alpha(a)
    for n in range(1, nmax + 1):
        k, l = qq * n, p * n
        r = k - 2 * l
        Sv = sat_count(r, l)
        full = fuss_catalan(r) * comb(l, 3 * r)
        ctx()
        hl = hoeffding_lower(r, l)
        srows.append([str(a), n, k, l, r, Sv, full, fmt(Decimal(Sv) / Decimal(full), 6),
                      fmt(log2_dec(Sv) / k), fmt(Mv), fmt(hl / k) if hl is not None else ""])
with open(os.path.join(RES, "saturated_spectrum.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["alpha", "n", "k", "l", "r", "S_r(l)", "FC(r) C(l,3r)", "ratio", "(1/k) log2 S",
                "M(eta)", "(1/k) log2 Hoeffding lower bound"])
    w.writerows(srows)
say("saturated rays")

# ---- endpoint spectrum -----------------------------------------------------------------------------
v8 = list(csv.DictReader(open(os.path.join(V8, "results", "endpoint_spectrum.csv"))))
erows = []
for e in v8:
    a = Fraction(e["alpha"])
    lo = M_alpha(a)
    hi, u = spec_upper2(a)
    erows.append([e["alpha"], e["alpha_decimal"], e["best_lower"], e["best_upper"], str(down(lo, 6)),
                  str(up(hi, 6)), str(u.quantize(Decimal("0.0001"))), e["v008_width"],
                  str(up(up(hi, 6) - down(lo, 6), 6))])
with open(os.path.join(RES, "endpoint_spectrum.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["alpha", "alpha_decimal", "v008_lower", "v008_upper", "v009_lower", "v009_upper",
                "u_used", "v008_width", "v009_width"])
    w.writerows(erows)
say("endpoint spectrum")

arows = []
c1 = SECOND_ORDER()
c2 = QUAD()
for j in range(5, 31):
    a = Fraction(1, 2) - Fraction(1, 2 ** j)
    lo = M_alpha(a)
    hi, u = spec_upper2(a)
    ctx()
    eta = Decimal(1) / Decimal(2 ** j)
    two = 6 * eta * j + c1 * eta
    arows.append([f"2^-{j}", str(a), str(u.quantize(Decimal("0.0001"))), f"{lo:.15e}", f"{hi:.15e}",
                  fmt((lo - two) / eta ** 2, 6), fmt((hi - two) / eta ** 2, 6),
                  f"{(hi - lo) / eta ** (Decimal(8) / 3):.4f}"])
with open(os.path.join(RES, "endpoint_asymptotics.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["eta", "alpha", "u_used", "s_lower=M(eta)", "s_upper",
                "(s_lower - 6eta log2(1/eta) - c1 eta)/eta^2", "(s_upper - ...)/eta^2",
                "(s_upper - s_lower)/eta^(8/3)"])
    w.writerows(arows)
say("endpoint asymptotics")

# ---- pressure ------------------------------------------------------------------------------------------
v8p = {r["theta"]: r for r in csv.DictReader(open(os.path.join(V8, "results", "pressure_bounds.csv")))}
prow = []
a1, a2 = PRESSURE_CONST(), PRESS2()
for th in ["3", "4", "5", "6", "8", "10", "15", "20", "30", "40", "50", "60", "80", "100", "150", "200"]:
    T = Decimal(th)
    lo, af, P0 = press_lower2(T)
    hi, R = press_upper2(T)
    ctx()
    g6 = ((-T / 6) * ln2()).exp()
    r8 = v8p.get(th)
    n2lo = (lo - T / 2 - a1 * g6) / g6 ** 2
    n2hi = (hi - T / 2 - a1 * g6) / g6 ** 2
    prow.append([th, fmt(down(lo, 15), 15), fmt(up(hi, 15), 15), r8["Psi_lower"] if r8 else "",
                 r8["Psi_upper"] if r8 else "", f"{(hi - lo):.3e}", fmt(n2lo, 6), fmt(n2hi, 6), str(af)])
with open(os.path.join(RES, "pressure_bounds.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["theta", "Psi_lower", "Psi_upper", "v008_Psi_lower", "v008_Psi_upper", "width",
                "(Psi_lower - theta/2 - a1 2^(-theta/6)) 2^(theta/3)",
                "(Psi_upper - theta/2 - a1 2^(-theta/6)) 2^(theta/3)", "alpha used in lower bound"])
    w.writerows(prow)
say("pressure")

# ---- weighted bound on the frozen table ----------------------------------------------------------------
n = 0
mins = None
for u in ("2", "3", "4", "6", "8", "12"):
    W = W2_upper(u)
    ctx()
    lw = log2_dec(1 + W)
    for k in range(65):
        for l, a in enumerate(A[k]):
            if a:
                n += 1
                sl = Decimal(u) * (k - 2 * l) + l * lw - log2_dec(a)
                assert sl >= 0
                if k > 0:
                    mins = sl if mins is None or sl < mins else mins
S["coupled_bound_table_check"] = {"entry_u_pairs": n, "min_log2_slack_k_ge_1": str(down(mins, 6))}
say("table check")

json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=2)
print(json.dumps(S, indent=1))
