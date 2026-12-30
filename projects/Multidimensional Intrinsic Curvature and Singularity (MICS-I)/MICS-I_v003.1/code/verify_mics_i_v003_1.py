"""Checks of the statements of MICS-I version 003.  Run:  python3 verify_mics_i_v003.py

Exact items use rational arithmetic; numerical items use double precision in the greedy frame or
60-digit arithmetic for the comparison with the definitions.  Random seeds are fixed.
"""
import itertools, json, random, sys, time
from fractions import Fraction as F
from math import gcd, log, pi, sqrt
from multiprocessing import Pool
import numpy as np
from mpmath import mp, mpf
from mics2_core import Config, rank, det
from labels import points
from numeric import coordinates, norm_in
from tail import Tail, dot

RESULTS = {}
LABELS = [1, 2, 3, 4, 5, 8, 9, 15, 24, 80]
PLANAR4 = [[0, 1], [1, 0], [2, 1], [0, 2]]
RANK3K3 = [[0, 2, 2], [1, 0, 1], [1, 2, 2], [1, 2, 0], [2, 2, 1]]
FLATSQUARE = [[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0], [0, 0, 1]]
BIPYRAMID = [[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1]]


def report(name, ok, **info):
    RESULTS[name] = dict(status="PASS" if ok else "FAIL", **info)
    print(f"{name:32s} {'PASS' if ok else 'FAIL'}  {info}", flush=True)


def labelled(S, primes=(2, 3, 5)):
    return [[int(x) for x in w] for w in points(S, primes)]


def random_points(rng, r, m, lo, hi):
    while True:
        W = []
        while len(W) < m:
            w = [rng.randint(lo, hi) for _ in range(r)]
            if w not in W:
                W.append(w)
        if rank([[1] + w for w in W]) == r + 1:
            return W


def determinant_bound(W):
    """largest |det| of r point differences, measured in the lattice which the differences generate."""
    r = len(W[0])
    D = {tuple(int(a - b) for a, b in zip(x, y)) for x in W for y in W if x != y}
    D = [d for d in D if d > tuple(-v for v in d)]
    biggest, index = 0, 0
    for S in itertools.combinations(D, r):
        v = abs(int(det([list(s) for s in S])))
        biggest = max(biggest, v)
        index = gcd(index, v)
    return F(biggest, index)


# ---- 1. formulas for the three curvature quantities ------------------------------------
def formulas():
    mp.dps = 60
    rng = random.Random(3)
    worst = 0.0
    cases = [(2, 4), (2, 6), (3, 5), (3, 6), (4, 7)]
    for r, m in cases:
        W = random_points(rng, r, m, 0, 3)
        k = [rng.randint(1, 5) for _ in range(m)]
        th = [rng.uniform(-3, 3) for _ in range(r)]
        p, g, Q, pairs = coordinates(W, [mpf(x) for x in k], [mpf(x) for x in th])
        gi = g ** -1
        idx = {pr: i for i, pr in enumerate(pairs)}

        def comp(a, b, c, d):
            if a == b or c == d:
                return 0
            s = 1
            if a > b:
                a, b, s = b, a, -s
            if c > d:
                c, d, s = d, c, -s
            return s * Q[idx[(a, b)], idx[(c, d)]]

        Ric = mp.matrix(r, r)
        for b in range(r):
            for y in range(r):
                Ric[b, y] = mp.fsum(gi[a, x] * comp(a, b, x, y) for a in range(r) for x in range(r))
        Li = mp.cholesky(g) ** -1
        A = Li * Ric * Li.T
        ev = mp.eigsy((A + A.T) / 2, eigvals_only=True)
        ref = dict(operator=norm_in(g, Q, pairs), ricci=max(abs(e) for e in ev), scalar=abs(sum(ev)))
        for quantity, value in ref.items():
            lm, lf = Tail(W, k, quantity).evaluate(np.array([th]))
            worst = max(worst, abs(np.exp(lf[0]) / float(value) - 1),
                        abs(np.exp(lm[0]) / float(mp.sqrt(mp.det(g))) - 1))
    report("curvature_formulas", worst < 1e-11, configurations=len(cases), max_relative_error=float(worst))


# ---- 2. tail constants -----------------------------------------------------------------
def constants():
    cases = [("flat_square_pyramid", FLATSQUARE, F(3, 2), 1, pi ** 2 / 12),
             ("four_points_planar", PLANAR4, F(3, 2), 2, 2 / (81 * sqrt(3))),
             ("labels_1_2_3_4_9", labelled([1, 2, 3, 4, 9]), F(3, 2), 2, 1 / 9),
             ("five_points_rank_three", RANK3K3, F(3, 2), 3, 1 / (81 * sqrt(3)))]
    out, ok = {}, True
    for name, W, q0, k0, C0 in cases:
        t = Tail(W)
        q, k, faces = t.critical()
        C, _ = t.constant(q, k, faces, n_angle=360)
        out[name] = dict(q=str(q), k=k, constant=C, closed_form=C0, k_exact_rank=t.critical_dimension_exact())
        ok &= q == q0 and k == k0 and abs(C / C0 - 1) < 1e-9 and q == t.c.exponents()[0]
        ok &= out[name]["k_exact_rank"] == k0
        if name == "flat_square_pyramid":                      # the intermediate quantities, not only the product
            part = faces and t.constant(q, k, faces, n_angle=360)[1][0]
            out[name]["transverse_integral"] = part["integral"]
            out[name]["critical_volume"] = part["volume"]
            ok &= abs(part["integral"] / (pi ** 2 / 8) - 1) < 1e-8 and abs(part["volume"] - 1) < 1e-12
    report("tail_constants", bool(ok), cases=out)


# ---- 3. the tail law by direct sampling of the volume ----------------------------------
def sampling():
    out, ok = {}, True
    for name, W in (("four_points_planar", PLANAR4), ("labels_1_2_3_4_9", labelled([1, 2, 3, 4, 9]))):
        t = Tail(W)
        q, k, faces = t.critical()
        C, _ = t.constant(q, k, faces)
        L = np.array([8.0, 12, 16, 20])
        vol, se = t.sample_volume(np.exp(L), 6000000, seed=1)
        y, e = vol * np.exp(float(q) * L), se * np.exp(float(q) * L)
        slope = np.polyfit(L, y, 1, w=1 / e)[0]
        out[name] = dict(logT=L.tolist(), scaled_volume=y.tolist(), standard_error=e.tolist(),
                         fitted_slope=float(slope), constant=C)
        ok &= abs(slope / C - 1) < 0.08
    t = Tail(RANK3K3)
    q, k, faces = t.critical()
    C, _ = t.constant(q, k, faces)
    L = np.array([8.0, 14, 20, 26])
    vol, se = t.sample_volume(np.exp(L), 8000000, seed=2)
    y, e = vol * np.exp(float(q) * L), se * np.exp(float(q) * L)
    lead = np.polyfit(L, y, 2, w=1 / e)[0]
    out["five_points_rank_three"] = dict(logT=L.tolist(), scaled_volume=y.tolist(), standard_error=e.tolist(),
                                         fitted_quadratic_coefficient=float(lead), constant=C)
    ok &= abs(lead / C - 1) < 0.25
    report("tail_law_sampling", bool(ok), cases=out)


# ---- 4. concentration of the large-curvature set ---------------------------------------
def concentration():
    t = Tail(PLANAR4)
    rng = np.random.default_rng(4)
    q, k, faces = t.critical()
    rows = []
    for L in (20.0, 60.0, 180.0):
        # importance sampling with exponential densities; the tilt approaches 1 as the threshold grows
        tilt = 1 - 1.0 / (float(q) * L)
        points_, weights = [], []
        for cell, gens in t.simplices():
            E = np.array(gens, float)
            rate = E @ np.array(cell["V"], float) - tilt * float(q) * (E @ np.array(cell["rho"], float))
            mass = abs(np.linalg.det(E)) / np.prod(rate)
            s = rng.exponential(1.0, (1000000, len(rate))) / rate
            theta = s @ E
            lm, lf = t.evaluate(theta)
            hit = lf > L
            points_.append(theta[hit] / L)
            # common factor exp(q L) keeps the weights in range
            weights.append(np.exp(lm[hit] + s[hit] @ rate + float(q) * L) * mass)
        P, w = np.concatenate(points_), np.concatenate(weights)
        w = w / w.sum()
        ratio = P[:, 1] / P[:, 0]
        rows.append(dict(logT=L, hits=int(len(w)), mean=[float((w * P[:, 0]).sum()), float((w * P[:, 1]).sum())],
                         mass_of_quarters=[float(w[(ratio >= a) & (ratio < a + .25)].sum())
                                           for a in (0, .25, .5, .75)]))
    # limit: uniform on the segment from (1, 0) to (1, 1)
    dist = [abs(r["mean"][0] - 1) + abs(r["mean"][1] - 0.5) for r in rows]
    ok = dist[0] > dist[1] > dist[2] and dist[2] < 0.05 and max(abs(x - .25) for x in rows[-1]["mass_of_quarters"]) < 0.04
    report("concentration", ok, rows=rows)


# ---- 5. distance laws ------------------------------------------------------------------
def boundary_levels(t, theta):
    c = t.c
    W = np.array([[float(x) for x in w] for w in c.W])
    h = theta @ W.T
    d = h.max(1, keepdims=True) - h
    out = np.zeros(len(theta))
    for face in c.facets():
        off = [i for i in range(c.m) if i not in face]
        out = np.maximum(out, d[:, off].min(1))
    return out


def distance():
    t = Tail(PLANAR4)
    q, k, faces = t.critical()
    step = 0.08
    Rs = [44.0, 58.0, 72.0]
    facet_gauge = lambda u: float(boundary_levels(t, np.array([u], float))[0])
    # predicted constant at p = q: (area of the critical face inside delta <= 1) x A B^q.  The gauge delta is
    # only piecewise linear on the face, so the area is the integral of (radius^2 / 2) over the angle
    gens, cell = faces[0]
    a0, a1 = sorted(np.arctan2(u[1], u[0]) for u in gens)
    angle = a0 + (np.arange(20000) + .5) * (a1 - a0) / 20000
    radius = 1 / boundary_levels(t, np.column_stack([np.cos(angle), np.sin(angle)]))
    area = float((radius ** 2).sum() / 2 * (a1 - a0) / 20000)
    AB = float(t.limit_density(gens, cell, np.zeros((1, 2)), float(q))[0])
    predicted = area * AB
    vals = {float(q): [], 2.0: []}
    # the box contains the whole region delta <= max(Rs): delta >= 0.448 on the unit circle, and 72/0.448 < 162
    half = 162.0
    axis = np.arange(-half, half, step) + step / 2
    totals = {(p, R): 0.0 for p in vals for R in Rs}
    for x0 in np.array_split(axis, 200):
        X, Y = np.meshgrid(x0, axis, indexing="ij")
        theta = np.column_stack([X.ravel(), Y.ravel()])
        dlt = boundary_levels(t, theta)
        inside = dlt <= Rs[-1]
        theta, dlt = theta[inside], dlt[inside]
        if not len(theta):
            continue
        lm, lf = t.evaluate(theta)
        for p in vals:
            dens = np.exp(lm + p * lf)
            for R in Rs:
                totals[(p, R)] += float(dens[dlt <= R].sum()) * step * step
    I = [totals[(float(q), R)] for R in Rs]
    second = (I[2] - 2 * I[1] + I[0]) / (2 * 14.0 ** 2)
    # exponent for p = 2
    M = max((2 * float(t.c.rho(u)) - float(t.c.V(u))) / facet_gauge(u) for u in t.c.rays())
    slopes = [log(totals[(2.0, Rs[i + 1])] / totals[(2.0, Rs[i])]) / 14.0 for i in range(2)]
    ok = abs(second / predicted - 1) < 0.02 and abs(slopes[-1] - M) < 0.03 * max(M, 1e-9) + 0.01
    report("distance_laws", ok, levels=Rs, area=area, integrals_at_q=I, second_difference_coefficient=second,
           predicted_coefficient=predicted, growth_rate_p2=slopes, predicted_rate_p2=M)


# ---- 6. arithmetic height bound --------------------------------------------------------
def alphabet_case(S):
    W = labelled(S)
    if len(S) < len(W[0]) + 2:
        return None
    q = Config(W).exponents()[0]
    if q is None:
        return None
    D = determinant_bound(W)
    return (list(S), len(W[0]), str(q), str(D), str((q - 1) * 2 * D))


def heights():
    subsets = [S for n in range(4, len(LABELS) + 1) for S in itertools.combinations(LABELS, n)]
    with Pool(2) as pool:
        out = [o for o in pool.map(alphabet_case, subsets, chunksize=4) if o]
    least = min(out, key=lambda o: F(o[4]))
    smallest = min(out, key=lambda o: F(o[2]))
    report("height_bound_alphabets", all(F(o[4]) >= 1 for o in out), singular_alphabets=len(out),
           least_value_of_2_delta_times_q_minus_1=dict(alphabet=least[0], q=least[2], delta=least[3], value=least[4]),
           smallest_threshold=dict(alphabet=smallest[0], q=smallest[2], delta=smallest[3]),
           data=[[o[0], o[1], o[2], o[3]] for o in out])


def planar_sharpness():
    exact = True
    for D in range(3, 41):
        W = [[0, 0], [1, 0], [0, 1], [-1, D]]
        exact &= determinant_bound(W) == D and Config(W).exponents()[0] == 1 + F(1, 2 * (D - 1))
    rng = random.Random(7)
    respected, n, attained = True, 0, 0
    for H in (3, 5, 8, 13, 21):
        for _ in range(400):
            W = random_points(rng, 2, rng.choice((4, 4, 5, 6)), 0, H)
            q = Config(W).exponents()[0]
            if q is None:
                continue
            D = determinant_bound(W)
            n += 1
            respected &= (q - 1) * 2 * (D - 1) >= 1
            attained += (q - 1) * 2 * (D - 1) == 1
    report("planar_sharp_bound", exact and respected, family_checked="3..40", random_configurations=n,
           random_cases_with_equality=attained)


def family(r, H):
    E = []
    for i in range(r - 1):
        v = [0] * r
        v[i], v[i + 1] = H, -1
        E.append(v)
    t0 = [H] * r
    tops = [t0] + [[a - b for a, b in zip(t0, v)] for v in E[1:]]
    return tops + [[0] * r, list(E[0]), [1] + [0] * (r - 1)]


def rank_family():
    rows, ok = [], True
    for r, Hs in ((2, (2, 3, 5, 9, 20, 40)), (3, (2, 3, 5, 9, 20, 40)), (4, (2, 3, 5, 9, 20)), (5, (2, 3, 5))):
        for H in Hs:
            W = family(r, H)
            c = Config(W)
            u = tuple(F(H ** i) for i in range(r))
            N = sum(H ** i for i in range(1, r + 1))
            h, top, d, B = c.data(u)
            levels = sorted(d)
            rho, V = c.rho(u), c.V(u)
            ok &= levels == [0] * (r - 1) + [N - 1, N, N] and rho == N - 1 and V == N - F(1, 2)
            row = dict(r=r, H=H, N=N, V=str(V), rho=str(rho), bound_on_q=str(V / rho))
            if len(W) <= 6:
                q = c.exponents()[0]
                D = determinant_bound(W)
                ok &= q <= V / rho and (q - 1) * 2 * D >= 1
                row.update(q=str(q), delta=str(D), delta_over_N=float(D / N))
            rows.append(row)
    report("rank_family", ok, rows=rows)


# ---- 7. scalar and Ricci curvature -----------------------------------------------------
def separation():
    u = (F(1), F(0), F(1))
    exps = {q: Tail(BIPYRAMID, None, q).exponent(u) for q in ("operator", "ricci", "scalar")}
    z = np.array([0.3, -0.2, 0.4])
    ts = np.array([10.0, 20, 30, 40])
    theta = ts[:, None] * np.array([1.0, 0, 1]) + z
    values = {}
    for q in exps:
        _, lf = Tail(BIPYRAMID, None, q).evaluate(theta)
        values[q] = np.exp(lf).tolist()
    growth = [float(np.log(values[q][-1] / values[q][-2]) / 10) for q in ("operator", "ricci")]
    bounded = abs(values["scalar"][-1] / values["scalar"][-2] - 1) < 1e-4
    ok = exps == dict(operator=1, ricci=1, scalar=0) and bounded and max(abs(g - 1) for g in growth) < 1e-4
    report("scalar_separation", bool(ok), exponents={k: str(v) for k, v in exps.items()}, t=ts.tolist(),
           values=values, q_of_configuration=str(Config(BIPYRAMID).exponents()[0]))


def threshold_case(seed):
    rng = random.Random(seed)
    r, lo, hi, m = [(3, -2, 3, rng.choice((5, 6, 7))), (4, 0, 1, rng.choice((6, 7))), (4, -1, 1, 6),
                    (3, 0, 2, rng.choice((5, 6))), (3, -1, 1, rng.choice((5, 6)))][seed % 5]
    W = random_points(rng, r, m, lo, hi)
    t = Tail(W, None, "scalar")
    c = t.c
    S = t.terms(t.bases[0]).get((0, 0))
    keys = list(S[1]) if S else []
    qo = qs = None
    lower = 0
    for u in c.rays():
        h = [dot(w, u) for w in c.W]
        top = max(h)
        hD = max(sum(h[i] for i in B) for B in t.bases)
        rho, V = c.rho(u), c.V(u)
        rs = max((dot(k, u) for k in keys), default=None)
        rs = None if rs is None else rs + top - 2 * hD
        if rho and rho > 0:
            qo = V / rho if qo is None else min(qo, V / rho)
            lower += rs is None or rs < rho
        if rs and rs > 0:
            qs = V / rs if qs is None else min(qs, V / rs)
    return (qo == qs, qo is not None, lower > 0)


def thresholds():
    with Pool(2) as pool:
        out = pool.map(threshold_case, range(20000, 22000), chunksize=4)
    report("scalar_threshold_search", all(o[0] for o in out), configurations=len(out),
           singular=sum(o[1] for o in out), with_a_direction_of_slower_scalar_growth=sum(o[2] for o in out),
           with_different_thresholds=sum(not o[0] for o in out))


def log_power_case(seed):
    rng = random.Random(seed)
    r, hi = 3, rng.choice((1, 2, 2, 3))
    m = r + 1 + rng.choice((1, 2, 2, 3))
    if (hi + 1) ** r < m:
        hi = 3
    W = random_points(rng, r, m, 0, hi)
    out = []
    for quantity in ("operator", "ricci", "scalar"):
        q, k, _ = Tail(W, None, quantity).critical()
        out.append((None if q is None else str(q), k))
    return out


def log_powers():
    with Pool(2) as pool:
        out = pool.map(log_power_case, range(5000, 5200), chunksize=2)
    counts = {}
    for o in out:
        counts[f"q={'finite' if o[0][0] else 'infinite'}, k={o[0][1]}"] = counts.get(
            f"q={'finite' if o[0][0] else 'infinite'}, k={o[0][1]}", 0) + 1
    different = sum(not o[0] == o[1] == o[2] for o in out)
    report("scalar_ricci_log_powers", different == 0, configurations=len(out),
           with_different_threshold_or_log_power=different, operator_counts=counts)


def pyramid(W):
    return [w + [0] for w in W] + [[0] * len(W[0]) + [1]]


def pyramids():
    """the three rows of the pyramid theorem: (q, k, C) of the pyramid computed from its points"""
    beta = float(mp.beta(mpf(1) / 4, mpf(1) / 2))
    n3 = [[0, 0], [1, 0], [0, 1], [-1, 3]]
    base = Tail(n3)
    Cb = base.constant(*base.critical(), n_angle=360)[0]
    cases = [("below", n3, F(5, 4), 1, Cb * beta),
             ("equal", PLANAR4, F(3, 2), 3, 2 / (81 * sqrt(3)) / 2),
             ("above", [[0, 0], [1, 0], [0, 1], [1, 1]], F(3, 2), 1, pi ** 2 / 12)]
    out, ok = {}, True
    for name, W, q0, k0, C0 in cases:
        t = Tail(pyramid(W))
        q, k, faces = t.critical()
        C, _ = t.constant(q, k, faces, n_angle=360)
        out[name] = dict(q=str(q), k=k, constant=C, predicted=C0)
        ok &= q == q0 and k == k0 and abs(C / C0 - 1) < 1e-5
    iterated, W = [], PLANAR4
    for _ in range(4):
        q, k, _ = Tail(W).critical()
        iterated.append((len(W[0]), str(q), k))
        W = pyramid(W)
    ok &= [i[2] for i in iterated] == [2, 3, 3, 3]
    report("pyramids", bool(ok), cases=out, iterated_over_planar=iterated)


# ---- 8a. metric regularity without algebraic smoothness ----------------------------------
def toric_example():
    W = [[0, 0], [2, 0], [0, 2], [3, 3]]
    c = Config(W)
    rays = [(-1, 0), (0, -1), (-1, -1), (-1, -3), (-3, -1), (-2, -1), (-1, -2)]
    inside = [u for u in rays if all(u[0] * w[0] + u[1] * w[1] <= 0 for w in W)]
    rho = {str(u): str(c.rho(list(u))) for u in inside}
    t = Tail(W)
    q, k, _ = t.critical()
    report("metric_but_not_toric_smooth", all(c.rho(list(u)) < 0 for u in inside) and len(inside) == len(rays),
           rho_on_normal_cone_of_origin=rho, global_threshold=str(q), critical_dimension=k,
           relation_of_chart="z^2 = x^3 y^3 for (s^2, t^2, s^3 t^3)")


# ---- 8. smooth corners -----------------------------------------------------------------
def corners():
    cases = dict(hexagon=[[0, 0], [1, 0], [2, 1], [2, 2], [1, 2], [0, 1], [1, 1]],
                 non_lattice_prism=[[x, y] for x in (0, 1, F(5, 2)) for y in (0, 1)],
                 cut_square=[[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [2, 1], [0, 2], [1, 2]],
                 smooth_simplex_prism=[[a, b, c] for a, b in ((0, 0), (1, 0), (0, 1)) for c in (0, 1, 2)])
    out = {name: Config(W).exponents()[0] for name, W in cases.items()}
    report("smooth_corners", all(v is None for v in out.values()), thresholds={k: str(v) for k, v in out.items()})


if __name__ == "__main__":
    t0 = time.time()
    for step in (formulas, constants, sampling, concentration, distance, heights, planar_sharpness, rank_family,
                 separation, thresholds, log_powers, pyramids, corners, toric_example):
        start = time.time()
        step()
        print(f"   ({time.time() - start:.0f} s)", flush=True)
    json.dump(RESULTS, open("verify_mics_i_v003_1.json", "w"), indent=1, default=float)
    passed = all(r["status"] == "PASS" for r in RESULTS.values())
    print("all pass" if passed else "SOME FAILED", f"{time.time() - t0:.0f} s")
    sys.exit(0 if passed else 1)
