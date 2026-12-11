"""BIA-I v005 independent verification (standard library).  V7 recomputes the
C3 certificate only when called with --c3 (about 6 GB of memory and a C
compiler); otherwise it is reported as SKIPPED.  Run from the release root:
    python scripts/verify_bia5.py [--c3]
Writes results/verification.json; exit code 0 iff no check fails."""
import csv
import gzip
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from math import isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
sys.path.insert(0, HERE)
from bia5_common import (layer_polynomials, layer_polynomial_direct, histories_of_length,
                         is_history, upper_series_bound, realisation_threshold, build,
                         scc_of_one, gauge_weight, predecessors)
sys.setrecursionlimit(100000)
checks = {}


def record(name, status, detail):
    checks[name] = {"status": status, "detail": detail}
    print(f"{status} {name}: {detail}", flush=True)


def ok(name, cond, detail):
    record(name, "PASS" if cond else "FAIL", detail)


# exact tables
v004 = {int(r["k"]): int(r["H(2^k)"]) for r in csv.DictReader(open(os.path.join(
    ROOT, "..", "BIA_I_v004", "results", "power_history_totals.csv")))}
Q = {}
for r in csv.reader(open(os.path.join(RES, "ancestry_polynomials.csv"))):
    if r[0] == "k":
        continue
    Q[int(r[0])] = tuple(int(c) for c in r[1:] if c != "")
K = max(Q)

# V1 polynomial recurrence (BIA-35)
Qr = layer_polynomials(28)
c = all(Qr[k] == Q[k] == layer_polynomial_direct(1 << k) for k in range(29))
c &= Q[4] == (1, 2, 1)
c &= all(sum(Q[k]) - 1 == v004[k] for k in Q)
bad = sum(len(histories_of_length(x, l)) != (layer_polynomial_direct(x) + (0,) * 40)[l]
          for x in range(1, 3001) for l in range(4))
ok("V1 polynomial ancestry recurrence (BIA-35)", c and bad == 0,
   f"odd-core and direct recursions agree for k <= 28; Q_16 = 1 + 2t + t^2; "
   f"Q_(2^k)(1) - 1 = v004 totals for k <= {K}; explicit enumeration of layers 0-3 "
   f"for x <= 3000, {bad} mismatches")

# V2 homogeneous concatenation for arbitrary x, y (BIA-30)
rng = random.Random(5)
cand = [x for x in range(16, 2000) if len(predecessors(x)) >= 2]
tested = bad = 0
for _ in range(120):
    x, y = rng.choice(cand), rng.choice(cand)
    for l in range(3):
        for r in range(3):
            H1, H2 = histories_of_length(x, l), histories_of_length(y, r)
            cat = set()
            for h1 in H1:
                a = h1[-1]
                for h2 in H2:
                    s = tuple(y * z for z in h1) + tuple(a * z for z in h2[1:])
                    bad += not is_history(s)
                    cat.add(s)
            bad += len(cat) != len(H1) * len(H2)
            bad += len(cat) > (layer_polynomial_direct(x * y) + (0,) * 40)[l + r]
            tested += 1
ok("V2 homogeneous concatenation (BIA-30)", bad == 0,
   f"{tested} (x, y, l, r) cases, x, y < 2000: concatenations admissible, injective, "
   f"and A_(xy,l+r) >= A_(x,l) A_(y,r)")

# V3 supermultiplicativity of layers and of P_k on exact data (BIA-31)
cnt = bad = 0
for k in range(1, K + 1):
    for m in range(1, K + 1 - k):
        q = Q[k + m]
        for l, a in enumerate(Q[k]):
            for r, b in enumerate(Q[m]):
                cnt += 1
                bad += q[l + r] < a * b
P = {k: max(Q[k]) for k in Q}
bad += sum(P[k + m] < P[k] * P[m] for k in Q for m in Q if k + m <= K)
ok("V3 supermultiplicativity on exact layers (BIA-31)", bad == 0,
   f"{cnt} layer inequalities and all P_(k+m) >= P_k P_m for k + m <= {K}")

# V4 sandwich and extreme layer (BIA-32, BIA-36)
c = all(P[k] <= sum(Q[k]) <= (k // 2 + 1) * P[k] for k in Q)
c &= all(len(Q[k]) - 1 == k // 2 for k in Q)
c &= all(Q[k][-1] == 1 for k in Q if k % 2 == 0)
best = max(range(1, K + 1), key=lambda k: P[k] ** (1 / k))
ok("V4 sandwich P_k <= F_k <= (floor(k/2)+1) P_k; longest histories (BIA-32, BIA-36)", c,
   f"k <= {K}; maximal length floor(k/2), unique for even k; largest P_k^(1/k) on data: k = {best}, {P[best] ** (1 / best):.6f}")

# V5 rigorous upper bound (BIA-34)
ub = upper_series_bound()
C = max(1.0, 0.547 * 2 ** (2 * 1.547 - 1))
c = ub < 1 and all(1 + v004[k] <= C * 2 ** (1.547 * k) for k in v004)
ok("V5 rigorous series bound sum ((d-1)/d^2)^1.547 < 1 (BIA-34)", c,
   f"decimal upper bound {str(ub)[:14]}")

# V6 ancestry inequality with exact realisation thresholds (replaces v004 V9)
V, E = scc_of_one(build(200001))
out = {}
for a, b, d in E:
    out.setdefault(a, []).append((b, d))
walks = []


def extend(w, a, L):
    if len(w) == L:
        if a == 1:
            walks.append(list(w))
        return
    for b, d in out.get(a, []):
        w.append((b, d))
        extend(w, b, L)
        w.pop()


for L in (3, 4):
    extend([], 1, L)
info = [realisation_threshold(w) for w in walks]
F = {k: v004[k] + 1 for k in v004}
comps = bad = 0
for k in F:
    terms = [F[k - r] for (need, r), w in zip(info, walks) if need <= k and k - r >= 0]
    if terms:
        comps += 1
        bad += F[k] < sum(terms)
# the same walks are genuine histories from 2^need
real_bad = 0
for (need, r), w in zip(info, walks):
    x, k, a = 1 << need, need, 1
    for b, d in w:
        y = b << (k + d)
        real_bad += y not in predecessors(x)
        x, k, a = y, k + d, b
    real_bad += x != 1 << (need - r)
thr3 = sorted({i[0] for i, w in zip(info, walks) if len(w) == 3})
ok("V6 ancestry inequality with exact thresholds (BIA-25; replaces v004 V9)",
   bad == 0 and real_bad == 0 and comps > 0,
   f"{len(walks)} closed walks of length 3-4 at core 1 (length-3 thresholds {thr3}); "
   f"{comps} values of k <= 72 compared, 0 failures; every walk realised from 2^threshold")

# V7 C3 certificate (optional)
if "--c3" in sys.argv and (shutil.which("gcc") or shutil.which("cc")):
    with gzip.open(os.path.join(RES, "gauge_B16000001_beta211_100.txt.gz"), "rt") as f:
        n, p, q = map(int, f.readline().split())
        U = list(map(int, f.readline().split()))
    V3, E3 = scc_of_one(build(16000001))
    idx = {v: i for i, v in enumerate(V3)}
    tmp = tempfile.mkdtemp()
    wf = os.path.join(tmp, "w.txt")
    with open(wf, "w") as f:
        f.write(f"{len(V3)} {len(E3)} {idx[1]} {-min(d for *_, d in E3)}\n")
        for a, b, d in E3:
            f.write(f"{idx[a]} {idx[b]} {gauge_weight(p, q, d, U[idx[a]], U[idx[b]])}\n")
    exe = os.path.join(tmp, "certify")
    cc = shutil.which("gcc") or shutil.which("cc")
    subprocess.run([cc, "-O3", "-o", exe, os.path.join(HERE, "certify.c")], check=True)
    o = subprocess.run([exe, wf, "4473"], capture_output=True, text=True).stdout
    shutil.rmtree(tmp)
    fin = [l for l in o.splitlines() if l.startswith("FINAL")]
    val = float(fin[0].split()[2]) if fin else 0.0
    ok("V7 C3 certificate beta = 211/100 (BIA-38)", n == len(V3) and val >= 1.0,
       f"B = 16000001: {len(V3)} vertices, {len(E3)} edges; certified (M_beta^4473)_11 >= {val}")
else:
    record("V7 C3 certificate beta = 211/100 (BIA-38)", "SKIPPED",
           "run with --c3 (about 6 GB of memory and a C compiler); recorded in summary.json")

# V8 summary consistency
s = json.load(open(os.path.join(RES, "summary.json")))
c = s["C3"]["lower_bound"] >= 1 and s["C3"]["beta"] == "211/100"
c &= s["layers"]["failures"] == 0 and s["upper_bound"]["below_one"]
ok("V8 recorded results consistent", c, "C3 >= 1 at beta = 211/100; layer checks 0 failures")

fails = [k for k, v in checks.items() if v["status"] == "FAIL"]
passes = sum(v["status"] == "PASS" for v in checks.values())
with open(os.path.join(RES, "verification.json"), "w") as f:
    json.dump({"release": "BIA-I v005", "all_pass": not fails, "checks": checks}, f, indent=2)
print(f"{passes}/{len(checks)} PASS" + (f", FAIL: {fails}" if fails else ""))
sys.exit(1 if fails else 0)
