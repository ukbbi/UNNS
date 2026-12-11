"""BIA-I v005 - Binary ancestry entropy and the existence of generative growth
rates.  Run from the release root:
    python scripts/run_bia5.py [--kmax 64] [--c3]
Requires Python 3.10+.  numpy and scipy are needed only with --c3 (Perron
vector of the B = 16,000,001 graph; about 6 GB of memory and a C compiler)."""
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

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia5_common import (layer_polynomials, layer_polynomial_direct, upper_series_bound,
                         build, scc_of_one, gauge_weight)

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
SUMMARY = os.path.join(RES, "summary.json")
summary = json.load(open(SUMMARY)) if os.path.exists(SUMMARY) else {}
summary["release"] = "BIA-I v005"


def save():
    with open(SUMMARY, "w") as f:
        json.dump(summary, f, indent=2)


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def layers(kmax):
    t0 = time.time()
    Qs = layer_polynomials(kmax)
    rows, coef = [], []
    for k, q in enumerate(Qs):
        F = sum(q)
        P = max(q)
        mean = sum(i * c for i, c in enumerate(q)) / F
        sd = math.sqrt(max(0.0, sum(i * i * c for i, c in enumerate(q)) / F - mean ** 2))
        rows.append((k, F - 1, P, q.index(P), len(q) - 1,
                     f"{P ** (1 / k):.6f}" if k else "", f"{mean:.4f}", f"{sd:.4f}",
                     f"{mean / k:.4f}" if k else ""))
        coef.append([k] + list(q))
    write_csv("ancestry_layers.csv", ["k", "H(2^k)", "P_k", "argmax_l", "max_length",
                                      "P_k^(1/k)", "mean_length", "sd_length", "mean_length/k"],
              rows)
    width = max(len(c) for c in coef)
    write_csv("ancestry_polynomials.csv", ["k"] + [f"A_k,{l}" for l in range(width - 1)],
              [c + [""] * (width - len(c)) for c in coef])
    # supermultiplicativity on the exact layers (BIA-30, BIA-31)
    pairs = fails = 0
    for k in range(1, kmax + 1):
        for m in range(1, kmax + 1 - k):
            for l, a in enumerate(Qs[k]):
                for r, b in enumerate(Qs[m]):
                    pairs += 1
                    q = Qs[k + m]
                    if l + r >= len(q) or q[l + r] < a * b:
                        fails += 1
    Pk = [max(q) for q in Qs]
    pm = all(Pk[k + m] >= Pk[k] * Pk[m] for k in range(kmax + 1) for m in range(kmax + 1 - k))
    best = max(range(1, kmax + 1), key=lambda k: Pk[k] ** (1 / k))
    summary["layers"] = {"kmax": kmax, "Q_16": list(Qs[4]),
                         "layer_inequalities_checked": pairs, "failures": fails,
                         "P_supermultiplicative_on_data": pm,
                         "sup_P_k^(1/k)_on_data": [best, Pk[best] ** (1 / best)],
                         "seconds": round(time.time() - t0)}
    print(summary["layers"], flush=True)


def c3():
    import numpy as np
    import scipy.sparse as sp
    import scipy.sparse.linalg as sl
    B, p, q, L = 16000001, 211, 100, 4473
    V, E = scc_of_one(build(B))
    idx = {v: i for i, v in enumerate(V)}
    A = np.array([idx[a] for a, _, _ in E], dtype=np.int32)
    Bv = np.array([idx[b] for _, b, _ in E], dtype=np.int32)
    D = np.array([d for *_, d in E], dtype=np.int8)
    M = sp.csr_matrix(((p / q) ** D.astype(float), (A, Bv)), shape=(len(V), len(V)))
    _, vec = sl.eigs(M, k=1, which="LM", tol=1e-13)
    u = np.abs(vec[:, 0].real)
    U = [max(1, int(round(x / u.max() * 2 ** 50))) for x in u]
    with gzip.open(os.path.join(RES, "gauge_B16000001_beta211_100.txt.gz"), "wt") as f:
        f.write(f"{len(V)} {p} {q}\n" + " ".join(map(str, U)) + "\n")
    out = run_certificate(A.tolist(), Bv.tolist(), D.tolist(), U, len(V), idx[1], p, q, L)
    summary["C3"] = {"B": B, "beta": f"{p}/{q}", "L": L, "vertices": len(V),
                     "edges": len(E), "max_drop": -int(D.min()), **out}
    print(summary["C3"], flush=True)


def run_certificate(A, Bv, D, U, n, one, p, q, L):
    cc = shutil.which("gcc") or shutil.which("cc")
    tmp = tempfile.mkdtemp()
    try:
        exe = os.path.join(tmp, "certify")
        subprocess.run([cc, "-O3", "-o", exe, os.path.join(HERE, "certify.c")], check=True)
        wf = os.path.join(tmp, "w.txt")
        with open(wf, "w") as f:
            f.write(f"{n} {len(A)} {one} {-min(D)}\n")
            for a, b, d in zip(A, Bv, D):
                f.write(f"{a} {b} {gauge_weight(p, q, d, U[a], U[b])}\n")
        outp = subprocess.run([exe, wf, str(L)], capture_output=True, text=True).stdout
    finally:
        shutil.rmtree(tmp)
    fin = [l for l in outp.splitlines() if l.startswith("FINAL")][0].split()
    first = [l for l in outp.splitlines() if l.startswith("first")][0].split()[-1]
    return {"lower_bound": float(fin[2]), "first_step_ge_1": int(first)}


def main():
    kmax = 64
    if "--kmax" in sys.argv:
        kmax = int(sys.argv[sys.argv.index("--kmax") + 1])
    layers(kmax)
    save()
    ub = upper_series_bound()
    summary["upper_bound"] = {"s0": "1.547", "rigorous_series_upper_bound": str(ub)[:22],
                              "below_one": ub < 1}
    print(summary["upper_bound"], flush=True)
    save()
    if "--c3" in sys.argv:
        c3()
        save()


if __name__ == "__main__":
    main()
