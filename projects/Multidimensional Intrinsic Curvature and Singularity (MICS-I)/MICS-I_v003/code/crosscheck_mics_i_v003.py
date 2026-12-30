"""Second computation of the main numbers of MICS-I version 003.  Run:  python3 crosscheck_mics_i_v003.py

No code is shared with the other scripts.  Curvature is obtained from the second fundamental form of
p -> 2 sqrt(p) in high precision; exponents are measured as slopes along rays; critical rays and faces are
found from those slopes; the tail constants are integrated from the curvature itself.
"""
import itertools, json
from math import gcd
from mpmath import mp, mpf, matrix, sqrt, exp, log, cholesky, eigsy, pi, fsum


def quantities(W, theta):
    """(sqrt det g, |R - 1/4|, |Ric - (r-1)/4 g|, |S - r(r-1)/4|) with unit weights."""
    r, m = len(theta), len(W)
    h = [fsum(a * b for a, b in zip(w, theta)) for w in W]
    top = max(h)
    e = [exp(x - top) for x in h]
    Z = fsum(e)
    p = [x / Z for x in e]
    mean = [fsum(p[i] * W[i][a] for i in range(m)) for a in range(r)]
    c = [[W[i][a] - mean[a] for a in range(r)] for i in range(m)]
    g = matrix(r, r)
    for a in range(r):
        for b in range(r):
            g[a, b] = fsum(p[i] * c[i][a] * c[i][b] for i in range(m))
    X = [2 * sqrt(x) for x in p]
    frame = [[x / 2 for x in X]] + [[sqrt(p[i]) * c[i][a] for i in range(m)] for a in range(r)]
    ortho = []
    for v in frame:                                         # Gram-Schmidt: normal direction and tangent space
        for o in ortho:
            s = fsum(x * y for x, y in zip(v, o))
            v = [x - s * y for x, y in zip(v, o)]
        n = sqrt(fsum(x * x for x in v))
        ortho.append([x / n for x in v])
    second = {}
    for a in range(r):
        for b in range(r):
            v = [sqrt(p[i]) * (c[i][a] * c[i][b] / 2 - g[a, b]) for i in range(m)]
            for o in ortho:
                s = fsum(x * y for x, y in zip(v, o))
                v = [x - s * y for x, y in zip(v, o)]
            second[a, b] = v
    dot = lambda x, y: fsum(s * t for s, t in zip(x, y))
    Q = lambda a, b, x, y: dot(second[a, x], second[b, y]) - dot(second[a, y], second[b, x])
    pairs = list(itertools.combinations(range(r), 2))
    Qm = matrix(len(pairs), len(pairs))
    Gm = matrix(len(pairs), len(pairs))
    for i, (a, b) in enumerate(pairs):
        for j, (x, y) in enumerate(pairs):
            Qm[i, j] = Q(a, b, x, y)
            Gm[i, j] = g[a, x] * g[b, y] - g[a, y] * g[b, x]

    def norm(M, G):
        L = cholesky(G) ** -1
        A = L * M * L.T
        ev = eigsy((A + A.T) / 2, eigvals_only=True)
        return max(abs(x) for x in ev), abs(fsum(ev))

    gi = g ** -1
    Ric = matrix(r, r)
    for b in range(r):
        for y in range(r):
            Ric[b, y] = fsum(gi[a, x] * Q(a, b, x, y) for a in range(r) for x in range(r))
    ric, scal = norm(Ric, g)
    return sqrt(mp.det(g)), norm(Qm, Gm)[0], ric, scal


def det_int(M):
    if not M:
        return 1
    return sum((-1) ** j * M[0][j] * det_int([row[:j] + row[j + 1:] for row in M[1:]]) for j in range(len(M)))


def rays(W):
    r = len(W[0])
    D = {tuple(a - b for a, b in zip(x, y)) for x in W for y in W if x != y}
    out = set()
    for S in itertools.combinations(sorted(D), r - 1):
        u = [(-1) ** t * det_int([[v for c, v in enumerate(row) if c != t] for row in S]) for t in range(r)]
        g = gcd(*u)
        if g:
            out.add(tuple(x // g for x in u))
            out.add(tuple(-x // g for x in u))
    return sorted(out)


OFFSET = [mpf("0.31"), mpf("-0.17"), mpf("0.43"), mpf("0.11")]


def ray_exponents(W, u, t0=24, t1=30):
    """(V, rho) of the curvature operator as slopes along t u + z."""
    h = [sum(a * b for a, b in zip(w, u)) for w in W]
    old = mp.dps
    mp.dps = int((max(h) - min(h)) * t1 * 1.4) + 50
    vals = [quantities(W, [t * u[i] + OFFSET[i] for i in range(len(u))]) for t in (t0, t1)]
    V = -log(vals[1][0] / vals[0][0]) / (t1 - t0)
    rho = None
    if vals[0][1] > mpf(10) ** (-mp.dps // 3):
        rho = log(vals[1][1] / vals[0][1]) / (t1 - t0)
    mp.dps = old
    return float(V), None if rho is None else float(rho)


def threshold(W):
    best, found = None, []
    for u in rays(W):
        V, rho = ray_exponents(W, u)
        if rho is not None and rho > 0.25:
            found.append((u, V, rho))
    best = min(V / rho for _, V, rho in found)
    return best, [(u, V, rho) for u, V, rho in found if abs(V / rho - best) < 1e-4]


def labels(S):
    def expo(n):
        v = []
        for p in (2, 3, 5):
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            v.append(k)
        return v
    D = [[2 * a - b for a, b in zip(expo(N + 1), expo(N))] for N in S]
    return [[x - y for x, y in zip(w, D[0])] for w in D]


def density(W, theta, q):
    vol, op, _, _ = quantities(W, theta)
    return vol * op ** q


EXAMPLES = {
    "planar4": [[0, 1], [1, 0], [2, 1], [0, 2]],
    "labels_1_2_3_4_9": labels([1, 2, 3, 4, 9]),
    "five_points": [[0, 2, 2], [1, 0, 1], [1, 2, 2], [1, 2, 0], [2, 2, 1]],
    "family_2_3": [[3, 3], [0, 0], [3, -1], [1, 0]],
    "family_3_2": [[2, 2, 2], [2, 0, 3], [0, 0, 0], [2, -1, 0], [1, 0, 0]],
    "bipyramid": [[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]],
}

if __name__ == "__main__":
    mp.dps = 60
    out, ok = {}, True
    # thresholds from slopes
    expected = dict(planar4=1.5, labels_1_2_3_4_9=1.5, five_points=1.5, family_2_3=23 / 22, family_3_2=27 / 26,
                    bipyramid=1.25)
    crit = {}
    for name, W in EXAMPLES.items():
        q, rr = threshold(W)
        crit[name] = rr
        out[name] = dict(q=q, expected=expected[name], critical_rays=[list(u) for u, _, _ in rr])
        ok &= abs(q - expected[name]) < 1e-5
        print(name, q, [u for u, _, _ in rr], flush=True)

    # planar example: the density is sqrt(3)/81 inside the critical cone, and the constant follows
    mp.dps = 120
    W = EXAMPLES["planar4"]
    d = density(W, [mpf(60), mpf(27)], mpf(3) / 2)
    C = float(mpf(4) / 3 * mpf(1) / 2 * d)
    out["planar_constant"] = dict(density=float(d), constant=C, expected=2 / (81 * 3 ** 0.5))
    ok &= abs(C / (2 / (81 * 3 ** 0.5)) - 1) < 1e-8
    print("planar constant", C, flush=True)

    # rank three, k = 3: the density is constant inside the critical cone
    W = EXAMPLES["five_points"]
    found = {u: r for u, _, r in crit["five_points"]}

    def inside(x, T):
        d = det_int([list(t) for t in T])
        return d != 0 and all(det_int([list(x) if i == j else list(T[i]) for i in range(3)]) * d >= 0
                              for j in range(3))

    # the critical cone is spanned by the three rays which contain all the others
    gens = next(list(T) for T in itertools.combinations(found, 3) if all(inside(x, T) for x in found))
    rho = [found[u] for u in gens]
    vol = abs(det_int([list(u) for u in gens])) / 6 / (round(rho[0]) * round(rho[1]) * round(rho[2]))
    inner = [sum(u[i] / r for u, r in zip(gens, rho)) for i in range(3)]
    mp.dps = 260
    d = density(W, [mpf(40 * x) for x in inner], mpf(3) / 2)
    total = float(2 * vol * d)
    out["rank_three_constant"] = dict(constant=total, expected=1 / (81 * 3 ** 0.5), critical_cone=[list(u) for u in gens])
    ok &= abs(total / (1 / (81 * 3 ** 0.5)) - 1) < 1e-6
    print("five points constant", total, flush=True)

    # {1,2,3,4,9}: two planar critical cones, each with a transverse line
    W = EXAMPLES["labels_1_2_3_4_9"]
    R = crit["labels_1_2_3_4_9"]
    parts = []
    for (u, Vu, ru), (v, Vv, rv) in itertools.combinations(R, 2):
        mid = [a / ru + b / rv for a, b in zip(u, v)]
        scale = 1
        while any(abs(x * scale - round(x * scale)) > 1e-6 for x in mid):
            scale += 1
        m = tuple(round(x * scale) for x in mid)
        Vm, rm = ray_exponents(W, m)
        if rm is None or abs(Vm / rm - 1.5) > 1e-5:
            continue
        a = [x / round(ru) for x in map(mpf, u)]
        b = [x / round(rv) for x in map(mpf, v)]
        n = [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
        area = sqrt(fsum(x * x for x in n)) / 2
        n = [x / sqrt(fsum(y * y for y in n)) for x in n]
        mp.dps = 500
        step = mpf("0.25")
        integral = 0
        for i in range(-200, 201):
            theta = [20 * (a[c] + b[c]) + i * step * n[c] for c in range(3)]
            integral += density(W, theta, mpf(3) / 2) * step
        mp.dps = 60
        parts.append(float(mpf(4) / 3 * area * integral))
        print("face", u, v, parts[-1], flush=True)
    out["labels_constant"] = dict(parts=parts, constant=sum(parts), expected=1 / 9)
    ok &= len(parts) == 2 and abs(sum(parts) * 9 - 1) < 1e-4

    # operator and Ricci grow, scalar curvature stays bounded
    mp.dps = 120
    W = EXAMPLES["bipyramid"]
    values = [quantities(W, [t + mpf("0.3"), mpf("-0.2"), t + mpf("0.4")]) for t in (20, 30)]
    growth = [float(log(values[1][i] / values[0][i]) / 10) for i in (1, 2, 3)]
    out["separation"] = dict(log_slopes_operator_ricci_scalar=growth, scalar=[float(v[3]) for v in values])
    ok &= abs(growth[0] - 1) < 1e-3 and abs(growth[1] - 1) < 1e-3 and abs(growth[2]) < 1e-3
    print("separation", growth, flush=True)

    out["status"] = "PASS" if ok else "FAIL"
    json.dump(out, open("crosscheck_mics_i_v003.json", "w"), indent=1)
    print(out["status"])
