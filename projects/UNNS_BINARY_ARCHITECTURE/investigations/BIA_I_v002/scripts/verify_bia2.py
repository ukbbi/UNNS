"""BIA-I v002 independent verifier (standard library only).

Checks every register claim that admits a finite exact test, by algorithms
different from run_bia2.py. Run from the release root:
    python scripts/verify_bia2.py
"""
import csv
import json
import os
import random
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from bia2_common import (RINGS, mu_odd, mu_dyadic, in_closure_odd, vp,
                         legendre)

ROOT = os.path.dirname(HERE)
RES = os.path.join(ROOT, "results")
V001 = os.path.join(ROOT, "..", "BIA_I_v001")
checks, ok_all = {}, True


def record(name, ok, detail):
    global ok_all
    checks[name] = {"pass": bool(ok), "detail": detail}
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name + ": " + str(detail))


def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))


# V1 - Jacobian determinant identity det J = m (N^2 - 1), exact integers.
def v1():
    bad = 0
    for m in range(-40, 41):
        for N in range(-40, 41):
            # partial derivatives of x = mN, y = m(N+1)^2
            J = ((N, m), ((N + 1) ** 2, 2 * m * (N + 1)))
            det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
            if det != m * (N * N - 1):
                bad += 1
    # identity of polynomials of degree <= 3 in each variable: 81 x 81 points suffice
    record("V1 det J = m(N^2-1) (polynomial identity, 6561 points)", bad == 0,
           {"failures": bad})


# V2 - fibre classification: preimages of Phi(m, N) over a finite p-adic box.
def v2():
    bad = 0
    tested = 0
    for p in (2, 3, 5):
        for m in range(1, 30):
            for N in range(2, 30):
                x, y = m * N, m * (N + 1) ** 2
                # labels: roots of x t^2 - (y - 2x) t + x = 0 are N and 1/N
                roots = {Fraction(N), Fraction(1, N)}
                for t in roots:
                    if x * t * t - (y - 2 * x) * t + x != 0:
                        bad += 1
                # integrality in Z_p: t in Z_p and v(t) <= v(x)
                good = [t for t in roots if vp(t.denominator, p) == 0
                        and vp(t.numerator, p) <= vp(x, p)]
                expect = 2 if N % p else 1
                if len(good) != expect:
                    bad += 1
                tested += 1
    record("V2 fibre size: 2 for unit labels (N != +-1), 1 for nonunit labels",
           bad == 0, {"points": tested, "failures": bad})


# V3 - Jacobian integral over the units, bracketed by class enumeration.
def mulpoly(a, b, f):
    d = len(f)
    prod = [0] * (2 * d - 1)
    for i in range(d):
        for j in range(d):
            prod[i + j] += a[i] * b[j]
    for t in range(2 * d - 2, d - 1, -1):
        c = prod[t]
        if c:
            prod[t] = 0
            for i in range(d):
                prod[t - d + i] -= c * f[i]
    return prod[:d]


def norm(a, f):
    d = len(f)
    cols = []
    for j in range(d):
        e = [0] * d
        e[j] = 1
        cols.append(mulpoly(a, e, f))
    Mx = [[cols[j][i] for j in range(d)] for i in range(d)]
    if d == 1:
        return Mx[0][0]
    if d == 2:
        return Mx[0][0] * Mx[1][1] - Mx[0][1] * Mx[1][0]
    a_, b_, c_ = Mx[0]
    d_, e_, f_ = Mx[1]
    g_, h_, i_ = Mx[2]
    return (a_ * (e_ * i_ - f_ * h_) - b_ * (d_ * i_ - f_ * g_)
            + c_ * (d_ * h_ - e_ * g_))


def unit_integral_bracket(name, k):
    p, f, q, e, _ = RINGS[name]
    d = len(f)
    fdeg = d // e                     # residue degree
    M = p ** k
    S = M ** d
    lo = hi = Fraction(0)
    cap = e * k                        # pi-adic precision of a class
    for idx in range(S):
        N = [(idx // M ** i) % M for i in range(d)]
        if vp(norm(N, f), p) if norm(N, f) else True:
            continue                   # not a unit
        w = mulpoly(N, N, f)
        w[0] -= 1
        nw = norm(w, f)
        v = vp(nw, p) // fdeg if nw else None
        if v is not None and v < cap:
            val = Fraction(1, q ** v)
            lo += val
            hi += val
        else:
            hi += Fraction(1, q ** cap)
    return lo / S, hi / S


def v3():
    out = {}
    ok = True
    plan = {"Z_3": 7, "Z_5": 5, "Z_2": 12, "Z_2[i]": 6, "Z_2[sqrt2]": 6,
            "Z_2[omega]": 4, "Z_2[cbrt2]": 4}
    for name, k in plan.items():
        p, f, q, e, _ = RINGS[name]
        if p % 2:
            I = Fraction(q - 3, q) + Fraction(2, q * (q + 1))
        else:
            qq = Fraction(q)
            Es = ((1 - qq ** (3 - 3 * e)) / (qq * qq + qq + 1)
                  + qq ** (1 - 3 * e) * (qq - 1) / (qq + 1))
            I = (qq - 2) / qq + Es / qq
        lo, hi = unit_integral_bracket(name, k)
        good = lo <= I <= hi
        ok = ok and good
        out[name] = {"k": k, "bracket": [float(lo), float(hi)],
                     "series_value": str(I), "inside": good}
    record("V3 unit Jacobian integral: class-enumeration bracket contains series value",
           ok, out)


# V4 - odd-prime criterion against a residue solver.
def solvable_mod(x, y, p, r):
    M = p ** r
    x %= M
    y %= M
    for N in range(M):
        t = vp(N, p) if N else r
        if t >= r:
            if x == 0:
                return True
            continue
        if x % p ** t:
            continue
        Mt = M // p ** t
        m0 = (x // p ** t) * pow(N // p ** t, -1, Mt) % Mt
        u2 = (N + 1) * (N + 1) % M
        if t == 0:
            if m0 * u2 % M == y:
                return True
        else:
            # N + 1 is a unit; m ranges over m0 + j Mt
            if (m0 * u2 - y) % Mt == 0:
                return True
    return False


def v4():
    out = {}
    ok = True
    for p, r, B in ((3, 8, 27), (5, 5, 25)):
        dis = []
        for x in range(1, B + 1):
            for y in range(1, B + 1):
                if in_closure_odd(x, y, p) != solvable_mod(x, y, p, r):
                    dis.append((x, y))
        out[p] = {"pairs": B * B, "mod": "%d^%d" % (p, r),
                  "disagreements": dis[:8]}
        ok = ok and not dis
    record("V4 odd-p valuation criterion vs residue solver", ok, out)


# V5 - odd-p measure from the valuation classification (second derivation).
def v5():
    out = {}
    ok = True
    for p in (3, 5, 7, 11, 13):
        P = Fraction(p)
        # unit-class probabilities computed by counting residues mod p^R
        # diagonal: 1 - 4t a square (or 0) with t a unit.  Bracket mod p^R.
        R = 6 if p < 7 else 4
        M = p ** R
        good = und = 0
        units = 0
        for t in range(M):
            if t % p == 0:
                continue
            units += 1
            s = (1 - 4 * t) % M
            if s == 0:
                und += 1
                continue
            v = vp(s, p)
            if v % 2 == 0 and v < R and legendre(s // p ** v, p) == 1:
                good += 1
            elif v % 2 == 1 or v >= R:
                if v >= R:
                    und += 1
        lo, hi = Fraction(good, units), Fraction(good + und, units)
        exact_diag = (P * P - 2 * P - 2) / (2 * (P + 1) * (P - 1))
        asc_qr = Fraction(sum(1 for t in range(1, p) if legendre(-t, p) == 1),
                          p - 1)
        Pdesc = 1 / (P + 1)
        Pdiag = (P - 1) / (P + 1)
        Pgap_even = 1 / (P + 1) ** 2           # P(b - a in 2Z_{>0})
        mu = Pdesc + Pdiag * exact_diag + Pgap_even * asc_qr
        good_ = (lo <= exact_diag <= hi and asc_qr == Fraction(1, 2)
                 and mu == mu_odd(p))
        ok = ok and good_
        out[p] = {"diag_bracket": [float(lo), float(hi)],
                  "diag_exact": str(exact_diag), "mu": str(mu)}
    record("V5 valuation-classification measure equals (p^2+1)/(2(p+1)^2)",
           ok, out)


# V6 - residue images: upper bounds, monotone, cross-release consistency.
def v6():
    rows = read_csv(os.path.join(RES, "residue_images_local_fields.csv"))
    by = {}
    for r in rows:
        by.setdefault(r["ring"], []).append(
            (int(r["k_(mod_p^k)"]), Fraction(int(r["image_classes"]),
                                             int(r["all_classes"])),
             Fraction(r["predicted_measure"])))
    ok = True
    out = {}
    for ring, lst in by.items():
        lst.sort()
        dens = [d for _, d, _ in lst]
        mu = lst[0][2]
        mono = all(a >= b for a, b in zip(dens, dens[1:]))
        above = all(d >= mu for d in dens)
        ok = ok and mono and above
        out[ring] = {"last_density": float(dens[-1]), "measure": float(mu),
                     "nonincreasing": mono, "all_above": above}
    v1rows = read_csv(os.path.join(V001, "results", "residue_image_counts.csv"))
    v1c = {int(r["r"]): int(r["image_classes_mod_2^r"]) for r in v1rows}
    z2 = {int(r["k_(mod_p^k)"]): int(r["image_classes"])
          for r in rows if r["ring"] == "Z_2"}
    same = all(v1c[k] == z2[k] for k in z2)
    gauss = [int(r["image_classes"]) for r in rows if r["ring"] == "Z_2[i]"]
    ok = ok and same
    out["Z_2 equals v001 counts"] = same
    out["Z_2[i] counts"] = gauss
    record("V6 residue densities nonincreasing upper bounds; Z_2 = v001", ok, out)


# V7 - closed forms: dyadic (2,1) reproduces v001's independent 25/72.
def v7():
    vals = {"(2,1)": mu_dyadic(2, 1), "(2,2)": mu_dyadic(2, 2)}
    ok = vals["(2,1)"] == Fraction(25, 72) and vals["(2,2)"] == Fraction(205, 576)
    incr = all(mu_dyadic(q, e) < mu_dyadic(q, e + 1) for q in (2, 4, 8)
               for e in range(1, 12))
    record("V7 dyadic formula: 25/72 at (2,1), 205/576 at (2,2), increasing in e",
           ok and incr, {k: str(v) for k, v in vals.items()} | {"increasing": incr})


# V8 - diameter two without the collapse vertex, using v001's Z_2 criterion.
def v8():
    sys.path.insert(0, os.path.join(V001, "scripts"))
    from bia_common import in_closure as in2
    rng = random.Random(7)
    bad = 0
    for _ in range(3000):
        x = rng.choice([-1, 1]) * rng.randrange(1, 1 << 30)
        y = rng.choice([-1, 1]) * rng.randrange(1, 1 << 30)
        c = max(1, vp(y, 2) - vp(x, 2) + 1)
        N = 2 ** c - 1
        # z = x (N+1)^2 / N; replace by an integer congruent mod 2^200
        # (closure membership of (z, y) depends only on v(z) > v(y))
        zN = x * (N + 1) ** 2
        z = zN * pow(N, -1, 1 << 200) % (1 << 200)
        if z == 0 or not in2(z, y):
            bad += 1
        # first edge exactly: (x, x(N+1)^2/N) = Phi(x/N, N), x/N in Z_2 (N odd)
        m = Fraction(x, N)
        if m.denominator % 2 == 0 or (m * N, m * (N + 1) ** 2) != (x, Fraction(zN, N)):
            bad += 1
        if (zN - z * N) % (1 << 200):     # z is the 2-adic value mod 2^200
            bad += 1
    non_edge = (not in2(1, 1)) and (not in_closure_odd(1, 1, 3))
    record("V8 x -> z -> y with z != 0 (Z_2); (1,1) is a non-edge in Z_2, Z_3",
           bad == 0 and non_edge, {"failures": bad, "non_edge": non_edge})


def main():
    for f in (v1, v2, v3, v4, v5, v6, v7, v8):
        f()
    out = {"release": "BIA-I v002", "all_pass": ok_all, "checks": checks}
    with open(os.path.join(RES, "verification.json"), "w") as fh:
        json.dump(out, fh, indent=2)
    print("ALL PASS" if ok_all else "VERIFICATION FAILED")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
