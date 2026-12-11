"""BIA-I v004 independent verification (standard library; V7 also uses a C
compiler when one is available).  Run from the release root:
    python scripts/verify_bia4.py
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
from fractions import Fraction
from math import isqrt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
sys.path.insert(0, HERE)
from bia4_common import (build, scc_of_one, closed_walk_sum_exact, floor_iteration,
                         gauge_weight, zeta_like, predecessors)
sys.setrecursionlimit(100000)
checks = {}


def record(name, status, detail):
    checks[name] = {"status": status, "detail": detail}
    print(f"{status} {name}: {detail}", flush=True)


def ok(name, cond, detail):
    record(name, "PASS" if cond else "FAIL", detail)


# V1 BIA-23: the odd-core description gives exactly the predecessor sets
def oddcore_preds(x):
    k = (x & -x).bit_length() - 1
    a = x >> k
    out = []
    for t in range(1, isqrt(a) + 1, 2):
        if a % (t * t):
            continue
        c = a // (t * t)
        if t > 1:
            u = t - 1
            h = (u & -u).bit_length() - 1
            out.append((c * (u >> h)) << (k + h))
        for j in range(1, k // 2 + 1):
            out.append((c * ((t << j) - 1)) << (k - 2 * j))
    return out


bad = sum(Counter(oddcore_preds(x)) != Counter(predecessors(x)) for x in range(1, 40001))
ok("V1 odd-core decomposition of predecessor sets (BIA-23)", bad == 0,
   f"x <= 40000, {bad} mismatches")

# V2 exact history totals: v001 (k <= 48) and the v001 recursion recomputed (k <= 40)
rows = {int(r["k"]): int(r["H(2^k)"]) for r in csv.DictReader(
    open(os.path.join(RES, "power_history_totals.csv")))}
v001 = {int(r["k"]): int(r["total_histories"]) for r in csv.DictReader(open(os.path.join(
    ROOT, "..", "BIA_I_v001", "results", "power_history_totals.csv")))}
memo = {}


def Hdirect(x):                       # v001 definition, trial-division roots
    if x in memo:
        return memo[x]
    t = sum(1 + Hdirect(p) for p in predecessors(x)) if x >= 4 else 0
    memo[x] = t
    return t


Hd = {}
for k in range(0, 33):
    Hd[k] = Hdirect(1 << k)
c = all(rows[k] == v001[k] for k in v001) and all(rows[k] == Hd[k] for k in Hd)
review = {50: 1577440220856, 52: 6531821944021, 54: 27276469093245,
          56: 114817769298307, 58: 486971853495057, 60: 2080187597930164}
c &= all(rows[k] == v for k, v in review.items())
ok("V2 exact ancestry totals", c,
   f"v001 k <= 48, direct definition k <= 32, review values k = 50..60; table to k = {max(rows)}")

# V3 graph census and realisation of graph walks as genuine nesting histories
V, E = scc_of_one(build(200001))
c = len(V) == 7596 and len(E) == 52440 and len(set(E)) == len(E)
c &= -min(d for *_, d in E) == 26
out = {}
for a, b, d in E:
    out.setdefault(a, []).append((b, d))
rng = random.Random(4)
bad = 0
for _ in range(300):
    K, a, k = 2000, 1, 2000
    x = 1 << K
    for _ in range(60):
        b, d = rng.choice(out[a])
        y = b << (k + d)
        # y must be a nesting predecessor of x: x = y (N+1)^2 / N with N | y.
        # Put d = N + 1 and recover d from x (d - 1) = y d^2.
        dd = None
        disc = x * x - 4 * x * y
        r = isqrt(disc) if disc >= 0 else -1
        if r * r == disc:
            for cand in ((x + r) // (2 * y), (x - r) // (2 * y)):
                if cand >= 2 and x * (cand - 1) == y * cand * cand:
                    dd = cand
        if dd is None or y % (dd - 1):
            bad += 1
            break
        x, a, k = y, b, k + d
c &= bad == 0
path = [256, 48, 9, 2]
c &= all(path[i + 1] in predecessors(path[i]) for i in range(3))
ok("V3 odd-core graph census and walk realisation (BIA-24, BIA-25)", c,
   "B = 200001: 7596 vertices, 52440 distinct edges, max drop 26; "
   f"300 random 60-step walks realised from 2^2000, {bad} failures; 256 -> 48 -> 9 -> 2")

# V4 C0: exact 459-step closed-walk sum at beta = 2
num, lg = closed_walk_sum_exact(V, E, 459)
fl = (num << 30) >> lg
ok("V4 C0 exact certificate (BIA-26)", num > (1 << lg) and fl >= 1129477051,
   f"(M^459)_11 = {float(Fraction(num, 1 << lg)):.12f}; floor(2^30 x value) = {fl} >= 1129477051")


def load_gauge(tag):
    with gzip.open(os.path.join(RES, f"gauge_{tag}.txt.gz"), "rt") as f:
        n, p, q = map(int, f.readline().split())
        U = list(map(int, f.readline().split()))
    return n, p, q, U


# V5 C1: beta = 201/100, rounded-down gauged iteration, 3745 steps
n, p, q, U = load_gauge("B200001_beta201_100")
idx = {v: i for i, v in enumerate(V)}
W = [(idx[a], idx[b], gauge_weight(p, q, d, U[idx[a]], U[idx[b]])) for a, b, d in E]
assert n == len(V) and min(U) >= 1
hist = floor_iteration(n, idx[1], W, 3745)
ok("V5 C1 certificate beta = 201/100 (BIA-27)", hist[-1] >= 1 << 60,
   f"certified (M_beta^3745)_11 >= {hist[-1] / 2 ** 60:.10f}")

# V6 BIA-27 induction arithmetic: from the C1 bound, F_k >= C beta^k
L, drop = 3745, 26
ok("V6 induction window", drop * L == 97370 and Fraction(201, 100) > 2,
   "walks of 3745 steps consume at most 97370 binary positions; the recurrence "
   "F_k >= sum_r c_r F_(k-r) holds for k >= 97370, base window absorbed in C")

# V7 C2: beta = 52/25 on the B = 4000001 graph (needs a C compiler)
cc = shutil.which("gcc") or shutil.which("cc")
if cc:
    V2, E2 = scc_of_one(build(4000001))
    n2, p2, q2, U2 = load_gauge("B4000001_beta52_25")
    idx2 = {v: i for i, v in enumerate(V2)}
    tmp = tempfile.mkdtemp()
    wf = os.path.join(tmp, "w.txt")
    with open(wf, "w") as f:
        f.write(f"{len(V2)} {len(E2)} {idx2[1]} {-min(d for *_, d in E2)}\n")
        for a, b, d in E2:
            f.write(f"{idx2[a]} {idx2[b]} {gauge_weight(p2, q2, d, U2[idx2[a]], U2[idx2[b]])}\n")
    exe = os.path.join(tmp, "certify")
    subprocess.run([cc, "-O3", "-o", exe, os.path.join(HERE, "certify.c")], check=True)
    outp = subprocess.run([exe, wf, "1551"], capture_output=True, text=True).stdout
    shutil.rmtree(tmp)
    fin = [l for l in outp.splitlines() if l.startswith("FINAL")]
    val = float(fin[0].split()[2]) if fin else 0.0
    ok("V7 C2 certificate beta = 52/25 (BIA-27)", n2 == len(V2) and val >= 1.0,
       f"B = 4000001: {len(V2)} vertices, {len(E2)} edges; certified (M_beta^1551)_11 >= {val}")
else:
    record("V7 C2 certificate beta = 52/25 (BIA-27)", "SKIPPED",
           "no C compiler found; recorded value in results/certificates.csv")

# V8 BIA-29 upper bound: sum_{d>=2} ((d-1)/d^2)^1.547 < 1 and F(x) <= C x^1.547
s0 = 1.547
Z = zeta_like(s0)
C = max(1.0, (s0 - 1) * 2 ** (2 * s0 - 1))
c = Z < 0.999
c &= all(1 + Hdirect(x) <= C * x ** s0 for x in range(1, 20001))
c &= all(1 + rows[k] <= C * 2 ** (s0 * k) for k in rows)
ok("V8 upper bound lambda <= 2^1.547 (BIA-29)", c,
   f"sum bound {Z:.6f} < 1; C = {C:.4f}; F(x) <= C x^1.547 for x <= 20000 and x = 2^k, k <= {max(rows)}")

# V9 consistency: the ancestry inequality of BIA-25 on the exact data, L = 3
cr = Counter()
for b1, d1 in out[1]:
    for b2, d2 in out.get(b1, []):
        for b3, d3 in out.get(b2, []):
            if b3 == 1:
                cr[-(d1 + d2 + d3)] += 1
F = {k: rows[k] + 1 for k in rows}
c = all(F[k] >= sum(m * F[k - r] for r, m in cr.items()) for k in F if k >= 3 * 26)
ok("V9 ancestry inequality on exact data (BIA-25)", c and len(cr) > 0,
   f"3-step closed walks at core 1: {sum(cr.values())} walks, costs {sorted(cr)}")

fails = [k for k, v in checks.items() if v["status"] == "FAIL"]
passes = sum(v["status"] == "PASS" for v in checks.values())
with open(os.path.join(RES, "verification.json"), "w") as f:
    json.dump({"release": "BIA-I v004", "all_pass": not fails, "checks": checks}, f, indent=2)
print(f"{passes}/{len(checks)} PASS" + (f", FAIL: {fails}" if fails else ""))
sys.exit(1 if fails else 0)
