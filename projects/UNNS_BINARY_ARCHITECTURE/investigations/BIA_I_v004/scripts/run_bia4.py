"""BIA-I v004 - Binary ancestry, odd-core dynamics and generative growth.
Generates every table cited in REGISTER.md.  Run from the release root:
    python scripts/run_bia4.py [--kmax 72]
Requires Python 3.10+, numpy and scipy (Perron vectors for the gauge only).
Certificate C2 additionally needs a C compiler (gcc or cc); without one it is
skipped and the recorded result is kept."""
import csv
import gzip
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
from fractions import Fraction

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia4_common import (history_totals, build, scc_of_one, closed_walk_sum_exact,
                         floor_iteration, gauge_weight, zeta_like)

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
SUMMARY = os.path.join(RES, "summary.json")
summary = json.load(open(SUMMARY)) if os.path.exists(SUMMARY) else {}
summary["release"] = "BIA-I v004"


def save():
    with open(SUMMARY, "w") as f:
        json.dump(summary, f, indent=2)


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def histories(kmax):
    t0 = time.time()
    F = history_totals(kmax, report=lambda k, h, m: print(f"  k={k} H={h} states={m}",
                                                            flush=True) if k % 8 == 0 else None)
    v001 = {int(r["k"]): int(r["total_histories"]) for r in csv.DictReader(open(os.path.join(
        ROOT, "..", "BIA_I_v001", "results", "power_history_totals.csv")))}
    rows = []
    for k, f in enumerate(F):
        H = f - 1
        rows.append((k, H, f"{H / 2 ** k:.6f}" if H else "0",
                     f"{math.log2(H) - k:.4f}" if H else "",
                     f"{H / (F[k - 1] - 1):.6f}" if k and F[k - 1] > 1 else ""))
    write_csv("power_history_totals.csv",
              ["k", "H(2^k)", "H/2^k", "log2(H)-k", "H(2^k)/H(2^(k-1))"], rows)
    agree = all(F[k] - 1 == v001[k] for k in v001 if k <= kmax)
    summary["histories"] = {"kmax": kmax, "agree_with_v001_through_48": agree,
                            "H(2^60)": str(F[60] - 1) if kmax >= 60 else None,
                            "H(2^kmax)": str(F[kmax] - 1), "seconds": round(time.time() - t0)}
    print("histories", summary["histories"])


def eig(V, E, beta):
    idx = {v: i for i, v in enumerate(V)}
    A = np.array([idx[a] for a, _, _ in E])
    Bv = np.array([idx[b] for _, b, _ in E])
    D = np.array([d for *_, d in E], dtype=float)
    M = sp.csr_matrix((beta ** D, (A, Bv)), shape=(len(V), len(V)))
    val, vec = sl.eigs(M, k=1, which="LM", tol=1e-13)
    return abs(val[0]), np.abs(vec[:, 0].real)


def beta_star(V, E):
    lo, hi = 2.0, 2.6
    for _ in range(36):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if eig(V, E, m)[0] > 1 else (lo, m)
    return lo


def gauge_files(tag, V, E, p, q):
    """Integer Perron gauge U (positive) and exact rounded-down weights."""
    _, u = eig(V, E, p / q)
    U = [max(1, int(round(x / u.max() * 2 ** 50))) for x in u]
    idx = {v: i for i, v in enumerate(V)}
    with gzip.open(os.path.join(RES, f"gauge_{tag}.txt.gz"), "wt") as f:
        f.write(f"{len(V)} {p} {q}\n")
        f.write(" ".join(map(str, U)) + "\n")
    lines = [(idx[a], idx[b], d, gauge_weight(p, q, d, U[idx[a]], U[idx[b]])) for a, b, d in E]
    return idx[1], lines


def main():
    kmax = 72
    if "--kmax" in sys.argv:
        kmax = int(sys.argv[sys.argv.index("--kmax") + 1])
    histories(kmax)
    save()

    # odd-core graphs and their critical growth rates (floating point; indicative)
    graphs = {}
    rows = []
    for B in (200001, 1000001, 4000001):
        t0 = time.time()
        V, E = scc_of_one(build(B))
        graphs[B] = (V, E)
        bs = beta_star(V, E)
        rows.append((B, len(V), len(E), -min(d for *_, d in E), max(d for *_, d in E),
                     f"{eig(V, E, 2.0)[0]:.10f}", f"{bs:.8f}"))
        print("graph", rows[-1], round(time.time() - t0), "s", flush=True)
    write_csv("oddcore_graphs.csv", ["B", "SCC_vertices", "SCC_edges", "max_depth_drop",
                                     "max_depth_rise", "spectral_radius_at_2",
                                     "critical_beta_float"], rows)

    certs = []
    # C0: exact value of the review certificate (B = 200001, beta = 2, L = 459)
    V, E = graphs[200001]
    num, lg = closed_walk_sum_exact(V, E, 459)
    val = Fraction(num, 1 << lg)
    fl30 = (num << 30) >> lg
    certs.append(("C0", 200001, "2", 459, 26, f"{float(val):.12f}", "exact rational",
                  f"floor(2^30 x value) = {fl30}"))
    summary["C0"] = {"value_float": float(val), "floor_2^30": fl30,
                     "numerator_bits": num.bit_length(), "denominator": f"2^{lg}"}

    # C1: gauged rounded-down certificate, beta = 201/100, pure Python
    one, lines = gauge_files("B200001_beta201_100", V, E, 201, 100)
    L1 = 3745
    hist = floor_iteration(len(V), one, [(a, b, w) for a, b, _, w in lines], L1)
    first = next(i + 1 for i, x in enumerate(hist) if x >= 1 << 60)
    certs.append(("C1", 200001, "201/100", L1, 26, f"{hist[-1] / 2 ** 60:.12f}",
                  "rounded-down gauged iteration (Python)", f"first certified step {first}"))
    summary["C1"] = {"L": L1, "lower_bound": hist[-1] / 2 ** 60, "first_step_ge_1": first}
    save()

    # C2: gauged rounded-down certificate, B = 4000001, beta = 52/25, C program
    V, E = graphs[4000001]
    one, lines = gauge_files("B4000001_beta52_25", V, E, 52, 25)
    cc = shutil.which("gcc") or shutil.which("cc")
    if cc:
        tmp = tempfile.mkdtemp()
        exe = os.path.join(tmp, "certify_bin")
        subprocess.run([cc, "-O3", "-o", exe, os.path.join(HERE, "certify.c")], check=True)
        wfile = os.path.join(tmp, "weights_C2.txt")
        with open(wfile, "w") as f:
            f.write(f"{len(V)} {len(E)} {one} {-min(d for *_, d in E)}\n")
            for a, b, _, w in lines:
                f.write(f"{a} {b} {w}\n")
        out = subprocess.run([exe, wfile, "1551"], capture_output=True, text=True).stdout
        shutil.rmtree(tmp)
        final = [l for l in out.splitlines() if l.startswith("FINAL")][0].split()
        firstl = [l for l in out.splitlines() if l.startswith("first")][0].split()[-1]
        certs.append(("C2", 4000001, "52/25", 1551, 40, final[2],
                      "rounded-down gauged iteration (C, overflow-checked)",
                      f"first certified step {firstl}"))
        summary["C2"] = {"L": 1551, "lower_bound": float(final[2]), "first_step_ge_1": int(firstl)}
    else:
        print("no C compiler: C2 kept as recorded")
    write_csv("certificates.csv", ["id", "B", "beta", "L", "max_depth_drop",
                                   "certified_(M_beta^L)_11_lower_bound", "method", "note"],
              certs)

    # BIA-29 upper bound
    s0 = 1.547
    summary["upper_bound"] = {"s0": s0, "sum_upper_bound": zeta_like(s0), "2^s0": 2 ** s0,
                              "C": max(1.0, (s0 - 1) * 2 ** (2 * s0 - 1))}
    save()
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
