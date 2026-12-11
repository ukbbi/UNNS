"""BIA-I v010 generator: five-label resource system, optimal prime-5 density, the exact eta^(8/3)
entropy contribution, the third pressure correction, content entropy by label class, and the
digit-level transducer model.  Standard library only.
Run from the release root:  python scripts/run_bia10.py"""
import csv
import json
import os
import sys
import time
from decimal import Decimal
from fractions import Fraction

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia10_common import (ROOT, V8, ctx, ln2, log2_dec, down, up, sat_count, GAMMA, KAPPA5, COEF_SPEC,  # noqa
                          COEF_PRESS, G_rate, xi_opt, G_minus_M, M_alpha, spec_upper3, press_upper3,
                          press_lower3, count_five, U_count, rho_tilde, BETA, W7, KAPPA, split_label,
                          transduce, reachable_residuals, steps)
from math import log2 as flog2

RES = os.path.join(ROOT, "results")
t0 = time.time()
S = {"release": "BIA-I v010"}


def say(m):
    print(f"{m} ({time.time() - t0:.0f}s)", flush=True)


def fmt(x, n=6):
    return f"{x:.{n}f}"


ctx()
S["constants"] = {"gamma=2^(5/9)": str(down(GAMMA(), 15)), "kappa5=3*2^(-10/9)": str(down(KAPPA5(), 15)),
                  "96/ln2": str(down(COEF_SPEC(), 12)), "kappa5/(2 ln2)=3/(2^(19/9) ln2)": str(down(COEF_PRESS(), 12)),
                  "efficiency_exponent_label_7": str(down(3 * log2_dec(1 / rho_tilde(7, BETA())), 6))}

# ---- exact five-label counts along rays (BIA-74, BIA-75, BIA-76) -----------------------------------
rows = []
for (p, q, ns) in ((9, 20, (1, 2, 3, 5, 8, 10, 15, 20)), (7, 15, (1, 2, 3, 5, 8, 10)), (2, 5, (1, 2, 4, 8, 16, 32, 40))):
    a = Fraction(p, q)
    xs = xi_opt(a)
    Gs = G_rate(a, xs)
    Mv = M_alpha(a) if a > Fraction(3, 7) else None
    for n in ns:
        k, l = q * n, p * n
        r = k - 2 * l
        d = count_five(k, l)
        if not d:
            continue
        tot = sum(d.values())
        mode = max(d, key=d.get)
        if r >= 0 and a > Fraction(3, 7):
            assert d.get(0, 0) == sat_count(r, l)
        ctx()
        rows.append([str(a), n, k, l, r, tot, d.get(0, 0), fmt(Decimal(1) - Decimal(d.get(0, 0)) / tot, 4),
                     fmt(log2_dec(tot) / k), fmt(Gs), fmt(Mv) if Mv is not None else "", mode, fmt(xs * k, 2)])
    say(f"five-label counts alpha={a}")
with open(os.path.join(RES, "five_label_counts.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["alpha", "n", "k", "l", "r", "N5 (all five-label histories to 1)", "N5 with b=0 (= S_r)",
                "share with b>=1", "(1/k) log2 N5", "G(xi*)", "M(eta) (alpha>3/7)", "modal b", "xi* k"])
    w.writerows(rows)

# ---- optimal prime-5 density law and the entropy gain (BIA-76, BIA-77) ----------------------------------
rows = []
for j in list(range(4, 21)) + [25, 30, 35, 40]:
    eta = Decimal(1) / Decimal(2 ** j)
    ctx(80)
    d, xi = G_minus_M(eta)
    e83 = eta ** (Decimal(8) / 3)
    rows.append([f"2^-{j}", f"{xi / (32 * e83):.10f}", f"{1 + 70 * eta / 3:.10f}", f"{d / e83:.8f}",
                 f"{3 * xi / (ln2() * e83):.8f}"])
with open(os.path.join(RES, "optimal_density.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["eta", "xi*/(32 eta^(8/3))", "1 + 70 eta/3", "(G(xi*) - M)/eta^(8/3)", "3 xi*/(ln2 eta^(8/3))"])
    w.writerows(rows)
say("optimal density")

rows = []
c = COEF_SPEC()
for j in (5, 6, 8, 10, 12, 15, 20, 25, 30, 35, 40):
    a = Fraction(1, 2) - Fraction(1, 2 ** j)
    eta = Decimal(1) / Decimal(2 ** j)
    ctx(80)
    lo, xi = G_minus_M(eta)
    hi, u = spec_upper3(a)
    e83 = eta ** (Decimal(8) / 3)
    ctx(60)
    uppr = (hi - M_alpha(a)) / e83
    rows.append([f"2^-{j}", str(u.quantize(Decimal("0.001"))), f"{lo / e83:.8f}", f"{uppr:.8f}",
                 f"{(uppr - c) / eta ** (Decimal(2) / 9 * 0 + (3 * log2_dec(1 / rho_tilde(7, BETA())) - Decimal(8) / 3)):.4f}"])
with open(os.path.join(RES, "eta83_squeeze.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["eta", "u used", "(G(xi*) - M)/eta^(8/3)  [lower]", "(rigorous upper - M)/eta^(8/3)",
                "(upper - 96/ln2)/eta^(e7 - 8/3), e7 = 3 log2(1/rho~7)"])
    w.writerows(rows)
say("eta^(8/3) squeeze")

# ---- third pressure correction (BIA-78) ----------------------------------------------------------------
rows = []
cp = COEF_PRESS()
for th in (20, 40, 60, 80, 100, 120):
    T = Decimal(th)
    hi, P0 = press_upper3(T)
    lo, a_used, xi_used, _ = press_lower3(T)
    ctx(60)
    sc = ((4 * T / 9) * ln2()).exp()
    rows.append([th, f"{P0:.30f}", f"{(lo - P0) * sc:.8f}", f"{(hi - P0) * sc:.8f}", f"{cp:.8f}", f"{up(hi - lo, 3):.3e}"])
with open(os.path.join(RES, "pressure_third.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["theta", "P0 (saturated pressure)", "(Psi_lower - P0) 2^(4theta/9)", "(Psi_upper - P0) 2^(4theta/9)",
                "limit 3/(2^(19/9) ln2)", "bracket width"])
    w.writerows(rows)
say("pressure third")

# ---- five-label spectrum (BIA-75) ----------------------------------------------------------------------
rows = []
for a in [Fraction(x) for x in ("12/25", "6/13", "7/15", "9/20", "4/9", "13/30", "3/7", "2/5", "9/23", "3/8")]:
    eta = Fraction(1, 2) - a
    try:
        xs = xi_opt(a)
        Gs = G_rate(a, xs)
    except ValueError:
        continue
    ctx()
    rows.append([str(a), fmt(float(a), 6), fmt(Gs), fmt(M_alpha(a)) if a > Fraction(3, 7) else "",
                 fmt(Gs - M_alpha(a), 6) if a > Fraction(3, 7) else "", fmt(xs, 8)])
with open(os.path.join(RES, "five_label_spectrum.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["alpha", "alpha decimal", "sup_xi G (lower bound for s)", "M(eta)", "gain G - M", "xi*"])
    w.writerows(rows)
say("five-label spectrum")

# ---- content entropy by label class (BIA-79) --------------------------------------------------------------
sys.path.insert(0, os.path.join(V8, "scripts"))
from bia8_common import label_multisets, entropy_bits  # noqa: E402
from collections import Counter  # noqa: E402
rows = []
for k in range(4, 41, 4):
    ms = label_multisets(k, 1)
    F = sum(ms.values())
    ctx()
    HW = log2_dec(F)
    HM = entropy_bits(list(ms.values()))
    co = Counter()
    for mm, cc in ms.items():
        co[tuple(sum(1 for d in mm if d == q) for q in range(2, 7))] += cc
    HC = entropy_bits(list(co.values()))
    types = sum(cc * len(set(mm)) for mm, cc in ms.items()) / F
    rows.append([k, F, len(ms), len(co), fmt(HW), fmt(HM), fmt(HC), fmt(HM - HC), fmt(HM / HW, 4),
                 fmt(HC / HW, 4), fmt((HM - HC) / HW, 4), fmt(5 * flog2(k // 2 + 1), 3), fmt(types, 3)])
with open(os.path.join(RES, "content_by_class.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["k", "F(2^k)", "label multisets", "coarse contents (n2..n6)", "H(W)", "H(M)", "H(C)", "H(M|C)",
                "H(M)/H(W)", "H(C)/H(W)", "H(M|C)/H(W)", "bound 5 log2(k/2+1) on H(C)", "mean distinct labels"])
    w.writerows(rows)
S["content_k40"] = dict(zip(["k", "F", "multisets", "coarse", "HW", "HM", "HC", "HT", "sh_M", "sh_C", "sh_T"],
                            [str(x) for x in rows[-1][:11]]))
say("content by class")

# ---- transducer model (BIA-80) ---------------------------------------------------------------------------
rows = []
for d in list(range(2, 31)) + [48, 60]:
    a, t = split_label(d)
    A, Q = d - 1, t * t
    states = reachable_residuals(d)
    assert states == set(range(-Q + 1, A))
    rows.append([d, a, t, A, Q, f"[{-Q + 1}, {A - 1}]", len(states), t * t + d - 2, fmt(flog2(len(states)), 3)])
with open(os.path.join(RES, "transducer_states.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["d", "a", "t (odd part)", "A=d-1", "Q=t^2", "residual interval", "reachable residuals",
                "t^2 + d - 2", "log2 states"])
    w.writerows(rows)
say("transducer states")

json.dump(S, open(os.path.join(RES, "summary.json"), "w"), indent=2)
print(json.dumps(S, indent=1))
