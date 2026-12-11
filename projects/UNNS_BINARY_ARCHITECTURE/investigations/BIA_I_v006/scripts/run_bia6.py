"""BIA-I v006 generator: ancestry pressure, depth spectrum bounds, depth
localization and the Shannon branch decomposition.  Standard library only.
Run from the release root:   python scripts/run_bia6.py
Writes results/pressure.csv, results/spectrum_bounds.csv,
results/entropy_decomposition.csv and results/summary.json."""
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
from bia6_common import (ROOT, make_Q, load_layers, log2_dec, down, up, sigma_upper,  # noqa
                         h_lower, moments_dec, g_upper, sig_table, ln2)

RES = os.path.join(ROOT, "results")
KMAX = 64
H_UPPER = Decimal("1.547")
t0 = time.time()
A = load_layers()
summary = {"release": "BIA-I v006", "kmax": KMAX, "source_layers":
           "BIA_I_v005/results/ancestry_polynomials.csv"}
hl = h_lower()
summary["h_lower"] = str(hl)
LOG2A = {k: [log2_dec(a) for a in A[k]] for k in range(1, KMAX + 1)}

# ---- rigorous sigma table ------------------------------------------------
ST = sig_table()
print(f"sigma table: {len(ST)} values of s ({time.time()-t0:.0f}s)", flush=True)

# ---- pressure ------------------------------------------------------------
rows = []
for i in range(-16, 17):
    th = Decimal(i) / 4
    data_lb = max(max(LOG2A[k][l] + th * l for l in range(len(A[k]))) / k
                  for k in range(1, KMAX + 1))
    cert_lb = hl + min(Decimal(0), th / 2)
    lb = max(data_lb, cert_lb)
    ub1 = min(s + max(Decimal(0), ls + th) / 2 for s, ls in ST)
    ub = min(ub1, H_UPPER + max(Decimal(0), th / 2))
    lz, m1, var = moments_dec(A[KMAX], th)
    rows.append([str(th), str(down(lb, 6)), "data" if data_lb >= cert_lb else "certificate",
                 str(up(ub, 6)), f"{lz / KMAX:.6f}", f"{m1 / KMAX:.6f}", f"{var / KMAX:.6f}"])
with open(os.path.join(RES, "pressure.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["theta", "Psi_lower", "lower_source", "Psi_upper",
                "log2 Z_64(theta)/64", "E_theta[L_64]/64", "Var_theta[L_64]/64"])
    w.writerows(rows)
print(f"pressure: {len(rows)} rows ({time.time()-t0:.0f}s)", flush=True)

# ---- spectrum bounds -------------------------------------------------------
alphas = sorted({Fraction(l, k) for k in range(1, KMAX + 1) for l in range(k // 2 + 1)})
srows = []
for a in alphas:
    best, arg = None, None
    for k in range(a.denominator, KMAX + 1, a.denominator):
        v = LOG2A[k][int(a * k)] / k
        if best is None or v > best:
            best, arg = v, k
    g = g_upper(a, ST)
    srows.append([f"{a.numerator}/{a.denominator}", f"{float(a):.6f}", str(down(best, 6)),
                  arg, str(up(g, 6))])
with open(os.path.join(RES, "spectrum_bounds.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["alpha", "alpha_decimal", "s_lower", "attained_at_k", "s_upper"])
    w.writerows(srows)
print(f"spectrum: {len(srows)} rows ({time.time()-t0:.0f}s)", flush=True)

# ---- depth localization (BIA-43) ------------------------------------------
loc = {}
for name, alpha, s in (("lower", "0.0103", "1.015"), ("upper", "0.4336", "3.88"),
                       ("review_lower", "0.01", "1.02"), ("review_upper", "0.45", "4")):
    sig = sigma_upper(Decimal(s), 20000)
    ls = log2_dec(sig) + Decimal("1e-30")
    rate = Decimal(s) + Decimal(alpha) * ls
    loc[name] = {"alpha": alpha, "s": s, "sigma_upper": str(up(sig, 12)),
                 "rate_upper": str(up(rate, 12)), "margin": str(down(hl - rate, 12))}
summary["localization"] = loc
L64 = A[KMAX]
tot = sum(L64)
inside = sum(a for l, a in enumerate(L64) if Decimal("0.0103") < Decimal(l) / KMAX < Decimal("0.4336"))
summary["k64_uniform_mass_outside"] = f"{(tot - inside) / tot:.3e}"
print(f"localization done ({time.time()-t0:.0f}s)", flush=True)

# ---- Shannon branch decomposition (BIA-41 c) ------------------------------
Q = make_Q()
erows, ident = [], True
for k in range(2, KMAX + 1):
    Fk = sum(Q(k, 1))
    assert Q(k, 1) == A[k] + (0,) * (len(Q(k, 1)) - len(A[k]))
    ch = {j: sum(Q(k - 2 * j, (1 << j) - 1)) for j in range(1, k // 2 + 1)}
    ident &= (1 + sum(ch.values()) == Fk)
    S = log2_dec(Fk)
    p0 = Decimal(1) / Decimal(Fk)
    ps = {j: Decimal(v) / Decimal(Fk) for j, v in ch.items()}
    Hb = -p0 * log2_dec(p0) - sum(p * log2_dec(p) for p in ps.values())
    rem = sum(ps[j] * log2_dec(ch[j]) for j in ch)
    jmax = max(ch, key=ch.get)
    erows.append([k, Fk, f"{S:.6f}", f"{Hb:.6f}", f"{rem:.6f}", f"{(Hb + rem - S):.2e}",
                  jmax, f"{ps[jmax]:.6f}"])
with open(os.path.join(RES, "entropy_decomposition.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["k", "F(2^k)", "S=log2 F", "branch_entropy", "expected_remaining_entropy",
                "identity_residual", "dominant_j (d=2^j)", "dominant_probability"])
    w.writerows(erows)
summary["entropy_decomposition"] = {"children_sum_identity": ident, "kmax": KMAX}
print(f"entropy decomposition done ({time.time()-t0:.0f}s)", flush=True)

summary["pressure_theta0"] = {"Psi_lower": rows[16][1], "Psi_upper": rows[16][3],
                              "E0[L_64]/64": rows[16][5]}
with open(os.path.join(RES, "summary.json"), "w") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary["localization"], indent=1))
