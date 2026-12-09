"""Figure: the two families of 3-cycles (needs matplotlib)."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")
TEAL, SLATE, AMBER = "#0d9488", "#64748b", "#d97706"

def tri(ax, pts, labels, ratios, title):
    for i in range(3):
        j = (i + 1) % 3
        ax.add_patch(FancyArrowPatch(pts[i], pts[j], arrowstyle="-|>", mutation_scale=13, color=TEAL, lw=1.4, shrinkA=22, shrinkB=22))
        mx, my = (pts[i][0] + pts[j][0]) / 2, (pts[i][1] + pts[j][1]) / 2
        cx, cy = sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3
        ax.text(mx + (mx - cx) * .38, my + (my - cy) * .38, ratios[i], ha="center", va="center", fontsize=10, color=SLATE)
    for p, t in zip(pts, labels):
        ax.scatter(*p, s=1500, color="white", edgecolor=AMBER if t == "x" else SLATE, linewidth=1.8, zorder=3)
        ax.text(*p, t, ha="center", va="center", fontsize=11, zorder=4)
    ax.set_title(title, fontsize=11); ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.35, 1.55); ax.axis("off"); ax.set_aspect("equal")

fig, axes = plt.subplots(1, 3, figsize=(12.5, 4.4))
P = [(0, 1.1), (-1.0, -.7), (1.0, -.7)]
tri(axes[0], P, ["x", "2x", "(1+i)x"], ["×2", "×(1+i)/2", "×(1−i)/2"], "Type I")
tri(axes[1], P, ["x", "2x", "(1−i)x"], ["×2", "×(1−i)/2", "×(1+i)/2"], "Type I′")
tri(axes[2], P, ["x", "4x", "−2x"], ["×4", "×(−1/2)", "×(−1/2)"], "Type II")
fig.suptitle("Every directed 3-cycle has this form (T23)")
fig.savefig(os.path.join(OUT, "F5_three_cycles.svg"), bbox_inches="tight", metadata={"Date": None})
print("figure written")
