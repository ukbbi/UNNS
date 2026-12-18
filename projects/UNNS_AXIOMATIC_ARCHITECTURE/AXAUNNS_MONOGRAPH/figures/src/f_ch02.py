from figstyle import *
from sympy import factorint, divisors
from functools import lru_cache
import math


def Dk(x, k):
    return sum(1 for N in divisors(x) if x % (N ** (k - 1)) == 0)


def kids(x, k=2):
    return [(N, x * (N + 1) ** k // N ** (k - 1)) for N in divisors(x) if x % N ** (k - 1) == 0]


@fig(13, "three-controls", "A cycle, a ray and a binary tree", "2", "ex:controls",
     "Figure~\\ref{fig:three-controls} draws the three control structures of the example.",
     "The three control structures. Left: a directed cycle $\\mathbb Z/m\\mathbb Z$ with $x\\to x+1$; the continuation $x\\mapsto x+1$ is periodic, so non-recurrence fails. Middle: the infinite directed ray on $\\mathbb N$; non-recurrence holds (with origin $0$ and successor $x\\mapsto x+1$) although the outgoing degree is constantly $1$, and the successor is defined by the edge relation. Right: the rooted binary tree; the two children of a word are exchanged by an automorphism fixing the word, so no formula in the edge relation alone selects one child. The selected continuation is drawn with a heavy arrow.",
     "Example of three structures (Chapter 2); finite drawings of infinite or parametric structures", h=2.25)
def f013(fig):
    ax = canvas(fig)
    # cycle m=6
    cx, cy, R = 0.95, 1.1, 0.6
    n = 6
    P = [(cx + R * math.cos(math.pi / 2 - 2 * math.pi * i / n), cy + R * math.sin(math.pi / 2 - 2 * math.pi * i / n)) for i in range(n)]
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]
        arrow(ax, a, b, color=C["blue"], lw=1.5, rad=-0.25, shrinkA=7, shrinkB=7)
    for i, p in enumerate(P):
        node(ax, *p, "$%d$" % i, r=0.14, size=7, fc=C["paleblue"], ec=C["blue"])
    T(ax, cx, 0.2, "cycle $\\mathbb{Z}/6\\mathbb{Z}$\nrecurrent: $s^6=\\mathrm{id}$", size=7.5)
    # ray
    xs = [2.15 + 0.46 * i for i in range(5)]
    for i, x in enumerate(xs):
        node(ax, x, 1.15, "$%d$" % i, r=0.14, size=7, fc=C["palegreen"], ec=C["green"])
        if i < 4:
            arrow(ax, (x + 0.14, 1.15), (xs[i + 1] - 0.14, 1.15), color=C["green"], lw=1.5)
    arrow(ax, (xs[-1] + 0.14, 1.15), (xs[-1] + 0.42, 1.15), kind="dashed", color=C["green"], lw=1.0)
    T(ax, 3.05, 0.2, "ray on $\\mathbb{N}$\n$D=1$ everywhere, non-recurrent", size=7.5)
    # binary tree
    root = (5.25, 1.95); L1 = [(4.85, 1.45), (5.65, 1.45)]; L2 = [(4.6, 0.85), (5.1, 0.85), (5.4, 0.85), (5.9, 0.85)]
    node(ax, *root, "$\\varepsilon$", r=0.14, size=7, fc=C["paleverm"], ec=C["verm"])
    for i, p in enumerate(L1):
        node(ax, *p, "", r=0.12, fc=C["paleverm"] if i == 0 else "white", ec=C["verm"])
        arrow(ax, root, p, color=C["verm"], lw=2.0 if i == 0 else 0.8, shrinkA=7, shrinkB=6, head=6)
    for i, p in enumerate(L2):
        q = L1[i // 2]
        node(ax, *p, "", r=0.1, ec=C["verm"])
        arrow(ax, q, p, color=C["verm"], lw=0.8, shrinkA=6, shrinkB=5, head=5)
    arrow(ax, (5.0, 1.15), (5.5, 1.15), kind="dashed", color=C["grey"], lw=0.8, head=6, rad=0.0) if False else None
    arrow(ax, (4.95, 1.7), (5.55, 1.7), kind="double", color=C["grey"], lw=0.7, head=5) if False else None
    T(ax, 5.25, 0.2, "binary tree: children exchangeable;\nno selecting formula", size=7.5)


@fig(14, "degree-certificate", "Degree as a non-return certificate", "2", "thm:degree-criterion",
     "Figure~\\ref{fig:degree-certificate} contrasts a strictly increasing degree orbit with a constant-degree ray.",
     "Left: the outgoing degree $D_2(s_2^n(12))$ along the orbit of $x=12$ under the label-one continuation $s_2(x)=4x$ at $k=2$; the degrees $6,10,14,\\dots$ increase strictly, which excludes any return of the orbit. Right: on the directed ray the degree is constantly $1$ and the orbit still does not return, so strict increase is sufficient for non-recurrence but not necessary; on the cycle the constant degree $1$ goes with return.",
     "Theorem on the degree criterion (Chapter 2); exact divisor counts, x=12, k=2", h=2.5)
def f014(fig):
    k, x0 = 2, 12
    xs = [x0 * 4 ** n for n in range(9)]
    D = [Dk(x, k) for x in xs]
    assert all(b > a for a, b in zip(D, D[1:])) and D[:3] == [6, 10, 14] and D[1] == D[0] + 4
    ax = axes(fig, [0.08, 0.2, 0.42, 0.72])
    ax.step(range(9), D, where="mid", color=C["blue"], lw=1.2); ax.plot(range(9), D, "o", color=C["blue"], ms=3.5)
    ax.set_xlabel("$n$", fontsize=8); ax.set_ylabel(fx(r"$D_2(s_2^n(12))$"), fontsize=8)
    ax.set_title("strictly increasing degree: no return", fontsize=8)
    ax2 = axes(fig, [0.58, 0.2, 0.4, 0.72])
    n = np.arange(9)
    ax2.plot(n, [1] * 9, "o-", color=C["green"], ms=4, lw=0.8)
    ax2.plot(n, [2] * 9, "s-", color=C["verm"], ms=4, lw=0.8)
    for i in n:
        ax2.text(i, 1.18, "$%d$" % i, ha="center", fontsize=6.5, color=C["green"])
        ax2.text(i, 2.18, "$%d$" % (i % 3), ha="center", fontsize=6.5, color=C["verm"])
    ax2.text(4, 1.55, "ray: states $0,1,2,\\ldots$ never repeat", ha="center", fontsize=7.2, color=C["green"])
    ax2.text(4, 2.55, "cycle of length 3: states repeat", ha="center", fontsize=7.2, color=C["verm"])
    ax2.set_ylim(0.5, 3.0); ax2.set_yticks([1, 2]); ax2.set_yticklabels(["ray", "cycle"], fontsize=7.5)
    ax2.set_xlabel("$n$", fontsize=8); ax2.set_title("constant degree $D=1$: both behaviours occur", fontsize=8)


@fig(15, "carrier-alignment", "The principal carrier as a copy of the natural numbers", "2", "thm:degree-criterion",
     "Figure~\\ref{fig:carrier-alignment} aligns the natural numbers with the principal carrier.",
     "The principal carrier of the nesting graph aligned with the natural numbers: the index $n$ corresponds to the state $2^{kn}$ and its outgoing degree $D_k(2^{kn})=1+n+\\lfloor n/(k-1)\\rfloor$, shown for $k=2$ and $k=3$. The carrier is a selected subset of the positive integers: the state $2$ lies outside it.",
     "Corollary on label-one carriers; exact, k=2,3", h=2.4)
def f015(fig):
    ax = canvas(fig)
    for row, k in enumerate((2, 3)):
        y0 = 1.8 - row * 1.0
        T(ax, 0.3, y0, "$k=%d$" % k, size=8.5, weight="bold")
        for n in range(6):
            x = 1.05 + n * 0.88
            st = 2 ** (k * n); d = Dk(st, k)
            assert d == 1 + n + n // (k - 1)
            box(ax, x, y0, 0.7, 0.62, "", fc=C["paleblue"], ec=C["blue"])
            T(ax, x, y0 + 0.17, "$%d$" % st if n < 4 else "$2^{%d}$" % (k * n), size=8.2)
            T(ax, x, y0 - 0.12, "$D=%d$" % d, size=7.2, color=C["verm"])
            if row == 0:
                T(ax, x, 2.35, "$n=%d$" % n, size=7.5, color=C["grey"])
            if n < 5:
                arrow(ax, (x + 0.35, y0), (x + 0.53, y0), color=C["blue"], lw=1.0)
    T(ax, 6.08, 1.8, "$\\cdots$", size=9); T(ax, 6.08, 0.8, "$\\cdots$", size=9)
    T(ax, 3.15, 0.15, "outside the carrier at $k=2$: $2,3,5,6,7,\\dots$; the carrier is a proper subset of $\\mathbb{Z}_{>0}$", size=7.5, color=C["grey"])


@fig(16, "history-population", "History populations on the quadratic carrier", "2", "prop:F-table",
     "Figure~\\ref{fig:history-population} plots the exact history populations on the quadratic carrier.",
     "Left: the history population $F(4^n)$ at $k=2$, for $n=0,\\dots,32$, computed exactly from the recursion of the lemma on the history population (logarithmic scale). Right: the ratio $\\log_2F(4^n)/(2n)$ for the same $n$ (points), against the interval $[\\log_2 2.11,\\log_2 2.9221)$ that contains $\\log_2\\lambda$ by the inherited bounds on the growth exponent. The plotted points are finite computations; they are all below the proved lower bound and do not determine the limit.",
     "Proposition on history populations; Lemma on the recursion; inherited bounds 2.11<=lambda<2.9221; exact integers n<=32", h=2.55)
def f016(fig):
    @lru_cache(None)
    def F(x):
        f = factorint(x); ds = [1]
        for p, e in f.items():
            ds = [d * p ** i for d in ds for i in range(e // 2 + 1)]
        return 1 + sum(F(x // (d * d) * (d - 1)) for d in ds if d >= 2)
    ns = list(range(0, 33))
    Fv = [F(4 ** n) for n in ns]
    assert Fv[16] == 7408188 and Fv[32] == 38727045009255886 and Fv[4] == 17 and Fv[8] == 615 and Fv[3] == 8
    ax = axes(fig, [0.09, 0.19, 0.38, 0.74])
    ax.semilogy(ns, Fv, "o", ms=3, color=C["blue"])
    ax.set_xlabel("$n$", fontsize=8); ax.set_ylabel("$F(4^n)$", fontsize=8)
    ax2 = axes(fig, [0.58, 0.19, 0.39, 0.74])
    r = [math.log2(Fv[n]) / (2 * n) for n in ns[1:]]
    lo, hi = math.log2(2.11), math.log2(2.9221)
    ax2.axhspan(lo, hi, color=C["paleverm"], lw=0)
    ax2.plot(ns[1:], r, "o", ms=3, color=C["blue"])
    ax2.text(16, (lo + hi) / 2, fx(r"$\log_2\lambda\in[1.077,\,1.547)$ (inherited)"), ha="center", va="center", fontsize=7.5, color=C["verm"])
    ax2.set_ylim(0.3, 1.7); ax2.set_xlabel("$n$", fontsize=8); ax2.set_ylabel(fx(r"$\log_2F(4^n)/(2n)$"), fontsize=8)
    assert abs(r[-1] - 0.8610) < 5e-4 and r[2] == 0.5


@fig(17, "origin-identification", "Origins and parameter-free identification", "2", "thm:unary-degree",
     "Figure~\\ref{fig:origin-identification} shows the outgoing-degree-one states.",
     "Left: at $k=2$ the state $1$ is the only state of outgoing degree $1$, so the origin of the principal carrier is definable without parameters. Right: the fraction of states $x\\le20000$ with outgoing degree $1$ for $k=2,\\dots,6$, i.e.\\ with no divisor $d^{k-1}$, $d\\ge2$; for $k=3$ it is close to $1/\\zeta(2)\\approx0.6079$. For $k\\ge3$ the formula does not identify the origin, and the inherited theorem asserts that no parameter-free formula identifies any state. The counts are finite and do not replace the theorem.",
     "Theorem on unary degree and the origin; Example counts for x<=20000; inherited non-identifiability", h=2.4)
def f017(fig):
    ks = [2, 3, 4, 5, 6]
    cnt = []
    for k in ks:
        c = 0
        for x in range(1, 20001):
            if all(e < k - 1 for e in factorint(x).values()): c += 1
        cnt.append(c)
    assert cnt == [1, 12160, 16639, 18480, 19288]
    ax0 = canvas(fig, rect=(0.0, 0.0, 0.38, 1.0), xlim=(0, 2.4), ylim=(0, 2.4))
    node(ax0, 0.5, 1.2, "$1$", r=0.2, fc=C["palegreen"], ec=C["green"], lw=1.6)
    arrow(ax0, (0.7, 1.2), (1.58, 1.2), color=C["blue"], lw=1.5)
    node(ax0, 1.7, 1.2, "$4$", r=0.17, fc=C["paleblue"], ec=C["blue"], size=7)
    T(ax0, 0.5, 1.58, "$D_2=1$", size=7.5, color=C["verm"]); T(ax0, 1.7, 1.58, "$D_2=3$", size=7.5, color=C["grey"])
    T(ax0, 1.2, 0.35, "only state with\n$D_2=1$ at $k=2$", size=7.5)
    ax = axes(fig, [0.5, 0.2, 0.47, 0.72])
    fr = [c / 20000 for c in cnt]
    ax.bar(ks, fr, color=[C["verm"]] + [C["blue"]] * 4, width=0.6)
    for k, f, c in zip(ks, fr, cnt):
        ax.text(k, f + 0.02, "%d" % c, ha="center", fontsize=7)
    ax.axhline(6 / math.pi ** 2, color=C["grey"], lw=0.8, ls="--"); ax.text(2.0, 0.64, fx(r"$6/\pi^2$"), fontsize=8.4, ha="center", color=C["grey"])
    ax.set_ylim(0, 1.1); ax.set_xlabel("$k$", fontsize=8); ax.set_ylabel("fraction of $x\\leq20000$ with $D_k(x)=1$", fontsize=7.5)


@fig(18, "neighbourhood-transport", "Transport of outgoing neighbourhoods", "2", "thm:generalized-expansion",
     "Figure~\\ref{fig:neighbourhood-transport} shows the continuation carrying the neighbourhood of a state into that of its successor.",
     "At $k=2$ the continuation $s_2(x)=4x$ carries the outgoing neighbourhood $\\{16,18,25\\}$ of $x=4$ injectively onto the part $\\{64,72,100\\}$ of the neighbourhood of $s_2(4)=16$ (vertical arrows, multiplication by $4$); the remaining continuations $162$ and $289$ of $16$ (labels $8$ and $16$) are the strict extension. All continuation edges are written with their labels.",
     "Theorem on neighbourhood expansion; exact k=2, x=4", h=2.7)
def f018(fig):
    c4 = [y for _, y in kids(4)]; c16 = [y for _, y in kids(16)]
    assert c4 == [16, 18, 25] and c16 == [64, 72, 100, 162, 289]
    assert [4 * y for y in c4] == c16[:3]
    ax = canvas(fig)
    node(ax, 1.2, 2.35, "$4$", r=0.22, fc=C["paleblue"], ec=C["blue"]); node(ax, 4.3, 2.35, "$16$", r=0.22, fc=C["paleblue"], ec=C["blue"])
    arrow(ax, (1.42, 2.35), (4.08, 2.35), color=C["blue"], lw=1.6, label="$s_2$: label $1$, $\\times4$", loff=(0, 0.17))
    xs4 = [0.5, 1.2, 1.9]
    for x, y, N in zip(xs4, c4, (1, 2, 4)):
        node(ax, x, 1.25, str(y), r=0.22, size=7.5)
        arrow(ax, (1.2, 2.13), (x, 1.47), color=C["ink"], lw=0.8, head=6, label="$N=%d$" % N, lpos=0.62, loff=(-0.2 if x <= 1.2 else 0.2, 0), lsize=6.5)
    xs16 = [3.2, 3.9, 4.6, 5.3, 6.0]
    for i, (x, y, (N, _)) in enumerate(zip(xs16, c16, kids(16))):
        new = i >= 3
        node(ax, x, 1.25, str(y), r=0.22, size=7.5, fc=C["paleverm"] if new else "white", ec=C["verm"] if new else C["ink"], lw=1.3 if new else 0.9)
        arrow(ax, (4.3, 2.13), (x, 1.47), color=C["verm"] if new else C["ink"], lw=0.8, head=6, label="$N=%d$" % N, lpos=0.72, loff=(-0.17 if x < 4.3 else 0.17, 0.0), lsize=6.3)
    for a, b in zip(xs4, xs16[:3]):
        arrow(ax, (a, 0.97), (b, 0.97), kind="dashed", color=C["blue"], lw=0.8, rad=0.0)
    for a, b in zip(xs4, xs16[:3]):
        pass
    T(ax, 2.2, 0.62, "$u\\mapsto4u$ carries each continuation of $4$ to the continuation of $16$ with the same label", size=7.3, color=C["blue"])
    T(ax, 5.65, 0.62, "strict extension: $162,\\ 289$", size=7.3, color=C["verm"])


@fig(19, "degree-tie-selection", "Why local degrees cannot select succession", "2", "prop:degree-tie",
     "Figure~\\ref{fig:degree-tie-selection} compares the continuations of $64$ by degree and by edge-preserving continuation.",
     "The seven continuations of $x=64$ at $k=2$ (labels $1,2,4,\\dots,64$) with their outgoing degrees. Three of them, $256$, $1156$ and $4225$, have degree $9=D_2(64)+2$, so the degree condition does not isolate $s_2(64)=256$. The successor is the unique self-map that follows edges and preserves edges; among the three tied children, only $256$ is the image of $64$ under such a map.",
     "Proposition on degree ties; exact k=2, x=64", h=2.7)
def f019(fig):
    ch = kids(64)
    assert [y for _, y in ch] == [256, 288, 400, 648, 1156, 2178, 4225]
    degs = [Dk(y, 2) for _, y in ch]
    assert degs[0] == 9 and degs[4] == 9 and degs[6] == 9 and Dk(64, 2) == 7
    assert sum(1 for d in degs if d == 9) == 3, degs
    ax = canvas(fig)
    node(ax, 3.15, 2.2, "$64$", r=0.22, fc=C["paleblue"], ec=C["blue"])
    T(ax, 3.15 + 0.5, 2.2, "$D_2=7$", size=7.5, color=C["grey"], ha="left")
    for i, ((N, y), d) in enumerate(zip(ch, degs)):
        x = 0.55 + i * 0.86
        tie = d == 9
        box(ax, x, 1.05, 0.74, 0.62, "", fc=C["palegreen"] if y == 256 else (C["paleorange"] if tie else "white"), ec=C["green"] if y == 256 else (C["orange"] if tie else C["ink"]), lw=1.5 if tie else 0.8)
        T(ax, x, 1.17, str(y), size=8); T(ax, x, 0.93, "$D=%d$" % d, size=7, color=C["verm"] if tie else C["grey"])
        arrow(ax, (3.15 + (x - 3.15) * 0.1, 1.98), (x, 1.38), color=C["blue"] if y == 256 else C["ink"], lw=1.6 if y == 256 else 0.7, head=6, label="$%d$" % N, lpos=0.7, loff=(-0.1 if x < 3.15 else 0.1, 0.0), lsize=6.5)
    T(ax, 3.15, 0.38, "three children of degree $9$ (shaded); the degree does not choose; edge-following + edge-preserving selects $256$", size=7.3)


@fig(20, "shared-neighbour", "Shared-neighbour relation versus accidental coincidence", "2", "ex:sporadic",
     "Figure~\\ref{fig:shared-neighbour} shows the continuations $1800$ and $9801$ of $288$ and their common continuation.",
     "At $k=2$ the state $x=288=2^5\\cdot3^2$ has continuations $1800$ (label $4$) and $9801$ (label $32$); these two have the common continuation $813604=2^2\\cdot11^2\\cdot41^2$ (labels $450$ and $81$ respectively). A single common continuation of two children does not establish the neighbour relation $U(x,v)$, which requires that every other child of $x$ share a continuation with $v$; neither child is $4x=1152$.",
     "Example of a common continuation not enough; exact k=2, x=288", h=2.5)
def f020(fig):
    assert 288 * 25 // 4 == 1800 and 288 * 33 ** 2 // 32 == 9801
    assert 1800 * 451 ** 2 // 450 == 813604 == 9801 * 82 ** 2 // 81 and 1800 % 450 == 0 and 9801 % 81 == 0
    assert factorint(813604) == {2: 2, 11: 2, 41: 2}
    ax = canvas(fig)
    node(ax, 1.2, 1.25, "$288$", r=0.28, fc=C["paleblue"], ec=C["blue"], size=8)
    box(ax, 3.2, 1.95, 0.8, 0.45, "$1800$", ec=C["green"], fc=C["palegreen"]); box(ax, 3.2, 0.55, 0.8, 0.45, "$9801$", ec=C["green"], fc=C["palegreen"])
    box(ax, 5.4, 1.25, 1.1, 0.5, "$813604$", ec=C["verm"], fc=C["paleverm"])
    arrow(ax, (1.46, 1.38), (2.8, 1.9), color=C["green"], lw=1.2, label="$N=4$", loff=(-0.1, 0.17))
    arrow(ax, (1.46, 1.12), (2.8, 0.6), color=C["green"], lw=1.2, label="$N=32$", loff=(-0.12, -0.17))
    arrow(ax, (3.6, 1.9), (4.85, 1.4), color=C["verm"], lw=1.2, label="$N=450$", loff=(0.2, 0.17))
    arrow(ax, (3.6, 0.6), (4.85, 1.1), color=C["verm"], lw=1.2, label="$N=81$", loff=(0.2, -0.17))
    T(ax, 3.2, 1.25, "common\ncontinuation", size=7, color=C["grey"])
    T(ax, 1.2, 0.5, "$4x=1152$ is\nnot a child pair\nmember here", size=6.8, color=C["grey"]) if False else None
    T(ax, 1.2, 0.5, "$U(x,v)$ needs this for\nevery other child $u$", size=7, color=C["grey"])


@fig(21, "successor-axioms-boundary", "Succession axioms and boundaries", "2", "thm:peano-domain",
     "Figure~\\ref{fig:successor-axioms-boundary} separates the generated carrier from the whole state space.",
     "The successor $s_k(x)=2^kx$ on the positive integers at $k=2$: the component of $1$ is the generated carrier $\\{4^n\\}$, on which $1$ is the unique state without predecessor and induction holds; the states $m$ with $4\\nmid m$ (shown $2,3,5,6,7,\\ldots$) are predecessor-free and start further components, e.g.\\ $2\\to8\\to32\\to\\cdots$ and $3\\to12\\to48\\to\\cdots$. On the whole state space ``$1$ is the only state without predecessor'' and induction both fail; the three cases (reconstruction, uniqueness and carrier induction) are separate statements.",
     "Theorem on successor axioms on the full domain; exact k=2", h=2.9)
def f021(fig):
    ax = canvas(fig)
    rows = [(1, "carrier of $1$", C["blue"], C["paleblue"]), (2, "component of $2$", C["orange"], C["paleorange"]), (3, "component of $3$", C["green"], C["palegreen"]), (5, "component of $5$", C["purple"], C["palepurple"])]
    for r, (m, name, ec, fc) in enumerate(rows):
        y = 2.55 - r * 0.62
        T(ax, 0.1, y, name, size=7.8, ha="left", color=ec)
        for j in range(4):
            x = 1.9 + j * 1.0
            v = m * 4 ** j
            box(ax, x, y, 0.72, 0.4, "$%d$" % v, fc=fc, ec=ec, size=8)
            if j < 3: arrow(ax, (x + 0.36, y), (x + 0.64, y), color=ec, lw=1.0)
        T(ax, 5.95, y, "$\\cdots$", size=9)
        if m == 1:
            T(ax, 6.15, y + 0.28, "", size=6)
    T(ax, 3.15, 0.1, "predecessor-free states: $m$ with $4\\nmid m$ (density $3/4$); $1$ is unique only inside its own component", size=7.5, color=C["grey"])
