"""Figures (needs matplotlib)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Circle
from gaussian import mul, add, conj, UNITS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
TEAL, SLATE, AMBER = "#0d9488", "#64748b", "#d97706"

def name(z):
    a, b = z
    im = "" if b == 0 else ("i" if b == 1 else "−i" if b == -1 else "%di" % b)
    if a == 0:
        return im.replace("-", "−")
    s = str(a) + ("" if not im else ("+" + im if b > 0 else im))
    return s.replace("-", "−")

def arrow(ax, p, q, color=TEAL, rad=0.0, shrink=17):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=12, color=color,
                                 lw=1.3, shrinkA=shrink, shrinkB=shrink,
                                 connectionstyle="arc3,rad=%s" % rad))

def node(ax, p, text, color=TEAL, size=900, fs=11):
    ax.scatter(*p, s=size, color="white", edgecolor=color, linewidth=1.8, zorder=3)
    ax.text(*p, text, ha="center", va="center", fontsize=fs, zorder=4)

def save(fig, f):
    fig.savefig(os.path.join(OUT, f), bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)

def unit_recurrence():
    import math
    fig, ax = plt.subplots(figsize=(6.4, 6.4))
    z, seq = (1, 0), []
    for r in range(4):
        u = [(1, 0), (0, 1), (-1, 0), (0, -1)][r]
        seq += [mul(u, (1, 0)), mul(u, (2, 0)), mul(u, (1, 1))]
    pts = []
    for n in range(12):
        t = math.radians(30 * n)
        pts.append((math.cos(t), math.sin(t)))
    for n in range(12):
        node(ax, pts[n], name(seq[n]), TEAL if n % 3 == 0 else SLATE)
        arrow(ax, pts[n], pts[(n + 1) % 12], rad=0.1)
    ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.25, 1.25); ax.set_aspect("equal"); ax.axis("off")
    ax.set_title("Twelve exact nestings through the four units")
    save(fig, "F1_unit_recurrence.svg")

def common_witnesses():
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
    w = (2, 3)
    e_pos = [(0, 1.1), (1.2, 0), (0, -1.1), (-1.2, 0)]
    for ax, title, centre, outer, inward in (
            (axes[0], "T15: four squares determine w = 2+3i", w,
             [mul(conj(e), mul(add(w, e), add(w, e))) for e in UNITS], False),
            (axes[1], "T16: four states determine w² = −5+12i", mul(w, w),
             [mul(e, (w[0] - e[0], w[1] - e[1])) for e in UNITS], True)):
        for p, v in zip(e_pos, outer):
            node(ax, p, name(v), SLATE, 1900, 10)
            if inward:
                arrow(ax, p, (0, 0), shrink=24)
            else:
                arrow(ax, (0, 0), p, shrink=24)
        node(ax, (0, 0), name(centre), AMBER, 1900, 11)
        ax.set_xlim(-1.65, 1.65); ax.set_ylim(-1.45, 1.45); ax.axis("off"); ax.set_title(title, fontsize=11)
    save(fig, "F2_common_neighbour_theorems.svg")

def access_levels():
    import math
    fig, ax = plt.subplots(figsize=(10, 3.4))
    P = [(0, 1.5), (1, 1.85), (2.35, 1.3), (1.45, .8), (.2, .25), (1.95, -.2)]
    for a, b in [(0,1),(1,2),(0,3),(1,3),(2,5),(3,4),(4,5),(0,4)]:
        ax.plot(*zip(P[a], P[b]), color=TEAL, lw=2)
    ax.scatter(*zip(*P), s=130, color=TEAL, zorder=3)
    Q = [(5 + .85*math.cos(math.radians(60*n)), .85 + .85*math.sin(math.radians(60*n))) for n in range(6)]
    for n in range(6):
        for m in range(n):
            ax.plot(*zip(Q[n], Q[m]), color=SLATE, lw=.8, alpha=.6)
    ax.scatter(*zip(*Q), s=110, color=SLATE, zorder=3)
    node(ax, (8.2, .85), "[1]", AMBER, 2200, 14)
    for x0, x1 in ((2.8, 3.7), (6.4, 7.3)):
        arrow(ax, (x0, .85), (x1, .85), SLATE, shrink=0)
    for x, t, s in ((1.15, "Elementary graph", "symmetry $D_4$"),
                    (5, "Reachability", "all permutations"),
                    (8.2, "Quotient", "one class")):
        ax.text(x, -.75, t, ha="center", fontsize=13)
        ax.text(x, -1.15, s, ha="center", fontsize=10, color=SLATE)
    ax.set_xlim(-.4, 9.2); ax.set_ylim(-1.35, 2.1); ax.axis("off")
    ax.set_title("Three levels of structural access (schematic)")
    save(fig, "F3_access_levels.svg")

def common_reference():
    import math
    fig, ax = plt.subplots(figsize=(7, 5.2))
    names = ["2", "2+i", "i", "−3", "−2+2i", "−1", "−1−i",
             "−2+i", "−i", "3+4i", "1+i", "5−2i"]
    for n, s in enumerate(names):
        t = math.radians(30 * n)
        p = (1.5 * math.cos(t), 1.1 * math.sin(t))
        arrow(ax, p, (0, 0), SLATE, rad=.12, shrink=22)
        arrow(ax, (0, 0), p, TEAL, rad=.12, shrink=22)
        node(ax, p, s, TEAL, 1100)
    node(ax, (0, 0), "1", AMBER, 1500, 16)
    ax.set_xlim(-1.85, 1.85); ax.set_ylim(-1.4, 1.4); ax.axis("off")
    ax.set_title("Mutual accessibility through the state 1\n(arrows are finite histories)", fontsize=11)
    save(fig, "F4_common_reference.svg")

for f in (unit_recurrence, common_witnesses, access_levels, common_reference):
    f()
print("figures written")
