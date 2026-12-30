"""Figures of MICS-I, version 001 (drawn from the theorem formulas and from exact or checked data)."""
import itertools, json, math, random
from fractions import Fraction as F
import numpy as np, mpmath as mp, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mics_core import *
from exponents import *
plt.rcParams.update({"font.size": 9, "font.family": "serif", "mathtext.fontset": "cm",
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False})
C = ["#1f5c99", "#c8641e", "#3a7d44", "#8b2f5c", "#555555"]
def save(fig, name): fig.tight_layout(); fig.savefig(f"../figures/{name}.pdf"); plt.close(fig)

# 1 convexity of the integer displacement points
fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.6))
U = np.linspace(0.05, 1.75, 300)
for x, c in zip((1, 2, 4, 9), C):
    ax[0].plot(U, x*U**2 - (x+1)*U + 1, color=c, label=f"$x={x}$")
ax[0].axhline(0, color="k", lw=.6); ax[0].axvspan(1, 1.75, color="0.92"); ax[0].set_ylim(-1.6, 3)
ax[0].set_xlabel("$U$"); ax[0].set_ylabel("$xU^2-(x+1)U+1$"); ax[0].legend(fontsize=8)
pts = {N: displacement(N, (2, 3)) for N in (1, 2, 3, 8)}
order = [1, 2, 8, 3]
cen = np.mean([pts[N] for N in order], 0)
order.sort(key=lambda N: math.atan2(pts[N][1]-cen[1], pts[N][0]-cen[0]))
P = np.array([pts[N] for N in order+[order[0]]])
ax[1].fill(P[:, 0], P[:, 1], color=C[0], alpha=.12); ax[1].plot(P[:, 0], P[:, 1], color=C[0], marker="o")
for N in (1, 2, 3, 8): ax[1].annotate(f"$N={N}$", pts[N], textcoords="offset points", xytext=(6, 3))
ax[1].set_xlabel("exponent of $2$ in $r_N$"); ax[1].set_ylabel("exponent of $3$")
ax[1].set_xlim(-4, 6); ax[1].set_ylim(-2, 5)
save(fig, "fig1_convex_position")

def ray_of(W, d):
    r = len(W[0]); top = 0
    base = min(range(len(W)), key=lambda i: d[i])
    idx = []
    for i in range(len(W)):
        if i != base and affine_rank(W, [base] + idx + [i]) == len(idx)+1: idx.append(i)
        if len(idx) == r: break
    rows = [[W[i][k]-W[base][k] for k in range(r)] for i in idx]
    u = [x[0] for x in solve(rows, [[-(d[i]-d[base])] for i in idx])]
    h = [sum(u[k]*w[k] for k in range(r)) for w in W]
    assert [max(h)-x for x in h] == list(d)
    return u

def growth_profile(s):
    best = None
    for d in profiles(s.a):
        rho, V, ds = evaluate(s, d)
        if rho and rho > 0:
            g = F(2)*rho/ds
            if best is None or g > best[0]: best = (g, d)
    return best

# 2 curvature norm against the distance to the boundary
mp.mp.dps = 120
fig, ax = plt.subplots(figsize=(5.6, 3.4))
for T, c, mk in zip(((3,4,5,6,7,8), (1,4,5,6,7,8), (1,5,7,9,20,125), (1,2,5,7,8,35)), C, "osD^"):
    W = lattice_coordinates([displacement(N, (2,3,5,7)) for N in T]); s = RankOne(W)
    G, d = growth_profile(s); u = ray_of(W, d); fac = s.facets
    xs, ys = [], []
    for target in np.linspace(1.0, 6.0, 11):
        dmin = max(min(d[j] for j in range(len(W)) if j not in Gf) for Gf in fac)
        t = mp.mpf(2*target*math.log(10)/dmin)
        p = law(W, [1]*len(W), [t*mp.mpf(x.numerator)/x.denominator for x in u])
        R, pairs, _ = curvature_operator(W, p)
        dist = mp.sqrt(min(mp.fsum(p[j] for j in range(len(W)) if j not in Gf) for Gf in fac))
        xs.append(float(-mp.log10(dist))); ys.append(float(mp.log10(opnorm(R-mp.eye(len(pairs))/4))))
    lab = "$\\{" + ",".join(map(str, T)) + "\\}$:  $\\Gamma_*=" + str(G) + "$"
    ax.plot(xs, ys, mk, color=c, ms=4, label=lab)
    ax.plot(xs, ys[-1] + float(G)*(np.array(xs)-xs[-1]), color=c, lw=.8)
ax.set_xlabel(r"$\log_{10}(1/d_\partial)$"); ax.set_ylabel(r"$\log_{10}\|\mathcal{R}-\frac{1}{4}\|$")
ax.legend(fontsize=8)
save(fig, "fig2_growth_rays")

# 3 exact growth exponent against the closed formula
fig, ax = plt.subplots(figsize=(4.2, 3.3))
random.seed(31)
for r, n, c, mk in ((3, 400, C[0], "o"), (4, 250, C[1], "s"), (5, 60, C[2], "^")):
    X, Y, cnt = [], [], 0
    while cnt < n:
        W = list({tuple(random.randint(-3, 3) for _ in range(r)) for _ in range(r+2)})
        if len(W) < r+2 or affine_rank(W, list(range(r+2))) < r: continue
        s = RankOne(W); a = [int(x) for x in s.a]
        if not all(a): continue
        cnt += 1; X.append(float(gamma_formula(a))); Y.append(float(s.exponents()[1]))
    ax.plot(X, Y, mk, color=c, ms=3.5, alpha=.55, label=f"rank {r} ({n} circuits)")
ax.plot([1.8, 60], [1.8, 60], color="k", lw=.6); ax.set_xscale("log"); ax.set_yscale("log")
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
for axis in (ax.xaxis, ax.yaxis):
    axis.set_major_locator(FixedLocator([2, 4, 8, 16, 32])); axis.set_minor_locator(NullLocator())
    axis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
ax.set_xlabel(r"$2\max(1,S/\tau)$"); ax.set_ylabel(r"$\Gamma_*$ from the ray enumeration"); ax.legend(fontsize=8)
save(fig, "fig3_growth_formula")

# 4 the uniform bound
mp.mp.dps = 120; random.seed(11)
def rand_W(r, m, R=3):
    while True:
        W = list({tuple(random.randint(-R, R) for _ in range(r)) for _ in range(m)})
        if len(W) == m and affine_rank(W, list(range(m))) == r: return W
fig, ax = plt.subplots(figsize=(5.2, 2.9)); Ts = [1, 2, 3, 5, 8, 12, 18, 25, 35]
for (r, m), c in zip(((2,7), (3,6), (3,8), (4,7)), C):
    cfg = [(rand_W(r, m), [random.randint(1, 9) for _ in range(m)]) for _ in range(8)]
    dirs = [[[random.gauss(0, 1) for _ in range(r)] for _ in range(14)] for _ in cfg]
    out = []
    for T in Ts:
        worst = mp.mpf(0)
        for (W, k), ds in zip(cfg, dirs):
            for d in ds:
                nd = sum(x*x for x in d)**.5
                p = law(W, k, [mp.mpf(T*x/nd) for x in d]); R, pairs, _ = curvature_operator(W, p)
                worst = max(worst, opnorm(R-mp.eye(len(pairs))/4)*levels(W, p)[1][r-1])
        out.append(float(worst))
    ax.semilogy(Ts, out, "o-", color=c, ms=3, label=f"rank {r}, {m} labels")
ax.set_xlabel(r"$|\theta|$"); ax.set_ylabel(r"$\max\,\|\mathcal{R}-\frac{1}{4}\|\,\lambda_{r-1}$")
ax.legend(fontsize=8, ncol=2); ax.set_ylim(1e-2, 60)
save(fig, "fig4_uniform_bound")

# 5 extremal two-level profiles
fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.4))
for axx, labels, d, rel, ttl in (
        (ax[0], (3,4,5,6,7,8), (2,5,0,5,5,2), (17,-9,-18,-1,-2,13), r"growth: $\Gamma_*=5$"),
        (ax[1], (1,5,7,9,20,125), None, (1,1,-2,1,-2,1), r"threshold: $q_*=7/4$")):
    if d is None:
        W = lattice_coordinates([displacement(N, (2,3,5,7)) for N in labels]); s = RankOne(W)
        best = None
        for dd in profiles(s.a):
            rho, V, _ = evaluate(s, dd)
            if rho and rho > 0 and (best is None or V/rho < best[0]): best = (V/rho, dd)
        d = best[1]; rel = [int(x) for x in s.a]
    x = range(len(labels))
    axx.bar(x, [v if v else 0.04 for v in d], color=[C[0] if a > 0 else C[1] for a in rel])
    for i, a in enumerate(rel): axx.text(i, max(d[i], 0)+.12, f"${a:+d}$", ha="center", fontsize=8)
    axx.set_xticks(list(x)); axx.set_xticklabels(labels); axx.set_ylim(0, max(d)*1.22)
    axx.set_xlabel("label"); axx.set_ylabel("level $d_i$"); axx.set_title(ttl, fontsize=9)
save(fig, "fig5_profiles")

# 6 largest thresholds by rank
res = json.load(open("verify_mics_i_v001_1.json"))
fig, ax = plt.subplots(figsize=(5.4, 3.0))
rs = np.arange(3, 8)
points = {}
for row in res["V07_threshold_bounds"]["tables"]:
    for sig, v in row["largest"].items(): points.setdefault((row["labels"]-2, v), []).append(sig)
for (r, v), sigs in points.items():
    inner = any(s.startswith("(1,") for s in sigs); v = float(F(v))
    ax.plot(r, v, "D" if inner else "o", color=C[2] if inner else (C[1] if v > 1.5 else C[0]), ms=5)
    ax.annotate(" ".join(sigs), (r, v), textcoords="offset points", xytext=(6, -3), fontsize=7)
ax.axhline(1.5, color=C[0], lw=.8); ax.axhline(1.75, color=C[1], lw=.8, ls="--"); ax.axhline(1, color="k", lw=.6)
ax.plot(rs, 1+1.5/(rs+1), color=C[2], lw=.8, label=r"$1+\frac{3}{2(r+1)}$ (interior circuits)")
ax.set_xticks(rs); ax.set_xlim(2.6, 7.8); ax.set_ylim(.97, 1.85)
ax.set_xlabel("rank $r$"); ax.set_ylabel(r"largest $q_*$ found"); ax.legend(fontsize=8, loc="center right")
save(fig, "fig6_threshold_by_rank")

# 7 thresholds of integer circuits
def circuits(S, size, limit=None, seed=0):
    labs = [N for N in range(1, 20001) if all(p in S for p in factor(N*(N+1)))]
    D = {N: displacement(N, S) for N in labs}; out = []
    combos = list(itertools.combinations(labs, size))
    if limit: random.Random(seed).shuffle(combos)
    for T in combos:
        W = [tuple(D[N]) for N in T]
        base = [[x-y for x, y in zip(w, W[0])] for w in W[1:]]
        if rank(base) != size-2: continue
        cols = []
        for k in range(len(S)):
            if rank([[row[j] for j in cols+[k]] for row in base]) == len(cols)+1: cols.append(k)
        a = [int(x) for x in relations([tuple(w[k] for k in cols) for w in W])[0]]
        if not all(a): continue
        g = math.gcd(*a); out.append([x//g for x in a])
        if limit and len(out) >= limit: break
    return out
five = circuits((2,3,5,7), 5); six = circuits((2,3,5,7), 6, limit=3000, seed=4)
cache = {}
def q(a):
    k = tuple(sorted(a))
    if k not in cache: cache[k] = float(q_from_relation(list(k)))
    return cache[k]
fig, ax = plt.subplots(1, 2, figsize=(6.3, 2.5), sharex=True)
for axx, data, ttl in ((ax[0], five, f"five labels, rank 3 ({len(five)})"), (ax[1], six, f"six labels, rank 4 ({len(six)} sampled)")):
    v = [q(a) for a in data]; axx.hist(v, bins=np.linspace(1, 1.8, 41), color=C[0])
    for xx, ls in ((1.5, "-"), (1.75, "--")): axx.axvline(xx, color=C[1], lw=.9, ls=ls)
    axx.set_yscale("log"); axx.set_xlabel("$q_*$"); axx.set_title(ttl, fontsize=9)
ax[0].set_ylabel("circuits")
save(fig, "fig7_integer_thresholds")

# 8 the closed form of the rank-three family
fig, ax = plt.subplots(figsize=(4.8, 2.9))
L = np.linspace(2, 30, 200)
for N, c in zip((4, 6, 9), C):
    s = np.exp(-L); y = s**(N/3)
    K = .25 + (1+3*y+s)/(4*y*(3+(N-3)**2*y+N**2*y/s))
    ax.semilogy(L, K, color=c, label=f"$N={N}$")
    ax.semilogy(L, np.exp(N*L/3)/12, color=c, lw=.7, ls=":")
ax.set_xlabel(r"$\log(1/s)$"); ax.set_ylabel("$K(s)$"); ax.legend(fontsize=8)
save(fig, "fig8_closed_form")
print("figures written")
