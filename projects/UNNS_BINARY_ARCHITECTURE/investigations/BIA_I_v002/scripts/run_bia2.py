"""BIA-I v002 - Local-field nesting, ramification and universal accessibility.

Generates every table cited in REGISTER.md.  Requires Python 3.10+ and numpy.
Run from the release root:  python scripts/run_bia2.py
"""
import csv
import json
import os
import random
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bia2_common import (RINGS, predicted, mu_odd, mu_dyadic, mu_dyadic_limit,
                         in_closure_odd, vp)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
summary = {"release": "BIA-I v002"}

# levels k (quotient by p^k) per ring; quotient size S = p^(k d) <= 6561
LEVELS = {"Z_2": range(1, 13), "Z_3": range(1, 9), "Z_5": range(1, 6),
          "Z_7": range(1, 5), "Z_2[i]": range(1, 7), "Z_2[sqrt2]": range(1, 7),
          "Z_2[omega]": range(1, 7), "Z_2[cbrt2]": range(1, 5)}


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


class Quotient:
    """Z[alpha]/(p^k), alpha^d = -(f_0 + f_1 alpha + ... + f_{d-1} alpha^{d-1})."""

    def __init__(self, p, f, k):
        self.p, self.d, self.M = p, len(f), p ** k
        d, M = self.d, self.M
        # powers alpha^j, j < 2d-1, as integer vectors
        pw = []
        for j in range(2 * d - 1):
            if j < d:
                v = [0] * d
                v[j] = 1
            else:
                prev = pw[j - 1]
                v = [0] + prev[:-1]          # multiply by alpha
                top = prev[-1]
                v = [v[i] - top * f[i] for i in range(d)]
            pw.append(v)
        self.red = np.array(pw, dtype=np.int64) % M       # (2d-1, d)
        self.S = M ** d
        idx = np.arange(self.S, dtype=np.int64)
        self.all = np.stack([(idx // M ** i) % M for i in range(d)], axis=1)
        self.weights = np.array([M ** i for i in range(d)], dtype=np.int64)

    def mul(self, a, b):
        d, M = self.d, self.M
        out = np.zeros(np.broadcast_shapes(a.shape, b.shape)[:-1] + (d,),
                       dtype=np.int64)
        for i in range(d):
            for j in range(d):
                c = (a[..., i] * b[..., j]) % M
                out = (out + c[..., None] * self.red[i + j]) % M
        return out

    def enc(self, a):
        return (a * self.weights).sum(axis=-1)

    def image_count(self):
        S = self.S
        seen = np.zeros(S * S, dtype=bool)
        one = np.zeros(self.d, dtype=np.int64)
        one[0] = 1
        m = self.all
        for n in range(S):
            N = self.all[n]
            u = (N + one) % self.M
            u2 = self.mul(u[None, :], u[None, :])
            x = self.enc(self.mul(m, N[None, :]))
            y = self.enc(self.mul(m, u2))
            seen[x * S + y] = True
        return int(seen.sum())


def residue_images():
    rows = []
    for name, ks in LEVELS.items():
        p, f, q, e, _ = RINGS[name]
        mu = predicted(name)
        for k in ks:
            Q = Quotient(p, f, k)
            c = Q.image_count()
            depth = k * e                    # pi-adic depth of the quotient
            rows.append((name, q, e, k, depth, c, Q.S * Q.S,
                         c / (Q.S * Q.S), str(mu), float(mu)))
            print(name, k, c, round(c / Q.S ** 2, 6), "->", float(mu))
    write_csv("residue_images_local_fields.csv",
              ["ring", "q", "e", "k_(mod_p^k)", "pi_depth", "image_classes",
               "all_classes", "density", "predicted_measure",
               "predicted_float"], rows)
    return rows


def measure_table():
    rows = []
    for q in (3, 5, 7, 9, 11, 13, 17, 25, 27):
        rows.append(("odd", q, "any", str(mu_odd(q)), float(mu_odd(q))))
    for q in (2, 4, 8):
        for e in (1, 2, 3, 4, 6):
            rows.append(("dyadic", q, e, str(mu_dyadic(q, e)),
                         float(mu_dyadic(q, e))))
        rows.append(("dyadic", q, "limit", str(mu_dyadic_limit(q)),
                     float(mu_dyadic_limit(q))))
    write_csv("closed_form_measures.csv",
              ["residue_characteristic", "q", "e", "measure", "float"], rows)
    summary["measures"] = {r[0] + ":q=" + str(r[1]) + ":e=" + str(r[2]): r[3]
                           for r in rows}


def odd_criterion_soundness(B=60):
    out = {}
    for p in (3, 5, 7, 11):
        bad = n = 0
        for m in range(-B, B + 1):
            for N in range(-B, B + 1):
                x, y = m * N, m * (N + 1) ** 2
                n += 1
                if not in_closure_odd(x, y, p):
                    bad += 1
        out[p] = {"points": n, "failures": bad}
    summary["odd_criterion_soundness"] = out
    return out


def diameter_two():
    """Register BIA-14: x -> z -> y with z != 0, constructive, in Z_p and Z_2."""
    rng = random.Random(20261211)
    sys.path.insert(0, os.path.join(ROOT, "..", "BIA_I_v001", "scripts"))
    out = {}
    for p in (2, 3, 5, 7):
        bad = 0
        trials = 4000
        for _ in range(trials):
            x = rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6)
            y = rng.choice([-1, 1]) * rng.randrange(1, 10 ** 6)
            c = vp(y, p) - vp(x, p) + 1
            c = max(c, 1)
            N = p ** c - 1                     # a unit label
            # first edge (x, z) = Phi(m, N) with m = x/N in Z_p:
            # check in exact rationals with denominators prime to p
            m = Fraction(x, N)
            z = m * (N + 1) ** 2
            if (m * N, z) != (x, z) or vp(m.denominator, p) != 0:
                bad += 1
            # second edge: v(z) = v(x) + 2c > v(y): descending, always in closure
            if vp(z.numerator, p) - vp(z.denominator, p) <= vp(y, p):
                bad += 1
        # existence of a nonzero non-edge pair: (1,1) for p=2 and p=3
        out[p] = {"trials": trials, "failures": bad}
    out["non_edges"] = {"(1,1) in closure, p=3": in_closure_odd(1, 1, 3)}
    summary["diameter_two"] = out
    return out


def main():
    measure_table()
    print("odd criterion soundness:", odd_criterion_soundness())
    print("diameter two:", diameter_two())
    ri = residue_images()
    summary["residue_images_rows"] = len(ri)
    with open(os.path.join(RES, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
