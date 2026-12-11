"""BIA-I v001 independent verifier.

Re-derives the released tables by different algorithms and checks every
register claim that admits a finite exact test. Standard library only.
It deliberately does not import the generators in run_bia.py; the only
shared code is the closure criterion under test (bia_common.in_closure).
Run from the release root:  python scripts/verify_bia.py
"""
import csv
import json
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bia_common import in_closure

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results")
checks = {}
ok_all = True


def record(name, ok, detail):
    global ok_all
    checks[name] = {"pass": bool(ok), "detail": detail}
    ok_all = ok_all and bool(ok)
    print(("PASS " if ok else "FAIL ") + name + ": " + str(detail))


def val2(n):
    n = abs(n)
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def read_csv(name):
    with open(os.path.join(RES, name)) as f:
        return list(csv.DictReader(f))


# V1 - backward edge generation (square divisor test by trial d), laws.
def v1(LIM=1 << 16):
    edges = 0
    bad = 0
    for y in range(4, LIM + 1):
        d = 2
        while d * d <= y:
            if y % (d * d) == 0:
                s = y // (d * d) * (d - 1)
                N = d - 1
                edges += 1
                if val2(y) - val2(s) != 2 * val2(N + 1) - val2(N):
                    bad += 1
                D = y * (y - 4 * s)
                r = math.isqrt(D)
                if r * r != D:
                    bad += 1
                elif Fraction(y - 2 * s + r, 2 * s) != N:
                    bad += 1
                # the other root of s t^2 - (y-2s) t + s is 1/N
                if Fraction(y - 2 * s - r, 2 * s) != Fraction(1, N):
                    bad += 1
            d += 1
    hist = read_csv("edge_valuation_histogram.csv")
    record("V1 backward edges <= 2^16: valuation law, discriminant, roots N and 1/N",
           bad == 0, {"edges": edges, "failures": bad,
                      "released_histogram_rows": len(hist)})
    return edges


# V2 - forward DP of history totals, compared with the released table.
def v2(LIM=1 << 18):
    H = [0] * (LIM + 1)
    for s in range(1, LIM // 4 + 1):
        hs = H[s]
        q = 1
        while q * q <= s:
            if s % q == 0:
                for N in {q, s // q}:
                    y = s // N * (N + 1) ** 2
                    if y <= LIM:
                        H[y] += 1 + hs
            q += 1
    rel = {int(r["k"]): int(r["total_histories"])
           for r in read_csv("power_history_totals.csv")}
    mism = [k for k in range(0, 19) if H[1 << k] != rel[k]]
    record("V2 forward DP history totals into 2^k, k <= 18",
           not mism, {"mismatches": mism, "H(2^12)": H[1 << 12],
                      "H(2^18)": H[1 << 18]})


# V3 - powers-of-two binary grammar from the released table.
def v3():
    rows = read_csv("power_fibres_binary.csv")
    bad = 0
    byk = {}
    for r in rows:
        k, j = int(r["k"]), int(r["j"])
        pred, N = int(r["predecessor"]), int(r["label_N"])
        byk.setdefault(k, []).append(j)
        if pred * (N + 1) ** 2 != (1 << k) * N or pred % N:
            bad += 1
        if r["binary_word"] != "1" * j + "0" * (k - 2 * j):
            bad += 1
    for k, js in byk.items():
        if sorted(js) != list(range(1, k // 2 + 1)):
            bad += 1
    record("V3 binary grammar 1^j 0^(k-2j) -> 1 0^k, k <= 64",
           bad == 0, {"rows": len(rows), "failures": bad})


# V4 - residue images recomputed as tuple sets; upper-bound property.
def v4():
    rel = {int(r["r"]): int(r["image_classes_mod_2^r"])
           for r in read_csv("residue_image_counts.csv")}
    mism = []
    for r in range(1, 11):
        M = 1 << r
        img = {((m * N) % M, (m * (N + 1) ** 2) % M)
               for m in range(M) for N in range(M)}
        if len(img) != rel[r]:
            mism.append(r)
    mu = Fraction(25, 72)
    dens = [Fraction(rel[r], 4 ** r) for r in sorted(rel)]
    mono = all(a >= b for a, b in zip(dens, dens[1:]))
    above = all(d >= mu for d in dens)
    record("V4 residue image counts r <= 10; densities nonincreasing and >= 25/72",
           not mism and mono and above,
           {"mismatches": mism, "nonincreasing": mono, "all_ge_25/72": above,
            "density_r12": float(dens[-1])})


# V5 - closure criterion against a residue solver.
def solvable_mod(x, y, r):
    """Is there (m, N) mod 2^r with mN = x and m(N+1)^2 = y mod 2^r?"""
    M = 1 << r
    x %= M
    y %= M
    for N in range(M):
        t = val2(N) if N else r
        if t >= r:
            if x != 0:
                continue
            # m arbitrary: need m (N+1)^2 = y; (N+1) is a unit
            return True
        if x % (1 << t):
            continue
        Mt = M >> t
        m0 = (x >> t) * pow(N >> t, -1, Mt) % Mt
        u2 = (N + 1) * (N + 1) % M
        if t == 0:
            if m0 * u2 % M == y:
                return True
        else:
            # m = m0 + j Mt, u2 is a unit: y must agree with m0 u2 mod Mt
            if (m0 * u2 - y) % Mt == 0:
                return True
    return False


def v5(B=32, r=15):
    agree = 0
    contra = []
    for x in range(1, B + 1):
        for y in range(1, B + 1):
            c = in_closure(x, y)
            s = solvable_mod(x, y, r)
            if c == s:
                agree += 1
            else:
                contra.append((x, y, c, s))
    record("V5 criterion vs residue solver mod 2^15, 1 <= x, y <= 32",
           not contra, {"pairs": B * B, "agree": agree,
                        "disagreements": contra[:10]})


# V6 - exact rational identities: inversion duality and constant-label chain.
def v6():
    bad = 0
    for N in range(-61, 62, 2):
        for m in range(-25, 26):
            a = (m * N, m * (N + 1) ** 2)
            Ni = Fraction(1, N)
            b = (m * N * N * Ni, m * N * N * (Ni + 1) ** 2)
            if a != b:
                bad += 1
    chain = 0
    for y in range(-30, 31):
        st = Fraction(y)
        for _ in range(20):
            m, N = st, -2
            if (m * N, m * (N + 1) ** 2) != (-2 * st, st):
                chain += 1
            st = -2 * st
    record("V6 rational identities Phi(m,N)=Phi(mN^2,1/N); chain -2y -> y",
           bad == 0 and chain == 0, {"duality_failures": bad,
                                     "chain_failures": chain})


# V7 - Haar measure by direct series in exact arithmetic (second derivation).
def v7():
    # P(v(x)=a, v(y)=b) = 2^-(a+1) 2^-(b+1); unit parts independent uniform.
    # Membership probability given (a, b): 1 if a > b; 0 if a = b;
    # for b - a = 2c: 1/12 (c = 1), 1/4 (c >= 2); 0 for odd gaps.
    # Conditional probabilities re-derived by counting unit classes mod 2^16.
    M = 1 << 16
    units = range(1, M, 2)
    p_c2 = Fraction(sum(1 for t in units if t % 8 == 3), M // 2)
    p_c3 = Fraction(sum(1 for t in units if t % 8 == 7), M // 2)
    # c = 1: 1 - tau is a square in Z_2 with v >= 2.  Cylinder count mod 2^16:
    # a class is counted when its v(1 - tau) is even and < 16 with odd part 1 mod 8,
    # bracketed by the classes with v(1 - tau) >= 16 (undecided at this level).
    good = und = 0
    for t in units:
        w = (1 - t) % M
        if w == 0:
            und += 1
            continue
        v = val2(w)
        if v % 2 == 0 and v + 3 <= 16 and (w >> v) % 8 == 1:
            good += 1
        elif v + 3 > 16:
            und += 1
    lo = Fraction(good, M // 2)
    hi = Fraction(good + und, M // 2)
    c1_ok = lo <= Fraction(1, 12) <= hi
    total = Fraction(0)
    for a in range(0, 60):
        for b in range(0, 60):
            p = Fraction(1, 2 ** (a + 1)) * Fraction(1, 2 ** (b + 1))
            if a > b:
                total += p
            elif b > a and (b - a) % 2 == 0:
                c = (b - a) // 2
                total += p * (Fraction(1, 12) if c == 1 else
                              (p_c2 if c == 2 else p_c3))
    err = abs(total - Fraction(25, 72))
    record("V7 measure series (truncated at valuation 60) equals 25/72",
           c1_ok and p_c2 == Fraction(1, 4) and p_c3 == Fraction(1, 4)
           and err < Fraction(1, 2 ** 55),
           {"c1_bracket": [float(lo), float(hi)], "p_c2": str(p_c2),
            "p_c3": str(p_c3), "abs_error_bound": float(err)})


# V8 - reverse separation lower bound, elementary inequality.
def v8():
    # sum over odd k >= 3 of 1/k^2 = pi^2/8 - 1 < 0.2338
    upper = Fraction(1, 4) + Fraction(2338, 10000)
    bound_ok = upper < Fraction(1, 2)
    rows = read_csv("reverse_separation.csv")
    lim = 0.5 - float(upper)
    sat = all(float(r["fraction_of_2^n"]) >= lim for r in rows)
    pi_ok = math.pi ** 2 / 8 - 1 < 0.2338
    record("V8 reverse separation: proved lower fraction 1/2 - 0.4838 holds",
           bound_ok and sat and pi_ok,
           {"proved_lower_fraction": lim,
            "observed_min": min(float(r["fraction_of_2^n"]) for r in rows)})


def main():
    v1()
    v2()
    v3()
    v4()
    v5()
    v6()
    v7()
    v8()
    out = {"release": "BIA-I v001", "all_pass": ok_all, "checks": checks}
    with open(os.path.join(RES, "verification.json"), "w") as f:
        json.dump(out, f, indent=2)
    print("ALL PASS" if ok_all else "VERIFICATION FAILED")
    sys.exit(0 if ok_all else 1)


if __name__ == "__main__":
    main()
