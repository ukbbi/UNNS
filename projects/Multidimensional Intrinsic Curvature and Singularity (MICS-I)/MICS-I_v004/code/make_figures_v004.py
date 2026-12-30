import json, os
from fractions import Fraction as F
from math import log2
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from uns_labels import PRIMES, storm_labels
from planar4 import planar_threshold
plt.rcParams.update({"font.size": 9, "figure.dpi": 150, "axes.spines.top": False, "axes.spines.right": False})
os.makedirs("figures", exist_ok=True)

# --- Figure 1: bounded alphabets
P = json.load(open("parallelograms_final.json"))
fig, axs = plt.subplots(1, 5, figsize=(11, 2.5))
for ax, p in zip(axs, P):
    pts = np.array(p["points"], float); labs = p["labels"]
    # order vertices around centroid
    c = pts.mean(0); o = np.argsort(np.arctan2(pts[:, 1] - c[1], pts[:, 0] - c[0]))
    q = pts[o]; ax.fill(q[:, 0], q[:, 1], alpha=0.15, color="C0"); ax.plot(*np.vstack([q, q[:1]]).T, color="C0", lw=1)
    ax.scatter(pts[:, 0], pts[:, 1], s=14, color="C3", zorder=3)
    for (x, y), n in zip(pts, labs): ax.annotate(str(n), (x, y), textcoords="offset points", xytext=(4, 4), fontsize=8)
    ax.set_aspect("equal"); ax.set_title("{" + ",".join(map(str, labs)) + "}", fontsize=8); ax.margins(0.25)
    ax.set_xticks([]); ax.set_yticks([])
fig.tight_layout(); fig.savefig("figures/fig01_bounded_alphabets.pdf"); plt.close(fig)

# --- Figure 2: rank-two census, threshold against largest label
C = json.load(open("rank2_census_29.json"))
fig, ax = plt.subplots(figsize=(5.2, 3.2))
for r in C:
    ax.scatter(max(r["labels"]), float(F(r["q"])), s=18, color="C0")
for r in C:
    if r["q"] in ("43/38", "7/6"):
        ax.annotate(r["q"], (max(r["labels"]), float(F(r["q"]))), textcoords="offset points", xytext=(3, 3), fontsize=7)
ax.set_xscale("log"); ax.set_xlabel("largest label"); ax.set_ylabel("$q_*$")
ax.set_yticks([1, 7/6, 5/4, 3/2, 2, 5/2]); ax.set_yticklabels(["1", "7/6", "5/4", "3/2", "2", "5/2"])
ax.axhline(1, color="grey", lw=0.5); fig.tight_layout(); fig.savefig("figures/fig02_rank2_census.pdf"); plt.close(fig)

# --- Figure 3: planar threshold over relations of type (2,2); realised relations marked
s = 1.0; g = np.linspace(0.5, 0.995, 300); Pp, Nn = np.meshgrid(g, g); Z = np.full(Pp.shape, np.nan)
for i in range(Pp.shape[0]):
    for j in range(Pp.shape[1]):
        p1, n1 = Pp[i, j], Nn[i, j]
        a = [F(p1).limit_denominator(2000), 1 - F(p1).limit_denominator(2000), -F(n1).limit_denominator(2000), -(1 - F(n1).limit_denominator(2000))]
        q = planar_threshold(a); Z[i, j] = np.nan if q is None else float(q)
fig, ax = plt.subplots(figsize=(5.2, 4.2))
im = ax.imshow(np.minimum(Z, 2.6), origin="lower", extent=(0.5, 0.995, 0.5, 0.995), cmap="viridis", vmin=1, vmax=2.6, aspect="auto", interpolation="nearest")
fig.colorbar(im, ax=ax, label="$q_*$ (capped at 2.6)")
for r in C:
    a = r["relation"]; pos = sorted([x for x in a if x > 0], reverse=True); neg = sorted([-x for x in a if x < 0], reverse=True)
    ss = sum(pos); ax.scatter(pos[0] / ss, neg[0] / ss, s=12, color="red", zorder=3)
ax.scatter([0.5], [0.5], marker="*", s=90, color="white", edgecolor="k", zorder=4)
ax.set_xlabel("$p_1/s$  (larger positive entry)"); ax.set_ylabel("$n_1/s$  (larger negative entry)")
fig.tight_layout(); fig.savefig("figures/fig03_planar_threshold_map.pdf"); plt.close(fig)

# --- Figure 4: rank-three census by (q, k)
R3 = json.load(open("rank3_census_13.json"))
fig, ax = plt.subplots(figsize=(6.4, 3.2))
for k, col, mk in ((1, "C0", "o"), (2, "C1", "s"), (3, "C3", "^")):
    pts = {}
    for r in R3:
        if r["k"] == k: pts[F(r["q"])] = pts.get(F(r["q"]), 0) + 1
    ax.scatter([float(q) for q in pts], list(pts.values()), s=16, color=col, marker=mk, label=f"$k={k}$")
ax.set_yscale("log"); ax.set_xlabel("$q_*$"); ax.set_ylabel("number of alphabets"); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig("figures/fig04_rank3_census.pdf"); plt.close(fig)

# --- Figure 5: q*-1 against the largest label with the height bound
fig, ax = plt.subplots(figsize=(5.6, 3.6))
for rk, col, data in ((2, "C0", C), (3, "C1", R3)):
    xs = [max(r["labels"]) for r in data]; ys = [float(F(r["q"]) - 1) for r in data]
    ax.scatter(xs, ys, s=7, color=col, alpha=0.5, label=f"rank {rk}")
    o = np.argsort(xs); best = 9; rec = []
    for i in o:
        if ys[i] < best: best = ys[i]; rec.append((xs[i], best))
    ax.step(*zip(*rec), where="post", color=col, lw=1.2)
N = np.logspace(0.5, 13, 200)
for rk, col in ((2, "C0"), (3, "C1")):
    ax.plot(N, 0.5 / (rk ** (rk / 2) * (3 * np.log2(N + 1)) ** rk), color=col, ls="--", lw=0.9)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("largest label $N$"); ax.set_ylabel("$q_*-1$"); ax.legend(frameon=False)
fig.tight_layout(); fig.savefig("figures/fig05_optimality.pdf"); plt.close(fig)

# --- Figure 6: counts of labels over the first primes
cnt = []
for k in range(1, 16):
    cnt.append(len(storm_labels(PRIMES[:k])))
fig, ax = plt.subplots(figsize=(4.8, 3.0))
ax.semilogy(PRIMES[:15], cnt, "o-", ms=4); ax.set_xlabel("largest prime allowed"); ax.set_ylabel("number of labels")
fig.tight_layout(); fig.savefig("figures/fig06_label_counts.pdf"); plt.close(fig)
json.dump(cnt, open("label_counts.json", "w"))

# --- Figure 7: spectra of thresholds in rank two and three
fig, ax = plt.subplots(figsize=(6.0, 1.8))
for y, data in ((0, C), (1, R3)):
    v = sorted({float(F(r["q"])) for r in data}); ax.scatter(v, [y] * len(v), s=10)
ax.set_yticks([0, 1]); ax.set_yticklabels(["rank 2", "rank 3"]); ax.set_xlabel("$q_*$")
fig.tight_layout(); fig.savefig("figures/fig07_spectra.pdf"); plt.close(fig)

# --- Figure 8: pyramid ladder
fam = json.load(open("families.json"))
fig, ax = plt.subplots(figsize=(4.6, 2.8))
for name, col, lab in (("A", "C0", "base {1,3,4,9}"), ("B", "C1", "base {1,4,7,49}"), ("P", "C3", "base {4,32,81,450}")):
    rows = [r for r in fam if r["family"] == name]
    ax.plot([r["rank"] for r in rows], [r["k"] for r in rows], "o-", color=col, label=lab, ms=4)
ax.set_xlabel("rank $r$"); ax.set_ylabel("$k$ (all with $q_*=3/2$ for $r\\geq3$)"); ax.set_xticks([2, 3, 4, 5]); ax.set_yticks([0, 1, 2, 3]); ax.legend(frameon=False, fontsize=7)
fig.tight_layout(); fig.savefig("figures/fig08_pyramid_ladders.pdf"); plt.close(fig)
print("figures written")
