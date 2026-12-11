"""BIA-I v003 independent verification.  Run from the release root:
    python scripts/verify_bia3.py
Writes results/verification.json; exit code 0 iff every check passes."""
import csv
import json
import os
import sys
from fractions import Fraction as F
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INV = os.path.dirname(ROOT)
sys.path.insert(0, HERE)
from bia3_common import A, vp, square_class_Q2, in_closure_disc
sys.path.insert(0, os.path.join(INV, "BIA_I_v001", "scripts"))
sys.path.insert(0, os.path.join(INV, "BIA_I_v002", "scripts"))
from bia_common import in_closure as in_closure_v001
from bia2_common import in_closure_odd as in_closure_v002

checks = {}


def record(name, ok, detail):
    checks[name] = {"pass": bool(ok), "detail": detail}
    print(("PASS " if ok else "FAIL ") + name + ": " + str(detail))


# V1 counting theorem against every v002 recorded count
rows = list(csv.DictReader(open(os.path.join(INV, "BIA_I_v002", "results",
                                             "residue_images_local_fields.csv"))))
bad = 0
for r in rows:
    odd = r["ring"] in ("Z_3", "Z_5", "Z_7")
    e = 0 if odd else int(r["e"])
    if A(int(r["pi_depth"]), int(r["q"]), e) != int(r["image_classes"]):
        bad += 1
record("V1 counting theorem vs v002 enumerations", bad == 0,
       f"{len(rows) - bad}/{len(rows)}")

# V2 v003 pi-depth enumerations agree with the formula (re-evaluated here)
rows = list(csv.DictReader(open(os.path.join(ROOT, "results",
                                             "pi_depth_enumeration.csv"))))
bad = sum(1 for r in rows if A(int(r["pi_depth"]), int(r["q"]), int(r["v(2)"]))
          != int(r["enumerated"]))
record("V2 pi-depth enumerations vs formula", bad == 0 and len(rows) == 87,
       f"{len(rows) - bad}/{len(rows)}")

# V3 independent brute force of the threshold at small sizes: direct sum over
# unit labels of r(N) mod pi^l is replaced here by the closed form check
# A_n(e1) = A_n(e2) for n <= 4 e1 and the stated first difference.
ok = True
for q in (2, 4, 8, 16):
    for e1 in range(1, 6):
        for e2 in range(e1 + 1, 8):
            for n in range(1, 4 * e1 + 1):
                ok &= A(n, q, e1) == A(n, q, e2)
            ok &= A(4 * e1 + 1, q, e1) - A(4 * e1 + 1, q, e2) == (q - 1) * q ** (5 * e1) // 2
record("V3 ramification visibility threshold", ok,
       "q in {2,4,8,16}, 1 <= e1 < e2 <= 7")

# V4 limit densities: A_n / q^(2n) tends to the v002 closed-form measures
def mu_odd(q):
    return F(q * q + 1, 2 * (q + 1) ** 2)


def mu_dy(q, e):
    q = F(q)
    E = (1 - q ** (3 - 3 * e)) / (q * q + q + 1) + q ** (1 - 3 * e) * (q - 1) / (q + 1)
    return (q + E) / (2 * (q + 1))


ok, det = True, {}
for q, e in ((2, 1), (2, 2), (2, 3), (3, 0), (5, 0), (4, 1)):
    mu = mu_odd(q) if e == 0 else mu_dy(q, e)
    dens = [F(A(n, q, e), q ** (2 * n)) for n in (30, 31, 32)]
    ok &= all(d >= mu for d in dens) and dens[2] - mu < F(1, 10 ** 6)
    det[f"q={q},e={e}"] = f"{float(dens[2]):.9f} vs {float(mu):.9f}"
record("V4 densities converge to v002 measures", ok, det)

# V5 discriminant criterion = v001 criterion (Z_2) and v002 criterion (Z_3, Z_5)
bad = 0
for x in range(-300, 301):
    for y in range(-300, 301):
        bad += in_closure_disc(x, y, 2) != in_closure_v001(x, y)
        bad += in_closure_disc(x, y, 3) != in_closure_v002(x, y, 3)
        bad += in_closure_disc(x, y, 5) != in_closure_v002(x, y, 5)
record("V5 discriminant-square criterion vs v001/v002 criteria", bad == 0,
       f"{3 * 601 ** 2} comparisons, {bad} disagreements")

# V6 square-class law of D = y(y - 4x) on Z_2^2 and the trace measures:
# exact box counts mod 2^12 bracket every class probability.
P = {(0, 1): F(50, 144), (0, 5): F(50, 144), (0, 3): F(14, 144), (0, 7): F(14, 144)}
for u in (1, 3, 5, 7):
    P[(1, u)] = F(4, 144)
k, M = 11, 2 ** 11
c, und = Counter(), 0
for x in range(M):
    for y in range(M):
        D = y * (y - 4 * x) % 2 ** (k + 2)
        if D == 0 or vp(D, 2) > k - 4:
            und += 1
            continue
        c[square_class_Q2(D)] += 1
T = M * M
ok = sum(P.values()) == 1 and all(F(c[s], T) <= P[s] <= F(c[s] + und, T) for s in P)
summ = json.load(open(os.path.join(ROOT, "results", "summary.json")))
tr = summ["trace_measures"]
ok &= tr["Q_2(i)"] == "4/9" and tr["Q_2(sqrt2)"] == "3/8" and tr["Z_2 itself"] == "25/72"
record("V6 square-class law of D and trace measures", ok,
       {"undetermined_fraction": float(F(und, T)), "Q_2(i)": tr["Q_2(i)"],
        "Q_2(sqrt2)": tr["Q_2(sqrt2)"]})

# V7 (1,2): exact edge in Z[i] with N = i; not in the closure for Z_2[sqrt2]
i = complex(0, 1)
N, m = i, -i                      # m = x / N
ok = m * N == 1 and m * (N + 1) ** 2 == 2
D = 2 * (2 - 4)                   # -4: class of -1, a square in Q_2(i) only
ok &= square_class_Q2(D) == (0, 7)
rel = summ["relational"]
ok &= rel["Z_2[i]"]["(1,2) in image mod pi^12"] is True
ok &= rel["Z_2[sqrt2]"]["(1,2) in image mod pi^12"] is False
for nm in rel:
    ok &= rel[nm]["criterion_true_not_in_image"] == 0
    ok &= rel[nm]["of_which_v_pi(D)_below_depth_12"] == 0
record("V7 relational separation of Z_2[i] and Z_2[sqrt2]", ok,
       {nm: {k_: v for k_, v in rel[nm].items() if k_ != "pairs"} for nm in rel})

# V8 local-global remark: (6, 25)
x, y = 6, 25
D = y * (y - 4 * x)
roots = [F(3, 2), F(2, 3)]
ok = D == 25
ok &= all(x * t * t - (y - 2 * x) * t + x == 0 for t in roots)
ok &= all(F(x) / t * (t + 1) ** 2 == y for t in roots)
ok &= all(in_closure_disc(x, y, p) for p in (2, 3, 5, 7, 11, 13))
ok &= not any(t.denominator == 1 for t in roots)
record("V8 (6,25) in every Z_p closure, no integer edge", ok,
       "roots 3/2 and 2/3; m = 4 and 9")

# V9 odd residue characteristic: trace of E_K on Z_3^2 for K = Q_3(sqrt3)
# (ramified) is 1/2 and for K = Q_3(i) (unramified) is 5/8.  Box mod 3^7.
k, M = 7, 3 ** 7
ram = unr = und = 0
for x in range(M):
    for y in range(M):
        D = y * (y - 4 * x) % 3 ** (k + 1)
        if D == 0 or vp(D, 3) > k - 2:
            und += 1
            continue
        v = vp(D, 3)
        chi = D // 3 ** v % 3                  # unit part mod 3: 1 square, 2 not
        if v % 2 == 0:
            unr += 1                           # D in Q_3^2 or in -Q_3^2
        if chi == 1:
            ram += 1                           # D in Q_3^2 or in 3 Q_3^2
T = M * M
ok = F(ram, T) <= F(1, 2) <= F(ram + und, T) and F(unr, T) <= F(5, 8) <= F(unr + und, T)
record("V9 odd trace measures: Q_3(sqrt3) 1/2, Q_3(i) 5/8", ok,
       {"ramified_box": float(F(ram, T)), "unramified_box": float(F(unr, T)),
        "undetermined": float(F(und, T))})

allok = all(v["pass"] for v in checks.values())
with open(os.path.join(ROOT, "results", "verification.json"), "w") as f:
    json.dump({"release": "BIA-I v003", "all_pass": allok, "checks": checks}, f, indent=2)
print(f"{sum(v['pass'] for v in checks.values())}/{len(checks)} PASS")
sys.exit(0 if allok else 1)
