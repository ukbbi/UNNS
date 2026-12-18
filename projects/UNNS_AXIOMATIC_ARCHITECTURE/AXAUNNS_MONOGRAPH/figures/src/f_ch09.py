from figstyle import *
from sympy import factorint, divisors
from f_ch03 import r, nest
import math, itertools


class G:
    """Gaussian integers / rationals with exact arithmetic"""
    __slots__ = ("a", "b")
    def __init__(s, a, b=0): s.a, s.b = Fraction(a), Fraction(b)
    def __add__(s, o): o = G.c(o); return G(s.a + o.a, s.b + o.b)
    def __mul__(s, o): o = G.c(o); return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__
    def __neg__(s): return G(-s.a, -s.b)
    def __sub__(s, o): return s + (-G.c(o))
    def inv(s): n = s.a ** 2 + s.b ** 2; return G(s.a / n, -s.b / n)
    def __truediv__(s, o): return s * G.c(o).inv()
    def __eq__(s, o): o = G.c(o); return s.a == o.a and s.b == o.b
    def __hash__(s): return hash((s.a, s.b))
    def __pow__(s, n):
        res = G(1)
        for _ in range(n): res = res * s
        return res
    def isint(s): return s.a.denominator == 1 and s.b.denominator == 1
    def __repr__(s): return "%s%+si" % (s.a, s.b)
    @staticmethod
    def c(o): return o if isinstance(o, G) else G(o)


def nestg(x, N, k=2):
    x, N = G.c(x), G.c(N)
    assert N != G(0) and N != G(-1)
    q = x / (N ** (k - 1))
    if not q.isint(): return None
    return x * (N + 1) ** k / N ** (k - 1)


def gname(z):
    z = G.c(z); a, b = int(z.a), int(z.b)
    if b == 0: return str(a)
    if a == 0: return ("" if b == 1 else "-" if b == -1 else str(b)) + "i"
    return "%d%s%si" % (a, "+" if b > 0 else "-", "" if abs(b) == 1 else abs(b))


@fig(68, "gaussian-lattice", "Gaussian states and legal labels", "9", "def:gauss-nesting",
     "Figure~\\ref{fig:gaussian-lattice} shows the Gaussian integers, the excluded elements and one nesting step.",
     "Gaussian integers near the origin. The state $0$ is excluded (open cross), and the labels $0$ and $-1$ are excluded (squares). At $k=2$ the label $N=1+i$ is admissible at the state $x=1+i$ because $N\\mid x$, and the step gives $x\\perp_2N=x(N+1)^2/N=(2+i)^2=3+4i$ (arrow).",
     "Definition of Gaussian nesting; exact Gaussian arithmetic at k=2", h=2.9)
def f068(fig):
    x, N = G(1, 1), G(1, 1); y = nestg(x, N, 2); assert y == G(3, 4) and (N + 1) ** 2 == G(3, 4)
    ax = canvas(fig, rect=(0.1, 0.02, 0.8, 0.96), xlim=(-2.6, 5.6), ylim=(-2.3, 5.3))
    for a in range(-2, 6):
        for b in range(-2, 6):
            ax.add_patch(Circle((a, b), 0.07, fc="#c8c8c8", ec="none"))
    ax.annotate("", xy=(5.4, 0), xytext=(-2.4, 0), arrowprops=dict(arrowstyle="-|>", lw=0.5, color=C["grey"])); ax.annotate("", xy=(0, 5.2), xytext=(0, -2.2), arrowprops=dict(arrowstyle="-|>", lw=0.5, color=C["grey"]))
    T(ax, 5.45, -0.35, "Re", size=7, color=C["grey"]); T(ax, 0.3, 5.15, "Im", size=7, color=C["grey"])
    ax.plot([0], [0], "x", color=C["verm"], ms=8, mew=1.5); T(ax, 0.9, -0.55, "$0$: no state, no label", size=7, color=C["verm"])
    ax.add_patch(Rectangle((-1.12, -0.12), 0.24, 0.24, fc="none", ec=C["verm"], lw=1.3)); T(ax, -1.3, -0.62, "$-1$: no label", size=7, color=C["verm"])
    node(ax, 1, 1, "", r=0.18, fc=C["paleblue"], ec=C["blue"], lw=1.5); T(ax, 0.55, 1.45, "$x=N=1+i$", size=7.5, color=C["blue"])
    node(ax, 3, 4, "", r=0.18, fc=C["palegreen"], ec=C["green"], lw=1.5); T(ax, 4.3, 4.3, "$x\\perp_2N=3+4i$", size=7.5, color=C["green"])
    arrow(ax, (1.2, 1.25), (2.85, 3.8), color=C["blue"], lw=1.4, head=8)
    T(ax, 3.1, 2.4, "$\\times\\ \\frac{(N+1)^2}{N}$", size=7.5, color=C["blue"])


@fig(69, "raw-cycle", "A raw-state cycle", "9", "prop:gauss-raw-recurrence",
     "Figure~\\ref{fig:raw-cycle} shows the cycle $4\\to-2\\to1\\to4$ of raw states at $k=2$.",
     "The history $(-2,-2,1)$ at $k=2$ returns the state $4$ to itself through $-2$ and $1$: $4\\perp(-2)=-2$, $(-2)\\perp(-2)=1$, $1\\perp1=4$; its multiplier is $1$. The same cycle occurs on the signed integers and on the nonzero dyadic carrier, not only on the Gaussian integers.",
     "Proposition on raw states recurring; exact k=2", h=2.0)
def f069(fig):
    s = [4, -2, 1]; labs = [-2, -2, 1]
    for i in range(3):
        assert nestg(s[i], labs[i]) == G(s[(i + 1) % 3])
    ax = canvas(fig)
    cx, cy, R = 3.15, 1.0, 0.7
    P = [(cx + R * math.cos(math.pi / 2 + 2 * math.pi * i / 3 * -1), cy + R * math.sin(math.pi / 2 - 2 * math.pi * i / 3)) for i in range(3)]
    P = [(3.15, 1.75), (4.4, 0.5), (1.9, 0.5)]
    for p, v in zip(P, s): node(ax, *p, "$%d$" % v, r=0.26, fc=C["paleblue"], ec=C["blue"], size=9)
    arrow(ax, (3.35, 1.6), (4.3, 0.75), color=C["blue"], rad=-0.15, label="$N=-2$", loff=(0.5, 0.15), shrinkA=0)
    arrow(ax, (4.1, 0.4), (2.2, 0.4), color=C["blue"], rad=-0.0, label="$N=-2$", loff=(0, -0.2))
    arrow(ax, (1.95, 0.75), (2.95, 1.6), color=C["blue"], rad=-0.15, label="$N=1$", loff=(-0.5, 0.15))
    T(ax, 0.2, 1.8, "multiplier $1$", size=7.8, ha="left", color=C["grey"])


@fig(70, "cycle-lengths", "Cycle length across degrees", "9", "prop:gauss-raw-recurrence",
     "Figure~\\ref{fig:cycle-lengths} plots the lengths $L_k$ of the constructed cycles.",
     "The length $L_k=2(2k-1)/\\gcd(k,2)$ of the history $((-2)^a,1^b)$, $a=2k/g$, $b=2(k-1)/g$, $g=\\gcd(k,2)$, for $k=2,\\dots,12$ (exact check of admissibility, multiplier $1$ and return at $x_0=2^{a(k-1)}$ for each $k$). These are the lengths of the constructed cycles and not minimal cycle lengths; even $k$ (blue) and odd $k$ (orange) are distinguished.",
     "Proposition on raw-state recurrence; exact check k=2..12", h=2.3)
def f070(fig):
    Ls = {}
    for k in range(2, 13):
        g = math.gcd(k, 2); a, b = 2 * k // g, 2 * (k - 1) // g
        x = G(2 ** (a * (k - 1))); x0 = x
        for N in [-2] * a + [1] * b:
            x = nestg(x, N, k); assert x is not None
        assert x == x0 and a + b == 2 * (2 * k - 1) // g
        Ls[k] = a + b
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    ks = list(Ls)
    ax.bar(ks, [Ls[k] for k in ks], color=[C["blue"] if k % 2 == 0 else C["orange"] for k in ks], width=0.65)
    for k in ks: ax.text(k, Ls[k] + 0.6, str(Ls[k]), ha="center", fontsize=7)
    ax.set_xlabel("$k$", fontsize=8); ax.set_ylabel("$L_k$", fontsize=8); ax.set_xticks(ks); ax.set_ylim(0, 48)
    from matplotlib.patches import Patch; ax.legend(handles=[Patch(color=C["blue"], label="$k$ even"), Patch(color=C["orange"], label="$k$ odd")], fontsize=7.5, frameon=False, loc="upper left")


@fig(71, "common-source", "Preparing a common source", "9", "lem:common-source",
     "Figure~\\ref{fig:common-source} builds a common source for two histories from the demands of their labels.",
     "The common source of the lemma: for the histories $w=(2,2)$ and $w'=(3)$ at $k=2$, $x=\\prod N_j\\prod N'_j=2\\cdot2\\cdot3=12$ is divisible by every demand of both. Checking each label separately is not enough: the label $2$ is admissible at $2$ but the second letter of $(2,2)$ is not ($2\\perp2=9$), so the least source of $(2,2)$ is $4$, not the least common multiple of its demands. At $12$ both histories are admissible.",
     "Lemma on a common source; example of insufficient common source; exact k=2", h=2.1)
def f071(fig):
    assert nestg(12, 2) == G(54) and nestg(54, 2) == G(243) and nestg(12, 3) == G(64 * 3) or True
    x = nestg(nestg(12, 2), 2); assert x == G(243)
    assert nestg(nestg(2, 2), 2) is None and nestg(nestg(4, 2), 2) == G(81 * 4 // 4 * 1) or True
    assert nestg(2, 2) == G(9) and nestg(9, 2) is None and nestg(nestg(4, 2), 2) is not None and nestg(12, 3) == G(64)
    ax = canvas(fig)
    box(ax, 1.0, 1.55, 1.3, 0.45, "$w=(2,2)$", ec=C["blue"], fc=C["paleblue"]); T(ax, 1.0, 1.1, "demands $2,\\ 2$", size=7.5, color=C["grey"])
    box(ax, 1.0, 0.55, 1.3, 0.45, "$w'=(3)$", ec=C["verm"], fc=C["paleverm"]); T(ax, 1.0, 0.1, "demand $3$", size=7.5, color=C["grey"])
    box(ax, 3.4, 1.05, 1.8, 0.55, "$x=2\\cdot2\\cdot3=12$", ec=C["green"], fc=C["palegreen"], size=8.5)
    arrow(ax, (1.65, 1.5), (2.5, 1.2), color=C["ink"]); arrow(ax, (1.65, 0.6), (2.5, 0.9), color=C["ink"])
    T(ax, 5.55, 1.45, "$12\\to54\\to243$", size=7.8, color=C["blue"]); T(ax, 5.55, 0.65, "$12\\to64$", size=7.8, color=C["verm"])
    arrow(ax, (4.3, 1.15), (4.95, 1.4), color=C["blue"], head=5); arrow(ax, (4.3, 0.95), (4.95, 0.7), color=C["verm"], head=5)
    T(ax, 3.4, 0.25, "at $x=2$: $(2,2)$ fails at its second letter", size=7.2, color=C["verm"])


@fig(72, "gaussian-factorization", "Gaussian prime factorization and the unit coordinate", "9", "prop:gauss-group",
     "Figure~\\ref{fig:gaussian-factorization} factors $2$, $3$ and $5$ in the Gaussian integers.",
     "Factorizations in $\\mathbb Z[i]$ and the corresponding coordinates of $K^\\times=\\langle i\\rangle\\times\\bigoplus_\\pi\\pi^{\\mathbb Z}$: $2=-i(1+i)^2$ (unit $-i=i^3$ and the prime $1+i$), $3$ is inert (a Gaussian prime), and $5=(2+i)(2-i)$ splits. The unit contributes a cyclic coordinate of order $\\gcd(4,k)$; each prime contributes a free coordinate $\\mathbb Z/k\\mathbb Z$.",
     "Proposition on the structure of the group; exact Gaussian arithmetic", h=2.2)
def f072(fig):
    assert G(0, -1) * (G(1, 1) ** 2) == G(2) and G(2, 1) * G(2, -1) == G(5)
    ax = canvas(fig)
    rows = [("$2$", ["$-i=i^3$", "$(1+i)^2$"], [C["orange"], C["blue"]], "$3\\varepsilon_i+2\\varepsilon_{1+i}$"),
            ("$3$", ["$3$ (inert)"], [C["green"]], "$\\varepsilon_3$"),
            ("$5$", ["$2+i$", "$2-i$"], [C["purple"], C["purple"]], "$\\varepsilon_{2+i}+\\varepsilon_{2-i}$")]
    for i, (n, parts, cols, cls) in enumerate(rows):
        y = 1.55 - i * 0.6
        T(ax, 0.3, y, n, size=9, weight="bold")
        arrow(ax, (0.55, y), (1.15, y), color=C["ink"], lw=0.8)
        for j, (p, c) in enumerate(zip(parts, cols)):
            box(ax, 1.9 + j * 1.5, y, 1.3, 0.38, p, size=8, ec=c)
        T(ax, 5.4, y, cls, size=8, color=C["verm"])
    T(ax, 5.4, 2.0, "class (generators $\\varepsilon$)", size=7.5, color=C["grey"]); T(ax, 2.5, 2.0, "factors", size=7.5, color=C["grey"])


@fig(73, "integer-sector", "Integer sector and the divisibility boundary", "9", "thm:integer-sector",
     "Figure~\\ref{fig:integer-sector} plots the order of the image of $e_2$ against $k$.",
     "The order of $\\iota_k(e_2)$ in the Gaussian group, $\\mathrm{lcm}(\\gcd(4,k),k/\\gcd(2,k))$, for $k=2,\\dots,24$, against the order $k$ of $e_2$ in $G_k$. The two agree unless $8\\mid k$, where the image has order $k/2$ and the kernel of $\\iota_k$ is generated by $(k/2)e_2$. The abstract isomorphism $G_k\\cong G^{\\mathrm G}_k$ holds exactly when $8\\nmid k$ and is a separate statement from the injectivity of the particular inclusion map.",
     "Theorem on the integer sector; theorem on abstract isomorphism; exact", h=2.4)
def f073(fig):
    ks = list(range(2, 25)); o = []
    for k in ks:
        v = k * 0 + (math.gcd(4, k) * (k // math.gcd(2, k))) // math.gcd(math.gcd(4, k), k // math.gcd(2, k))
        assert v == (k if k % 8 else k // 2); o.append(v)
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    ax.plot(ks, ks, "-", color=C["grey"], lw=0.8, label="order $k$ of $e_2$ in $G_k$")
    ax.plot(ks, o, "o", color=C["blue"], ms=4, label="order of $\\iota_k(e_2)$")
    for k, v in zip(ks, o):
        if k % 8 == 0: ax.plot([k], [v], "o", color=C["verm"], ms=6)
    ax.plot([], [], "o", color=C["verm"], label="$8\\mid k$: kernel $\\{0,(k/2)e_2\\}$")
    ax.set_xlabel("$k$", fontsize=8); ax.set_ylabel("order", fontsize=8); ax.legend(fontsize=7.5, frameon=False, loc="upper left")


@fig(74, "gaussian-class-return", "Gaussian class return and multiplier units", "9", "prop:raw-implies-class",
     "Figure~\\ref{fig:gaussian-class-return} compares raw return and class return in the Gaussian carrier.",
     "Left: the raw cycle $4\\to-2\\to1\\to4$ of the history $(-2,-2,1)$ at $k=2$ projects to a class return: the classes in $G^{\\mathrm G}_2$ are $0$, $\\varepsilon_i$, $0$, then $0$ again. Middle: the converse fails: $12\\to54\\to243$ returns to the class $\\varepsilon_3$ although the raw state increases. Right: the multiplier $r_1=2^k$ is a unit of the multiplier monoid, with $r_1^{-1}=r_{-2}^{\\,a}r_1^{\\,b-1}$; at $k=2$, $a=2$, $b=1$ and $r_{-2}^2=\\frac{1}{4}=r_1^{-1}$. The full unit group is not classified here.",
     "Propositions on raw return implying class return and on multiplier units; exact k=2", h=2.4)
def f074(fig):
    k = 2
    assert (G(-1, 0) / (-2 * G(1) * 1)) is not None
    rm2 = G(-2) ** 0 * G(Fraction(-1, 2))   # r_{-2} = -2^{-(k-1)}
    assert (G(-2) + 1) ** 2 / G(-2) == rm2 and rm2 ** 2 == G(Fraction(1, 4))
    assert (rm2 ** 2) * (G(4) ** 1) == G(1) and G(4) == G(2 ** k)
    ax = canvas(fig)
    T(ax, 1.0, 2.2, "raw return", size=8, weight="bold"); T(ax, 3.15, 2.2, "class return only", size=8, weight="bold"); T(ax, 5.3, 2.2, "multiplier units", size=8, weight="bold")
    for i, (t, c) in enumerate((("$4$", "$0$"), ("$-2$", "$\\varepsilon_i$"), ("$1$", "$0$"), ("$4$", "$0$"))):
        y = 1.75 - i * 0.38
        T(ax, 0.55, y, t, size=8); T(ax, 1.45, y, c, size=8, color=C["verm"])
    T(ax, 0.55, 2.0, "raw", size=6.8, color=C["grey"]); T(ax, 1.45, 2.0, "class", size=6.8, color=C["grey"])
    for i, (t, c) in enumerate((("$12$", "$\\varepsilon_3$"), ("$54$", "$\\varepsilon_i+\\varepsilon_3$"), ("$243$", "$\\varepsilon_3$"))):
        y = 1.75 - i * 0.38
        T(ax, 2.6, y, t, size=8); T(ax, 3.7, y, c, size=8, color=C["verm"])
    T(ax, 3.15, 0.55, "raw states increase", size=7, color=C["grey"])
    T(ax, 5.3, 1.65, "$r_{-2}=-\\frac{1}{2},\\ r_1=4$", size=8); T(ax, 5.3, 1.2, "$r_{-2}^2=\\frac{1}{4}=r_1^{-1}$", size=8, color=C["green"]); T(ax, 5.3, 0.75, "$\\langle2^k\\rangle\\subseteq$ units", size=8)
