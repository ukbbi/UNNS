"""BIA-I v003 - Finite refinement, ramification visibility and structural
distinguishability.  Generates every table cited in REGISTER.md.
Requires Python 3.10+ and numpy.  Run from the release root:
    python scripts/run_bia3.py
"""
import csv
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bia3_common import A, square_class_Q2, vp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
os.makedirs(RES, exist_ok=True)
summary = {"release": "BIA-I v003"}

# Rings O = Z_p[alpha], alpha a uniformiser (Eisenstein, degree e_p) or
# unramified with uniformiser p.  f = monic minimal polynomial coefficients
# [f_0, ..., f_{d-1}].  (q, v(2)) as in the register.
RINGS = {
    "Z_2":           dict(p=2, f=[0], kind="eis", q=2, e2=1, nmax=12),
    "Z_2[i]":        dict(p=2, f=[2, 2], kind="eis", q=2, e2=2, nmax=12,
                          note="basis 1, beta = i - 1; beta^2 + 2 beta + 2 = 0"),
    "Z_2[sqrt2]":    dict(p=2, f=[-2, 0], kind="eis", q=2, e2=2, nmax=12),
    "Z_2[cbrt2]":    dict(p=2, f=[-2, 0, 0], kind="eis", q=2, e2=3, nmax=13),
    "Z_2[2^(1/4)]":  dict(p=2, f=[-2, 0, 0, 0], kind="eis", q=2, e2=4, nmax=13),
    "Z_3":           dict(p=3, f=[0], kind="eis", q=3, e2=0, nmax=8),
    "Z_3[sqrt3]":    dict(p=3, f=[-3, 0], kind="eis", q=3, e2=0, nmax=8),
    "Z_5[sqrt5]":    dict(p=5, f=[-5, 0], kind="eis", q=5, e2=0, nmax=5),
    "Z_3[i]":        dict(p=3, f=[1, 0], kind="unr", q=9, e2=0, nmax=4),
}


class PiQuotient:
    """O / pi^n O with exact canonical keys."""

    def __init__(self, p, f, kind, n):
        self.p, self.f, self.d, self.n = p, f, len(f), n
        d = self.d
        if kind == "eis":
            self.mods = [p ** (-(-(n - i) // d)) if n > i else 1 for i in range(d)]
            K = -(-n // d)
        else:                                   # uniformiser p
            self.mods = [p ** n] * d
            K = n
        self.M = p ** K                         # working precision p^K
        pw = []
        for j in range(2 * d - 1):
            if j < d:
                v = [0] * d
                v[j] = 1
            else:
                prev = pw[j - 1]
                top = prev[-1]
                v = [0] + prev[:-1]
                v = [v[i] - top * f[i] for i in range(d)]
            pw.append(v)
        self.red = np.array(pw, dtype=np.int64) % self.M
        sizes = self.mods
        self.size = int(np.prod(sizes))
        idx = np.arange(self.size, dtype=np.int64)
        cols, r = [], idx.copy()
        for m in sizes:
            cols.append(r % m)
            r //= m
        self.all = np.stack(cols, axis=1)
        self.radix = np.cumprod([1] + sizes[:-1]).astype(np.int64)

    def mul(self, a, b):
        d, M = self.d, self.M
        out = np.zeros(np.broadcast_shapes(a.shape, b.shape)[:-1] + (d,), dtype=np.int64)
        for i in range(d):
            for j in range(d):
                c = (a[..., i] * b[..., j]) % M
                out = (out + c[..., None] * self.red[i + j]) % M
        return out

    def key(self, a):
        mods = np.array(self.mods, dtype=np.int64)
        return ((a % mods) * self.radix).sum(axis=-1)

    def image(self):
        S_ = self.size
        seen = np.zeros(S_ * S_, dtype=bool)
        one = np.zeros(self.d, dtype=np.int64)
        one[0] = 1
        m = self.all
        for t in range(S_):
            N = self.all[t]
            u = (N + one) % self.M
            u2 = self.mul(u[None, :], u[None, :])
            x = self.key(self.mul(m, N[None, :]))
            y = self.key(self.mul(m, u2))
            seen[x * S_ + y] = True
        return seen


def enumerate_rings():
    rows, keep = [], {}
    for name, R in RINGS.items():
        for n in range(1, R["nmax"] + 1):
            Q = PiQuotient(R["p"], R["f"], R["kind"], n)
            seen = Q.image()
            c = int(seen.sum())
            pred = A(n, R["q"], R["e2"])
            rows.append((name, R["q"], R["e2"], n, c, pred, c == pred))
            print(name, n, c, pred, "OK" if c == pred else "MISMATCH")
            if name in ("Z_2[i]", "Z_2[sqrt2]") and n == 12:
                keep[name] = (Q, seen)
    write_csv("pi_depth_enumeration.csv",
              ["ring", "q", "v(2)", "pi_depth", "enumerated", "formula", "agree"], rows)
    summary["enumeration"] = {"rows": len(rows),
                              "agree": sum(1 for r in rows if r[6])}
    return keep


def write_csv(name, header, rows):
    with open(os.path.join(RES, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def formula_tables():
    rows = []
    for q, e in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 0), (4, 1), (5, 0), (9, 0)):
        for n in range(1, 25):
            a = A(n, q, e)
            rows.append((q, e, n, a, q ** (2 * n), a / q ** (2 * n)))
    write_csv("formula_counts.csv", ["q", "v(2)", "pi_depth", "A_n", "q^(2n)",
                                     "density"], rows)
    vis = []
    for q in (2, 4, 8):
        for e1 in (1, 2, 3, 4):
            for e2 in range(e1 + 1, 7):
                n_star = next(n for n in range(1, 60) if A(n, q, e1) != A(n, q, e2))
                diff = A(n_star, q, e1) - A(n_star, q, e2)
                vis.append((q, e1, e2, n_star, 4 * e1 + 1, diff,
                            (q - 1) * q ** (5 * e1) // 2))
    write_csv("ramification_visibility.csv",
              ["q", "e1", "e2", "first_differing_depth", "4e1+1",
               "difference", "(q-1)q^(5e1)/2"], vis)
    summary["visibility_all_match"] = all(r[3] == r[4] and r[5] == r[6] for r in vis)


def relational(keep):
    """(x, y) = (1, 2) and integer pairs |x|, |y| <= 12 in Z_2[i] versus
    Z_2[sqrt2]: depth-12 image against the exact criterion (BIA-21/22)."""
    out = {}
    cls = {"Z_2[i]": {(0, 1), (0, 7)}, "Z_2[sqrt2]": {(0, 1), (1, 1)}}
    for name, (Q, seen) in keep.items():
        def has(x, y):
            a = np.array([x, 0], dtype=np.int64)
            b = np.array([y, 0], dtype=np.int64)
            return bool(seen[Q.key(a % Q.M) * Q.size + Q.key(b % Q.M)])
        conflict_true = conflict_false = agree = resolved_conflict = 0
        for x in range(-12, 13):
            for y in range(-12, 13):
                D = y * (y - 4 * x)
                crit = D == 0 or square_class_Q2(D) in cls[name]
                img = has(x, y)
                if crit and not img:
                    conflict_true += 1
                elif img and not crit:
                    conflict_false += 1
                    # admissible only below precision: v_pi(D) = 2 v_2(D) >= 12
                    if 2 * vp(D, 2) < 12:
                        resolved_conflict += 1
                else:
                    agree += 1
        out[name] = {"(1,2) in image mod pi^12": has(1, 2), "pairs": 625,
                     "agree": agree, "criterion_true_not_in_image": conflict_true,
                     "in_image_criterion_false": conflict_false,
                     "of_which_v_pi(D)_below_depth_12": resolved_conflict}
    summary["relational"] = out
    print(out)


def trace_measures():
    """Exact measures of the trace of E_K on Z_2^2 by square class of D."""
    from fractions import Fraction as F
    # case analysis of register BIA-22, evaluated as exact series
    P = {}
    P[(0, 1)] = F(1, 4) + F(1, 16) + F(5, 144)
    P[(0, 5)] = F(1, 4) + F(1, 16) + F(5, 144)
    P[(0, 3)] = F(1, 16) + F(5, 144)
    P[(0, 7)] = F(1, 16) + F(5, 144)
    for u in (1, 3, 5, 7):
        P[(1, u)] = F(1, 36)
    assert sum(P.values()) == 1
    names = {"Q_2(i)": 7, "Q_2(sqrt3)": 3, "Q_2(sqrt5) (unramified)": 5}
    tr = {"Z_2 itself": str(P[(0, 1)])}
    for k, u in names.items():
        tr[k] = str(P[(0, 1)] + P[(0, u)])
    for k, u in {"Q_2(sqrt2)": 1, "Q_2(sqrt-2)": 7, "Q_2(sqrt6)": 3,
                 "Q_2(sqrt-6)": 5}.items():
        tr[k] = str(P[(0, 1)] + P[(1, u)])
    summary["trace_measures"] = tr
    summary["square_class_distribution_of_D"] = {str(k): str(v) for k, v in P.items()}
    print(tr)


def main():
    formula_tables()
    trace_measures()
    keep = enumerate_rings()
    relational(keep)
    with open(os.path.join(RES, "summary.json"), "w") as f:
        json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
