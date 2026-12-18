#!/usr/bin/env python3
"""Exact certificates for the finite rational log-rank identity (Chapter 16 note, Section 2).

For positive rationals Q_1..Q_n let V=(v_p(Q_i)) be the integer prime-valuation matrix.  Then
    dim_Q span_Q{log Q_i} = rank_Q V = r.
This script computes r and a self-checking certificate for each family:
  * lower bound  r >= s : a nonzero s x s minor (exact Fraction determinant);
  * upper bound  r <= n-t: t rational kernel vectors c with V c = 0, each verified by exact rational
    arithmetic (prod Q_i^{d c_i} = 1), together with a nonzero t x t minor of the kernel basis;
  * independent cross-checks: exact Fraction row reduction; Smith normal form of V (sympy);
  * mpmath evaluation of sum c_i log Q_i at 60 digits (illustration only, not part of the certificate).
No floating-point value enters a decision.  Output: stage3/evidence/chapter16_certificates.json
Usage: python3 scripts/chapter16_certificates.py
"""
import itertools, json, os, random, sys
from fractions import Fraction
import sympy
from sympy import Matrix, factorint, primerange, ZZ
from sympy.matrices.normalforms import smith_normal_form
import mpmath

HERE = os.path.dirname(os.path.abspath(__file__)); WS = os.path.dirname(HERE)
mpmath.mp.dps = 60


def valuations(q):
    q = Fraction(q)
    d = {}
    for p, e in factorint(q.numerator).items():
        d[p] = d.get(p, 0) + e
    for p, e in factorint(q.denominator).items():
        d[p] = d.get(p, 0) - e
    return d


def matrix_of(Q):
    vs = [valuations(q) for q in Q]
    P = sorted({p for v in vs for p in v})
    return P, [[v.get(p, 0) for v in vs] for p in P]


def frac_rank_and_kernel(M, n):
    """Row reduction over Q.  Returns (rank, pivots, kernel basis as lists of Fractions)."""
    A = [[Fraction(x) for x in row] for row in M]
    piv, r = [], 0
    for c in range(n):
        pr = next((i for i in range(r, len(A)) if A[i][c] != 0), None)
        if pr is None:
            continue
        A[r], A[pr] = A[pr], A[r]
        inv = 1 / A[r][c]
        A[r] = [x * inv for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[r])]
        piv.append(c)
        r += 1
        if r == len(A):
            break
    free = [c for c in range(n) if c not in piv]
    ker = []
    for f in free:
        v = [Fraction(0)] * n
        v[f] = Fraction(1)
        for i, c in enumerate(piv):
            v[c] = -A[i][f]
        ker.append(v)
    return len(piv), piv, ker


def det_frac(M):
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    d = Fraction(1)
    for c in range(n):
        pr = next((i for i in range(c, n) if A[i][c] != 0), None)
        if pr is None:
            return Fraction(0)
        if pr != c:
            A[c], A[pr] = A[pr], A[c]
            d = -d
        d *= A[c][c]
        for i in range(c + 1, n):
            f = A[i][c] / A[c][c]
            if f:
                A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return d


def certificate(Q, label):
    n = len(Q)
    P, V = matrix_of(Q)
    r, piv, ker = frac_rank_and_kernel(V, n)
    out = dict(label=label, Q=[str(Fraction(q)) for q in Q], primes=P, V=V, n=n, r=r)
    # lower bound: nonzero r x r minor on rows chosen by transposed elimination, columns = pivots
    rows = None
    if r:
        Vt = [list(col) for col in zip(*V)]
        _, rpiv, _ = frac_rank_and_kernel(Vt, len(P))
        rows = rpiv[:r]
        minor = [[V[i][c] for c in piv] for i in rows]
        dm = det_frac(minor)
        out["minor"] = dict(rows=[P[i] for i in rows], cols=piv, det=str(dm))
        lower_ok = dm != 0
    else:
        lower_ok = True
        out["minor"] = dict(rows=[], cols=[], det="1")
    # upper bound: kernel vectors verified exactly
    kern_ok = True
    kern = []
    for v in ker:
        den = 1
        for x in v:
            den = den * x.denominator // sympy.gcd(den, x.denominator)
        c = [int(x * den) for x in v]
        g = 0
        for x in c:
            g = sympy.gcd(g, x)
        c = [x // int(g) for x in c]
        # exact check prod Q_i^{c_i} == 1
        prod = Fraction(1)
        for q, e in zip(Q, c):
            prod *= Fraction(q) ** e
        ok = (prod == 1)
        kern_ok &= ok
        res = mpmath.fsum(e * mpmath.log(mpmath.mpf(Fraction(q).numerator) / Fraction(q).denominator) for q, e in zip(Q, c))
        kern.append(dict(c=c, exact_product_is_1=ok, mp_residual=mpmath.nstr(abs(res), 3)))
    out["kernel_basis"] = kern
    out["kernel_dim"] = len(ker)
    out["n_minus_r"] = n - r
    # independence of kernel vectors: nonzero minor of the kernel matrix
    if kern:
        K = [k["c"] for k in kern]
        kr, _, _ = frac_rank_and_kernel(K, n)
        kern_indep = (kr == len(kern))
    else:
        kern_indep = True
    # Smith normal form cross-check
    snf_rank = None
    if P:
        S = smith_normal_form(Matrix(V), domain=ZZ)
        diag = [S[i, i] for i in range(min(S.shape)) if S[i, i] != 0]
        snf_rank = len(diag)
        out["smith_invariant_factors"] = [int(abs(x)) for x in diag]
    else:
        snf_rank = 0
    sympy_rank = Matrix(V).rank() if P else 0
    out["checks"] = dict(lower_bound_minor_nonzero=lower_ok, kernel_vectors_exact=kern_ok,
                         kernel_basis_independent=kern_indep, kernel_dim_equals_n_minus_r=(len(ker) == n - r),
                         smith_rank_equals_r=(snf_rank == r), sympy_rank_equals_r=(sympy_rank == r))
    out["certified"] = all(out["checks"].values())
    return out


def main():
    fams = []
    fams.append(("Q1=3/2, Q2=4/3 (packet example)", [Fraction(3, 2), Fraction(4, 3)]))
    fams.append(("Q=2, 3/2, 4/3 (one relation, 2=(3/2)(4/3))", [Fraction(2), Fraction(3, 2), Fraction(4, 3)]))
    fams.append(("Fermat schedule factors 1+2^(-2^(j-1)), j=1..6", [Fraction(2 ** (2 ** (j - 1)) + 1, 2 ** (2 ** (j - 1))) for j in range(1, 7)]))
    fams.append(("even-index selected factors of the squaring schedule, a=2,8,32", [Fraction(2 ** a + 1, 2 ** a) for a in (2, 8, 32)]))
    fams.append(("single-step amplifications (N+1)/N, N=1..30", [Fraction(N + 1, N) for N in range(1, 31)]))
    fams.append(("dyadic a_j=j: 1+2^(-j), j=1..20", [Fraction(2 ** j + 1, 2 ** j) for j in range(1, 21)]))
    fams.append(("b=3: 1+3^(-j), j=1..12", [Fraction(3 ** j + 1, 3 ** j) for j in range(1, 13)]))
    fams.append(("joint family 1+2^(-j), 1+3^(-j), j=1..8", [Fraction(2 ** j + 1, 2 ** j) for j in range(1, 9)] + [Fraction(3 ** j + 1, 3 ** j) for j in range(1, 9)]))
    rnd = random.Random(20261215)
    for t in range(200):
        n = rnd.randint(3, 12)
        Q = []
        for _ in range(n):
            ln = rnd.randint(1, 6)
            q = Fraction(1)
            for _ in range(ln):
                N = rnd.randint(1, 40)
                q *= Fraction(N + 1, N)
            Q.append(q)
        fams.append(("random family %03d" % t, Q))
    results = []
    for lab, Q in fams:
        results.append(certificate(Q, lab))
    named = results[:8]
    # prediction for the single-step family: r = number of primes <= 31
    pred = len(list(primerange(2, 32)))
    named_check = dict(single_step_N1_30_rank=results[4]["r"], primes_up_to_31=pred, equal=(results[4]["r"] == pred))
    dm = Fraction(results[0]["minor"]["det"])
    summary = dict(families=len(results), certified=sum(r["certified"] for r in results),
                   random_families=200, packet_example_determinant=str(dm),
                   packet_example_rank=results[0]["r"], named_check=named_check,
                   all_certified=all(r["certified"] for r in results))
    outp = os.path.join(WS, "stage3", "evidence", "chapter16_certificates.json")
    os.makedirs(os.path.dirname(outp), exist_ok=True)
    with open(outp, "w", encoding="utf-8") as f:
        json.dump(dict(summary=summary, named=named, random_count=200,
                       random_ranks=[r["r"] for r in results[8:]]), f, indent=1)
    print(json.dumps(summary, indent=1))
    for r in named:
        print("%-72s n=%-2d r=%-2d det/minor=%s certified=%s" % (r["label"], r["n"], r["r"], r["minor"]["det"], r["certified"]))
    sys.exit(0 if summary["all_certified"] and named_check["equal"] and str(dm) in ("-1",) else 1)


if __name__ == "__main__":
    main()
