"""Rational-arithmetic check of the curvature identities and of Proposition 5.2.  Python standard library only.

For the family p_i proportional to x_i = prod_a t_a^(w_ia), with t_a rational, the second fundamental form of
p -> 2 sqrt(p) has inner products that are rational functions of p (the square roots occur in pairs).  Hence
|R - 1/4|^2, |Ric - (r-1)/4 g|^2 and S - r(r-1)/4 are computed exactly, from the Gauss equation, with no external library.
Run:  python3 lite_check_mics_i_v003_1.py
"""
import itertools, json, sys
from fractions import Fraction as F


def inv(M):
    n = len(M)
    A = [[F(x) for x in M[i]] + [F(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c])
        A[c], A[p] = A[p], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return sum(A[i][i] for i in range(len(A)))


def curvature(W, t, kappa=None):
    """exact (|R-1/4|_F^2, |Ric-(r-1)g/4|_F^2, S - r(r-1)/4) at the point with exp(theta_a) = t_a (Frobenius norms
    of the operators, which are comparable with the operator norms up to a factor depending on r only)."""
    r, m = len(W[0]), len(W)
    kappa = kappa or [F(1)] * m
    x = [kappa[i] * eval_monomial(t, W[i]) for i in range(m)]
    Z = sum(x)
    p = [v / Z for v in x]
    mean = [sum(p[i] * W[i][a] for i in range(m)) for a in range(r)]
    c = [[W[i][a] - mean[a] for a in range(r)] for i in range(m)]
    g = [[sum(p[i] * c[i][a] * c[i][b] for i in range(m)) for b in range(r)] for a in range(r)]
    gi = inv(g)
    # the vectors II_ab have components sqrt(p_i) * u_ab(i) before projection; <f_a, .> are sums over i of p_i c_a u
    u = {(a, b): [c[i][a] * c[i][b] / 2 - g[a][b] for i in range(m)] for a in range(r) for b in range(r)}
    def ip(a, b):                                  # <v, f_0>, <v, f_a>, <v, v'>
        return sum(p[i] * u[a][i] * u[b][i] for i in range(m))
    f0 = {k: sum(p[i] * u[k][i] for i in range(m)) for k in u}
    fa = {(k, a): sum(p[i] * u[k][i] * c[i][a] for i in range(m)) for k in u for a in range(r)}
    def II(k, l):                                  # <II_k, II_l> (normal parts)
        s = ip(k, l) - f0[k] * f0[l]
        for a in range(r):
            for b in range(r):
                s -= fa[k, a] * gi[a][b] * fa[l, b]
        return s
    Q = {}
    for a, b, xx, y in itertools.product(range(r), repeat=4):
        Q[a, b, xx, y] = II((a, xx), (b, y)) - II((a, y), (b, xx))
    pairs = list(itertools.combinations(range(r), 2))
    Qm = [[Q[a, b, xx, y] for (xx, y) in pairs] for (a, b) in pairs]
    Gm = [[g[a][xx] * g[b][y] - g[a][y] * g[b][xx] for (xx, y) in pairs] for (a, b) in pairs]
    M = mul(inv(Gm), Qm)
    Ricc = [[sum(gi[a][y] * Q[a, b, xx, y] for a in range(r) for y in range(r)) for xx in range(r)] for b in range(r)]
    RM = mul(gi, Ricc)
    return tr(mul(M, M)), tr(mul(RM, RM)), tr(RM)


def eval_monomial(t, w):
    v = F(1)
    for ta, wa in zip(t, w):
        v *= ta ** wa
    return v


def main():
    results, ok = {}, True
    # 1. Proposition 5.2: W = {0, e1, e2, e3, (1,1,1)}, u = (1,0,1), theta = t u + z
    W = [[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]
    z = [F(3, 2), F(4, 5), F(7, 4)]                            # exp(z_a)
    rows = []
    for s in (6, 12, 18, 24, 30):
        t = [F(2) ** s * z[0], z[1], F(2) ** s * z[2]]
        R2, Ric2, S = curvature(W, t)
        rows.append((s, float(R2 ** F(1, 2)) if False else float(R2) ** 0.5, float(Ric2) ** 0.5, float(S)))
    results["proposition_5_2"] = [dict(s=s, norm_R=a, norm_Ric=b, scalar_excess=c) for s, a, b, c in rows]
    growth = [(rows[i + 1][1] / rows[i][1], rows[i + 1][2] / rows[i][2]) for i in range(len(rows) - 1)]
    ok &= all(abs(gr[0] / 2 ** 6 - 1) < 0.02 and abs(gr[1] / 2 ** 6 - 1) < 0.02 for gr in growth[1:])   # exponent 1
    ok &= abs(rows[-1][3] - rows[-2][3]) < 1e-6 * max(1.0, abs(rows[-1][3])) + 1e-6
    # 2. exponent rho = 1 for R and Ric, 0 for S: rates
    results["growth_ratios_per_6_doublings"] = growth
    # 3. a configuration without relations has R = 1/4 exactly
    W3 = [[0, 0], [1, 0], [0, 1]]
    R2, Ric2, S = curvature(W3, [F(5, 3), F(1, 7)])
    ok &= R2 == 0 and Ric2 == 0 and S == 0
    results["simplex"] = (str(R2), str(Ric2), str(S))
    results["status"] = "PASS" if ok else "FAIL"
    json.dump(results, open("lite_check_mics_i_v003_1.json", "w"), indent=1)
    print(results["status"], json.dumps(results["proposition_5_2"])[:600])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
