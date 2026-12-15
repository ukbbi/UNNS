"""AXA-I v002 - Structural neighbourhood expansion and intrinsic succession.
Generates every table cited in REGISTER.md.  Run from the release root:
    python scripts/run_axa2.py
Standard library only (Python 3.10+)."""
import csv
import json
import os
import shutil
import signal
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from axa2_common import (factorize, D_formula, admissible_labels, step, nbrs, labelled_nbrs, Uset,
                         Sigma_set, history_totals, rhythm_degrees, decode_rhythm, v2)

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
summary = {"release": "AXA-I v002"}
T0 = time.time()


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def save():
    with open(os.path.join(RES, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2, default=str)


# ---------------------------------------------------------------- AXA-T08 structural rhythm
rows = []
mism = 0
for k in range(2, 9):
    for a, m in ((0, 1), (1, 1), (3, 1), (0, 3), (2, 9), (5, 15)):
        deg = rhythm_degrees(k, a, m, 14)
        # direct count along the trajectory x_n = 2^(kn) 2^a m (labels N with N^(k-1) | x_n)
        for n in range(0, 15):
            x = 2 ** (k * n + a) * m
            if D_formula(x, k) != deg[n]:
                mism += 1
        inc = [deg[i + 1] - deg[i] for i in range(14)]
        rows.append((k, a, m, " ".join(map(str, deg[:10])), " ".join(map(str, inc[:12]))))
write_csv("rhythm.csv", ["k", "a", "m", "D_k(x_n), n=0..9", "increments, n=0..11"], rows)
ok = tot = 0
for k in range(2, 10):
    for a in range(0, 25):
        for m in range(1, 64, 2):
            tot += 1
            deg = rhythm_degrees(k, a, m, 2 * (k - 1) + 2)
            C = D_formula(m, k) if m > 1 else 1
            if decode_rhythm(deg) == (k, C, a % (k - 1)):
                ok += 1
summary["rhythm"] = {"closed_form_mismatches": mism, "decode_cases": tot, "decode_correct": ok}
# direct enumeration of labels (N^(k-1) | x by trial) for small trajectories
direct = 0
dm = 0
for k in range(2, 7):
    for a in range(0, 5):
        for n in range(0, 4):
            x = 2 ** (k * n + a)
            cnt = sum(1 for N in range(1, x + 1) if N ** (k - 1) <= x and x % N ** (k - 1) == 0)
            direct += 1
            if cnt != rhythm_degrees(k, a, 1, n)[n]:
                dm += 1
summary["rhythm"]["direct_label_count_cases"] = direct
summary["rhythm"]["direct_label_count_mismatches"] = dm

# ---------------------------------------------------------------- AXA-T09 / T10 degree-tie classification
class TO(Exception):
    pass


def alarm(_s, _f):
    raise TO()


signal.signal(signal.SIGALRM, alarm)
JMAX = 100
rows = []
unfactored = []
for j in range(1, JMAX + 1):
    signal.alarm(20)
    try:
        f = factorize(2 ** j + 1)
    except TO:
        unfactored.append(j)
        continue
    finally:
        signal.alarm(0)
    t = 1
    for e in f.values():
        t *= 2 * e + 1
    num, den = (j - 1) * t + 3, 2 * (t - 1)
    integral = num % den == 0
    n = num // den if integral else ""
    valid = bool(integral and j <= 2 * n)
    if integral:
        rows.append((j, "*".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(f.items())), t, n, valid))
write_csv("tie_classification.csv", ["j", "factorisation of 2^j+1", "t_j = tau((2^j+1)^2)",
                                     "n_j = ((j-1)t_j+3)/(2(t_j-1))", "valid (j <= 2 n_j)"], rows)
ties = {}
for j, _f, t, n, valid in rows:
    if valid:
        ties.setdefault(n, []).append(j)
write_csv("tie_census.csv", ["n", "alternative label exponents j", "number of ties"],
          [(n, " ".join(map(str, js)), len(js)) for n, js in sorted(ties.items())])
# direct census for n <= 32: degree of every elementary continuation y_j = 2^(2n-j) (2^j+1)^2 of 4^n,
# computed from the exponent vector of y_j (factorisations of 2^j+1 are cached and shared)
_fc = {}


def fact_odd(j):
    if j not in _fc:
        _fc[j] = factorize(2 ** j + 1)
    return _fc[j]


def D_of_y(n, j):
    d = (2 * n - j) + 1
    for e in fact_odd(j).values():
        d *= 2 * e + 1
    return d


direct_census = {}
for n in range(1, 33):
    for j in range(1, 2 * n + 1):
        if D_of_y(n, j) == 2 * n + 3:
            direct_census.setdefault(n, []).append(j)
# endpoint identity check for small n: y_j equals 4^n (2^j+1)^2 / 2^j and D_formula agrees
for n in range(1, 9):
    for j in range(1, 2 * n + 1):
        y = step(4 ** n, 2 ** j)
        assert y == 2 ** (2 * n - j) * (2 ** j + 1) ** 2 and D_formula(y) == D_of_y(n, j)
cls = {n: sorted(js) for n, js in ties.items() if n <= 32}
summary["ties"] = {"j_max": JMAX, "unfactored_j": unfactored,
                   "classification_census": {str(n): sorted(js) for n, js in sorted(ties.items())},
                   "direct_census_n_le_32": {str(n): js for n, js in direct_census.items()},
                   "agree_n_le_32": cls == direct_census,
                   "complete_for_n_le": (min(unfactored) - 1) // 2 if unfactored else JMAX // 2}

# ---------------------------------------------------------------- Lemma L01 and AXA-T16
bad = []
by_class = {"tau>=3": 0, "prime": 0, "one": 0}
ZMAX = 20000
for z in range(1, ZMAX + 1):
    U = Uset(z)
    t = len(nbrs(z))
    if t >= 3:
        by_class["tau>=3"] += 1
        if U != {4 * z}:
            bad.append((z, sorted(U)))
    elif t == 2:
        by_class["prime"] += 1
        if U != {4 * z, (z + 1) ** 2}:
            bad.append((z, sorted(U)))
    else:
        by_class["one"] += 1
        if U != {4}:
            bad.append((z, sorted(U)))
    if 4 * z not in U:
        bad.append((z, "4z not in U"))
summary["L01"] = {"z_max": ZMAX, "violations": bad[:5], "n_violations": len(bad), "classes": by_class}
sig_bad = []
XMAX = 250
for x in range(1, XMAX + 1):
    if Sigma_set(x) != {4 * x}:
        sig_bad.append(x)
summary["T16_sigma"] = {"x_max": XMAX, "violations": sig_bad}
# T15 elimination step: x = 1 has the single continuation 4; for a prime p the candidates are 4p and (p+1)^2,
# and 16p is not a continuation of (p+1)^2
elim = nbrs(1) == (4,)
for p in [p for p in range(2, 5000) if len(nbrs(p)) == 2]:
    if 16 * p in nbrs((p + 1) ** 2):
        elim = False
summary["T15_elimination_step"] = {"states_checked": "x=1 and primes below 5000", "ok": elim}

# ---------------------------------------------------------------- AXA-T13 / T14 neighbourhood expansion
exp_rows = []
fails = 0
for k in range(2, 7):
    xs = range(1, 1501)
    for x in xs:
        sx = 2 ** k * x
        G = set(nbrs(x, k))
        Gs = set(nbrs(sx, k))
        transported = {2 ** k * u for u in G}
        P = transported <= Gs
        I = len(transported) == len(G)
        new = Gs - transported
        a = v2(x)
        m = x >> a
        C = D_formula(m, k) if m > 1 else 1
        delta = C * ((a + k) // (k - 1) - a // (k - 1))
        if not (P and I and new and len(new) == delta and len(Gs) == len(G) + delta):
            fails += 1
        if k <= 4 and x <= 12:
            exp_rows.append((k, x, len(G), len(Gs), len(transported), len(new), delta))
write_csv("neighbourhood_expansion.csv", ["k", "x", "D(x)", "D(2^k x)", "|s(Gamma+(x))|",
                                          "new continuations", "closed-form increment"], exp_rows)
summary["expansion"] = {"k": "2..6", "x_max": 1500, "failures": fails}

# ---------------------------------------------------------------- independence countermodels
def check(adj, s, orbit_points):
    out = {"P": True, "I": True, "X": True, "F": True}
    for x in orbit_points:
        G = adj[x]
        T = {s[u] for u in G}
        out["P"] &= T <= set(adj[s[x]])
        out["I"] &= len(T) == len(G)
        out["X"] &= bool(set(adj[s[x]]) - T)
    return out


def orbit(s, o, n):
    r = [o]
    for _ in range(n):
        r.append(s[r[-1]])
    return r


models = {}
adj = {"a": ["b", "c"], "b": ["a", "d"], "c": [], "d": []}
s = {"a": "b", "b": "a", "c": "c", "d": "d"}
models["AXA-C02"] = (adj, s)
adj = {"a": ["b", "c", "d"], "b": ["a", "e", "f"], "c": [], "d": [], "e": [], "f": []}
s = {"a": "b", "b": "a", "c": "e", "d": "e", "e": "c", "f": "c"}
models["AXA-C03"] = (adj, s)
models["AXA-C04"] = ({"a": ["b"], "b": ["a"]}, {"a": "b", "b": "a"})
res = {}
for name, (adj, s) in models.items():
    r = check(adj, s, ["a", "b"])
    r["orbit"] = orbit(s, "a", 4)
    r["recurrent"] = r["orbit"][0] == r["orbit"][2]
    res[name] = r
# AXA-C05: infinite neighbourhoods, checked on the window c_0..c_(K-2) (the truncation artefact at c_(K-1) is excluded)
K = 60
inW = {i for i in range(K - 1)}
G_a = {("b",)} | {("c", i) for i in range(K)}
s5 = {("a",): ("b",), ("b",): ("a",)}
for i in range(K):
    s5[("c", i)] = ("c", i + 1)
trA = {s5[u] for u in [("b",)] + [("c", i) for i in range(K - 1)]}
Gb = {("a",)} | {("c", i) for i in range(K + 1)}
res["AXA-C05"] = {"window_K": K, "P_on_window": trA <= Gb, "I_on_window": len(trA) == K,
                  "X_witness": "c_0 is in Gamma+(b) and not in s(Gamma+(a))", "F": False,
                  "orbit": ["a", "b", "a", "b", "a"], "recurrent": True}
summary["independence"] = res

# ---------------------------------------------------------------- history cross-check against the frozen Binary Architecture baseline
kmax = 64
F = history_totals(kmax)
ref_path = os.path.join(RES, "inherited_BIA_I_v004_power_history_totals.csv")
src = "/mnt/user-data/uploads/PROJECTS/UNNS_BINARY_ARCHITECTURE/investigations/BIA_I_v004/results/power_history_totals.csv"
if not os.path.exists(ref_path) and os.path.exists(src):
    shutil.copy(src, ref_path)
agree = None
if os.path.exists(ref_path):
    ref = {int(r["k"]): int(r["H(2^k)"]) for r in csv.DictReader(open(ref_path))}
    agree = all(F[k] - 1 == ref[k] for k in range(kmax + 1))
summary["history_crosscheck"] = {"kmax": kmax, "agrees_with_frozen_BIA_I_v004": agree}

summary["seconds_total"] = round(time.time() - T0)
save()
print(json.dumps(summary, indent=1, default=str))
