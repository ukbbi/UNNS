"""BIA-I v006 independent verification (standard library).  Run from the
release root:   python scripts/verify_bia6.py
Writes results/verification.json; exit code 0 iff no check fails."""
import csv
import hashlib
import json
import os
import random
import sys
from decimal import Decimal
from fractions import Fraction

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia6_common import (ROOT, V5, make_Q, load_layers, log2_dec, sigma_upper, h_lower,  # noqa
                         weighted_max_exact, Z_dec, moments_dec, ln2, g_upper, sig_table,
                         down, up)
sys.path.insert(0, os.path.join(V5, "scripts"))
from bia5_common import layer_polynomial_direct, predecessors  # noqa: E402

RES = os.path.join(ROOT, "results")
KMAX = 64
checks = {}


def ok(name, cond, detail):
    checks[name] = {"status": "PASS" if cond else "FAIL", "detail": detail}
    print(f"{checks[name]['status']} {name}: {detail}", flush=True)


A = load_layers()
summary = json.load(open(os.path.join(RES, "summary.json")))

# V1 ------------------------------------------------------------------------
man = json.load(open(os.path.join(V5, "MANIFEST.json")))["sha256"]
src = "results/ancestry_polynomials.csv"
sha = hashlib.sha256(open(os.path.join(V5, src), "rb").read()).hexdigest()
Q = make_Q()
same = all(Q(k, 1) == A[k] for k in range(KMAX + 1))
direct = all(layer_polynomial_direct(2 ** k) == A[k] for k in range(25))
ok("V1 layer table (BIA-39 input)", sha == man[src] and same and direct,
   f"v005 {src} matches its manifest hash; odd-core recursion reproduces all {KMAX + 1} "
   f"polynomials; direct predecessor recursion agrees for k <= 24")

# V2 ------------------------------------------------------------------------
real = all(len(A[k]) == k // 2 + 1 and min(A[k]) >= 1 for k in range(KMAX + 1))
top = all(A[k][-1] == 1 for k in range(0, KMAX + 1, 2))
ok("V2 every depth 0..floor(k/2) is realised (BIA-44)", real and top,
   f"A_(k,l) >= 1 for 0 <= l <= floor(k/2), k <= {KMAX}; A_(k,k/2) = 1 for even k")

# V3 ------------------------------------------------------------------------
thetas = [(-2, 1), (-1, 1), (-1, 2), (0, 1), (1, 2), (1, 1), (2, 1)]
n = fails = 0
Pq = {(p, q): {k: weighted_max_exact(A[k], p, q) for k in range(1, KMAX + 1)} for p, q in thetas}
for (p, q), P in Pq.items():
    for k in range(1, KMAX):
        for m in range(1, KMAX - k + 1):
            n += 1
            fails += P[k + m] < P[k] * P[m]
sand = 0
for p in (-2, -1, 0, 1, 2):
    for k in range(1, KMAX + 1):
        Z = sum(Fraction(a) * Fraction(2) ** (p * l) for l, a in enumerate(A[k]))
        Pk = Pq[(p, 1)][k]
        sand += not (Pk <= Z <= (k // 2 + 1) * Pk)
ok("V3 weighted supermultiplicativity and sandwich (BIA-40)", fails == 0 and sand == 0,
   f"P_(k+m)(theta) >= P_k(theta) P_m(theta) exactly for theta in {{-2,-1,-1/2,0,1/2,1,2}}: "
   f"{n:,} inequalities, {fails} failures; P_k <= Z_k <= (floor(k/2)+1) P_k for integer "
   f"theta in [-2, 2], k <= {KMAX}: {sand} failures")

# V4 ------------------------------------------------------------------------
worst = Decimal(0)
h = Decimal("1e-12")
for k in (16, 32, 64):
    for th in (Decimal(-1), Decimal(0), Decimal(1)):
        lz, m1, var = moments_dec(A[k], th)
        lp = Z_dec(A[k], th + h).ln() / ln2()
        lm = Z_dec(A[k], th - h).ln() / ln2()
        d1 = (lp - lm) / (2 * h)
        d2 = (lp - 2 * lz + lm) / (h * h)
        worst = max(worst, abs(d1 - m1) / m1, abs(d2 - ln2() * var) / (ln2() * var))
ok("V4 derivative identities (BIA-41 b)", worst < Decimal("1e-10"),
   f"d/dtheta log2 Z_k = E_theta[L_k] and d^2/dtheta^2 log2 Z_k = ln2 Var_theta[L_k] at "
   f"k in {{16,32,64}}, theta in {{-1,0,1}}; largest relative difference {worst:.1e} "
   f"(central differences, step 1e-12, 50 digits)")

# V5 ------------------------------------------------------------------------
hl = h_lower()
res, rep = [], []
for alpha, s in (("0.0103", "1.015"), ("0.4336", "3.88"), ("0.01", "1.02"), ("0.45", "4")):
    sig = sigma_upper(Decimal(s), 20000)
    rate = Decimal(s) + Decimal(alpha) * (log2_dec(sig) + Decimal("1e-30"))
    res.append(hl - rate)
    rep.append(f"alpha {alpha}, s {s}: margin {hl - rate:.3e}")
s4 = sigma_upper(Decimal(4), 20000)
ok("V5 depth localization (BIA-43)", all(r > 0 for r in res) and s4 < Decimal("0.01"),
   "; ".join(rep) + f"; sigma(4) <= {s4:.6f} < 0.01; h_BIA >= log2(211/100) >= {hl}")

# V6 ------------------------------------------------------------------------
cnt = bad = 0
for s in ("1.015", "1.547", "3.88"):
    ls = log2_dec(sigma_upper(Decimal(s), 4000)) + Decimal("1e-30")
    for k in range(1, KMAX + 1):
        for l, a in enumerate(A[k]):
            cnt += 1
            bad += log2_dec(a) > Decimal(s) * k + l * ls
ok("V6 layer upper bound A_(k,l) <= 2^(sk) sigma(s)^l (BIA-43)", bad == 0,
   f"{cnt:,} layer values (s in {{1.015, 1.547, 3.88}}, k <= {KMAX}), {bad} violations")

# V7 ------------------------------------------------------------------------
pr = list(csv.DictReader(open(os.path.join(RES, "pressure.csv"))))
sp = list(csv.DictReader(open(os.path.join(RES, "spectrum_bounds.csv"))))
order = all(Decimal(r["Psi_lower"]) <= Decimal(r["Psi_upper"]) for r in pr) and \
    all(Decimal(r["s_lower"]) <= Decimal(r["s_upper"]) for r in sp)
random.seed(6)
ST = sig_table()
mism = 0
for r in random.sample(sp, 25):
    a = Fraction(r["alpha"])
    lb = max(log2_dec(A[k][int(a * k)]) / k for k in range(a.denominator, KMAX + 1, a.denominator))
    mism += str(down(lb, 6)) != r["s_lower"] or str(up(g_upper(a, ST), 6)) != r["s_upper"]
for r in pr:
    th = Decimal(r["theta"])
    if th >= 1:
        lb = max(max(log2_dec(x) + th * l for l, x in enumerate(A[k])) / k
                 for k in range(1, KMAX + 1))
        mism += str(down(lb, 6)) != r["Psi_lower"]
mono = all(Decimal(pr[i]["Psi_lower"]) <= Decimal(pr[i + 1]["Psi_lower"]) for i in range(len(pr) - 1))
ok("V7 pressure and spectrum envelopes (BIA-41, BIA-45)", order and mism == 0 and mono,
   f"lower <= upper in all {len(pr)} pressure rows and {len(sp)} spectrum rows; 25 spectrum "
   f"rows and the theta >= 1 pressure rows recomputed, {mism} mismatches; lower pressure "
   f"envelope nondecreasing")

# V8 ------------------------------------------------------------------------
worst, ident = Decimal(0), True
for k in range(2, KMAX + 1):
    Fk = sum(A[k])
    ch = [sum(Q(k - 2 * j, (1 << j) - 1)) for j in range(1, k // 2 + 1)]
    if k <= 24:
        ident &= sorted(ch) == sorted(sum(layer_polynomial_direct(p)) for p in predecessors(2 ** k))
    ident &= 1 + sum(ch) == Fk
    ps = [Decimal(1) / Fk] + [Decimal(c) / Fk for c in ch]
    Hb = -sum(p * log2_dec(p) for p in ps)
    rem = sum(Decimal(c) / Fk * log2_dec(c) for c in ch)
    worst = max(worst, abs(Hb + rem - log2_dec(Fk)))
ok("V8 Shannon branch decomposition (BIA-41 c)", ident and worst < Decimal("1e-40"),
   f"F(2^k) = 1 + sum_j F(2^(k-2j)(2^j-1)) exactly for 2 <= k <= {KMAX} (children checked "
   f"against direct predecessors for k <= 24); log2 F = branch entropy + expected remaining "
   f"entropy, largest residual {worst:.1e}")

# V9 ------------------------------------------------------------------------
loc = summary["localization"]
cons = (summary["h_lower"] == str(hl) and all(Decimal(v["margin"]) > 0 for v in loc.values())
        and summary["entropy_decomposition"]["children_sum_identity"] is True
        and summary["pressure_theta0"]["Psi_lower"] == str(down(hl, 6)))
ok("V9 recorded results consistent", cons,
   "summary.json: h lower bound, four positive localization margins, decomposition identity, "
   "theta = 0 pressure lower bound")

passed = sum(c["status"] == "PASS" for c in checks.values())
out = {"release": "BIA-I v006", "checks": checks, "passed": passed, "total": len(checks)}
json.dump(out, open(os.path.join(RES, "verification.json"), "w"), indent=2)
print(f"{passed}/{len(checks)} PASS")
sys.exit(0 if passed == len(checks) else 1)
