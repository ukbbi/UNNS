from figstyle import *
from fractions import Fraction
from sympy import factorint
import math


def v2(x):
    x = Fraction(x)
    n, d = x.numerator, x.denominator
    assert n != 0
    a = 0
    while n % 2 == 0: n //= 2; a += 1
    while d % 2 == 0: d //= 2; a -= 1
    return a


def rmult(N, k): N = Fraction(N); return (N + 1) ** k / N ** (k - 1)


@fig(75, "dyadic-valuation-ladder", "The dyadic valuation ladder", "10", "def:dyadic-nesting",
     "Figure~\\ref{fig:dyadic-valuation-ladder} arranges the nonzero $2$-adic states by valuation and marks where a label of valuation $1$ is admissible.",
     "A nonzero $2$-adic state is written $2^vu$ with $u$ an odd unit; each rung is the set of states of valuation $v$. At $k=3$ the label $2$ (valuation $t=1$) is admissible at $x$ exactly when $(k-1)t=2\\leq v(x)$: the rungs $v\\geq2$ are shaded. Example: $12=2^2\\cdot3$ gives $12\\perp_32=12\\cdot27/4=81$, moving from the rung $v=2$ to $v=0$. Rungs are arithmetic coordinates, not Euclidean distances.",
     "Definition of dyadic nesting; exact k=3", h=2.5)
def f075(fig):
    k = 3
    assert 12 * rmult(2, k) == 81 and v2(12) == 2 and v2(81) == 0
    ax = canvas(fig)
    for v in range(0, 6):
        x0 = 0.7 + v * 0.95
        ok = v >= (k - 1) * 1
        box(ax, x0, 1.3, 0.8, 1.0, "", fc=C["palegreen"] if ok else "white", ec=C["green"] if ok else C["grey"], lw=0.9)
        T(ax, x0, 1.65, "$v=%d$" % v, size=8)
        T(ax, x0, 1.3, "$2^{%d}u$" % v if v > 1 else ["$u$", "$2u$"][v], size=8)
        T(ax, x0, 0.95, "$u$ odd", size=6.5, color=C["grey"])
    T(ax, 3.0, 2.3, "label $N=2$ at $k=3$ requires $v(x)\\geq2$", size=7.8, color=C["green"])
    arrow(ax, (0.7 + 2 * 0.95, 0.55), (0.7, 0.55), color=C["blue"], label="$12\\to81$", loff=(0, -0.2), lsize=7.5)
    T(ax, 4.9, 0.55, "$v(x\\perp_3 2)=v(x)-2$", size=7.5, color=C["blue"])


@fig(76, "multiplier-valuation-branches", "Parity-dependent multiplier valuations", "10", "prop:multiplier-surjectivity",
     "Figure~\\ref{fig:multiplier-valuation-branches} separates the even-degree and odd-degree strata of Proposition~\\ref{prop:multiplier-surjectivity}.",
     "Left, even degree $k$ and even labels $N$ with $t=v_2(N)\\geq1$: the multiplier valuation is $-(k-1)t$ (example $k=2$, $N=2$: $r_N=9/2$). Right, odd degree $k$ and odd labels $N$ with $t=v_2(N+1)\\geq1$: the multiplier valuation is $kt$ (examples $k=3$: $N=1$, $r_N=8$; $N=3$, $r_N=64/9$; $N=-3$, $r_N=-8/9$). Within each stratum the multipliers fill the entire set of $2$-adic numbers of that valuation, as the proposition states; no claim is made about labels of valuation zero or about a degree of the other parity.",
     "Proposition on multiplier surjectivity; exact examples", h=2.4)
def f076(fig):
    assert v2(rmult(2, 2)) == -1 and rmult(2, 2) == Fraction(9, 2)
    assert rmult(1, 3) == 8 and v2(rmult(1, 3)) == 3 * v2(2)
    assert rmult(3, 3) == Fraction(64, 9) and v2(3 + 1) == 2 and v2(rmult(3, 3)) == 6
    assert rmult(-3, 3) == Fraction(-8, 9) and v2(-3 + 1) == 1 and v2(rmult(-3, 3)) == 3
    ax = canvas(fig)
    T(ax, 1.6, 2.15, "even degree $k$, even labels", size=9); T(ax, 4.7, 2.15, "odd degree $k$, odd labels", size=9)
    box(ax, 1.6, 1.55, 2.2, 0.42, "$t=v_2(N)\\geq1$", size=8, ec=C["blue"]); box(ax, 1.6, 0.9, 2.2, 0.42, "$v_2(r_N)=-(k-1)t$", size=8, ec=C["blue"], fc=C["paleblue"]); T(ax, 1.6, 0.4, "$k=2$: $r_2=9/2$", size=7.5, color=C["grey"])
    arrow(ax, (1.6, 1.34), (1.6, 1.11), color=C["blue"])
    box(ax, 4.7, 1.55, 2.6, 0.42, "$t=v_2(N+1)\\geq1$", size=8, ec=C["orange"]); box(ax, 4.7, 0.9, 2.6, 0.42, "$v_2(r_N)=kt$", size=8, ec=C["orange"], fc=C["paleorange"]); T(ax, 4.7, 0.4, "$k=3$: $r_1=8$, $r_3=64/9$, $r_{-3}=-8/9$", size=7.2, color=C["grey"])
    arrow(ax, (4.7, 1.34), (4.7, 1.11), color=C["orange"])


@fig(77, "dyadic-constructive-route", "A constructive dyadic route", "10", "thm:dyadic-connectivity",
     "Figure~\\ref{fig:dyadic-constructive-route} follows the constructive proof of Theorem~\\ref{thm:dyadic-connectivity} for the states $1$ and $3$ at $k=2$.",
     "Constructive route at $k=2$. States of equal valuation: $1$ and $3$ are both reached from $z=2$ by labels $N=2u$ with $(1+2u)^2=u\\cdot x$ for $x=1,3$ (arrows from $z$; $N$ is a $2$-adic integer given here modulo $2^{16}$ after Hensel lifting and verified modulo $2^{16}$). States of different valuations: $1\\to4$ (label $1$, valuation $0\\to2$) and $4\\to18$ (label $2$, valuation $2\\to1$). The finite modular computation certifies the displayed congruences only; the theorem itself rests on the surjectivity proposition.",
     "Constructive proof of dyadic connectivity; Hensel lifting modulo 2^16 (finite modular check)", h=3.3)
def f077(fig):
    M = 2 ** 16
    def solve(x):
        # (1+2u)^2 = u x  (mod 2^16), u odd unit; lift by brute force digit by digit
        u = 1
        for m in range(1, 17):
            mod = 2 ** m
            for c in (u, u + 2 ** (m - 1)):
                if (( (1 + 2 * c) ** 2 - c * x) % mod) == 0 and c % 2 == 1:
                    u = c; break
            else: raise AssertionError
        assert ((1 + 2 * u) ** 2 - u * x) % M == 0
        return u % M
    u1, u3 = solve(1), solve(3)
    # N = 2u, z = 2: r_N = (N+1)^2/N and x = z * r_N  <=> (1+2u)^2 = u x   (modulo 2^16)
    assert ((1 + 2 * u1) ** 2 - u1) % M == 0 and ((1 + 2 * u3) ** 2 - 3 * u3) % M == 0
    assert 1 * rmult(1, 2) == 4 and 4 * rmult(2, 2) == 18 and v2(4) == 2 and v2(18) == 1
    ax = canvas(fig)
    box(ax, 3.15, 3.0, 1.2, 0.42, "$z=2$,  $v=1$", size=8, ec=C["green"], fc=C["palegreen"])
    box(ax, 1.5, 1.9, 1.0, 0.42, "$x=1$", size=8.5, ec=C["blue"], fc=C["paleblue"]); box(ax, 4.8, 1.9, 1.0, 0.42, "$y=3$", size=8.5, ec=C["blue"], fc=C["paleblue"])
    arrow(ax, (2.7, 2.8), (1.8, 2.13), color=C["green"], label="$N=2u_1$", loff=(-0.35, 0.1), lsize=7.5); arrow(ax, (3.6, 2.8), (4.5, 2.13), color=C["green"], label="$N=2u_3$", loff=(0.35, 0.1), lsize=7.5)
    T(ax, 1.5, 1.5, "$u_1\\equiv%d\\ (\\mathrm{mod}\\ 2^{16})$" % u1, size=6.6, color=C["grey"]); T(ax, 4.8, 1.5, "$u_3\\equiv%d\\ (\\mathrm{mod}\\ 2^{16})$" % u3, size=6.6, color=C["grey"])
    T(ax, 3.15, 2.4, "equal valuation:  $(1+2u)^2=ux$", size=7.4, color=C["grey"])
    for xx, t in ((1.5, "$1$"), (3.15, "$4$"), (4.8, "$18$")):
        box(ax, xx, 0.6, 0.8, 0.4, t, size=8.5, ec=C["orange"], fc=C["paleorange"])
    arrow(ax, (1.9, 0.6), (2.75, 0.6), color=C["orange"], label="$N=1$", loff=(0, 0.2), lsize=7.5); arrow(ax, (3.55, 0.6), (4.4, 0.6), color=C["orange"], label="$N=2$", loff=(0, 0.2), lsize=7.5)
    T(ax, 3.15, 0.1, "different valuations:  $v=0\\to2\\to1$", size=7.4, color=C["grey"])


@fig(78, "dyadic-square-classes", "Eight square classes of the 2-adic numbers", "10", "prop:dyadic-group",
     "Figure~\\ref{fig:dyadic-square-classes} displays the eight classes of $\\mathbb Q_2^\\times/(\\mathbb Q_2^\\times)^2$ as the vertices of a cube.",
     "At $k=2$ the group $G^{(2)}_2=\\mathbb Q_2^\\times/(\\mathbb Q_2^\\times)^2$ has order $8$ with coordinates (valuation of $2$ mod $2$, sign mod $2$, exponent of $5$ mod $2$), generated by the classes of $2$, $-1$ and $5$. The vertices are the classes represented by $1,2,-1,-2,5,10,-5,-10$ (pairwise inequivalent: a quotient is a $2$-adic square iff its valuation is even and its unit part is $\\equiv1\\bmod8$). Cube edges change one coordinate; they are not nesting edges.",
     "Proposition on the structure of the 2-adic group; exact", h=2.8)
def f078(fig):
    reps = [1, 2, -1, -2, 5, 10, -5, -10]
    def sq(q):
        q = Fraction(q); n, d = q.numerator, q.denominator
        v = v2(q)
        if v % 2: return False
        u = q / Fraction(2) ** v
        return (u.numerator * u.denominator) % 8 == 1 or ( (u.numerator * pow(u.denominator, -1, 8)) % 8 == 1)
    for i, a in enumerate(reps):
        for j, b in enumerate(reps):
            assert sq(Fraction(a, b)) == (i == j)
    ax = canvas(fig, rect=(0, 0, 1, 1), xlim=(0, 6.3), ylim=(0, 2.8))
    def P(v, s, e):
        x = 1.0 + 1.8 * v + 1.4 * e * 0.8 + 0; y = 0.5 + 1.0 * s + 0.75 * e
        return x + 0.3, y
    names = {}
    for v in (0, 1):
        for s in (0, 1):
            for e in (0, 1):
                n = (2 ** v) * (-1) ** s * (5 ** e)
                names[(v, s, e)] = n
    for (a, b) in itertools.product(names, names) if False else []:
        pass
    keys = list(names)
    for a in keys:
        for b in keys:
            if sum(x != y for x, y in zip(a, b)) == 1 and a < b:
                arrow(ax, P(*a), P(*b), kind="line", color=C["grey"], lw=0.9)
    for a in keys:
        x, y = P(*a)
        node(ax, x, y, "$%d$" % names[a], r=0.22, fc=C["paleblue"] if a[2] else "white", ec=C["blue"] if a[2] else C["ink"], size=7.5)
    T(ax, 5.3, 2.5, "$(v,\\ \\mathrm{sign},\\ e)$ mod 2", size=7, color=C["grey"]); T(ax, 5.3, 2.2, "generators $2,-1,5$", size=7, color=C["grey"])
    T(ax, 5.3, 1.7, "shaded: $e=1$", size=7.5, color=C["blue"])


import itertools


@fig(79, "dyadic-group-orders", "Orders of the dyadic universal groups", "10", "prop:dyadic-group",
     "Figure~\\ref{fig:dyadic-group-orders} plots $|G^{(2)}_k|=k\\cdot\\gcd(2,k)\\cdot2^{v_2(k)}$.",
     "The order $k\\gcd(2,k)2^{v_2(k)}$ of $G^{(2)}_k$ for $k=2,\\dots,16$; odd $k$ (orange) give $k$, even $k$ (blue) are larger. Highlighted values: $8,3,32,24$ at $k=2,3,4,6$.",
     "Proposition on the structure of the 2-adic group; exact", h=2.4)
def f079(fig):
    ks = list(range(2, 17))
    o = {k: k * math.gcd(2, k) * 2 ** v2(k) for k in ks}
    assert (o[2], o[3], o[4], o[6]) == (8, 3, 32, 24) and all(o[k] == k for k in ks if k % 2)
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    ax.bar(ks, [o[k] - 1.5 for k in ks], bottom=1.5, color=[C["orange"] if k % 2 else C["blue"] for k in ks], width=0.65)
    for k in ks:
        ax.text(k, o[k] * 1.12, str(o[k]), ha="center", fontsize=6.5 if k not in (2, 3, 4, 6) else 8.5)
    ax.set_yscale("log"); ax.set_ylim(1.5, 1500); ax.set_xticks(ks); ax.set_xlabel("$k$", fontsize=8); ax.set_ylabel("$|G^{(2)}_k|$ (log scale)", fontsize=8)
    from matplotlib.patches import Patch; ax.legend(handles=[Patch(color=C["blue"], label="$k$ even"), Patch(color=C["orange"], label="$k$ odd")], fontsize=7.5, frameon=False, loc="upper left")


@fig(80, "dyadic-information-loss", "Integer information lost under dyadic completion", "10", "thm:dyadic-integer-sector",
     "Figure~\\ref{fig:dyadic-information-loss} lists which integers survive as nontrivial classes in the $2$-adic quotient at $k=2$.",
     "At $k=2$ the map from the integer-sector group $G_2$ to $G^{(2)}_2$ is surjective but not injective. For a positive integer $n=2^vu$ the class vanishes iff $v$ is even and $u\\equiv1\\pmod8$. Images (coordinates $(v,\\text{sign},e)\\bmod2$): $2\\mapsto(1,0,0)$, $3\\mapsto(0,1,1)$, $5\\mapsto(0,0,1)$, $7\\mapsto(0,1,0)$, $17\\mapsto(0,0,0)$. The prime $17$ is a nontrivial class in $G_2$ but a $2$-adic square; for odd $k$ only the valuation of $2$ modulo $k$ would remain.",
     "Theorem on the integer sector under dyadic completion; exact k=2", h=2.9)
def f080(fig):
    def cls(n):
        v = v2(n); u = n // 2 ** v
        s = 0 if u % 4 == 1 else 1
        w = u if s == 0 else -u
        assert w % 4 == 1
        e = 0 if w % 8 == 1 else 1
        return (v % 2, s, e)
    exp = {2: (1, 0, 0), 3: (0, 1, 1), 5: (0, 0, 1), 7: (0, 1, 0), 17: (0, 0, 0)}
    for p, c in exp.items(): assert cls(p) == c
    assert [n for n in range(1, 40) if cls(n) == (0, 0, 0)] == [1, 4, 9, 16, 17, 25, 33, 36]
    ax = canvas(fig)
    T(ax, 0.9, 2.5, "prime $p$", size=7.5, color=C["grey"]); T(ax, 2.9, 2.5, "class in $G^{(2)}_2$", size=7.5, color=C["grey"]); T(ax, 5.3, 2.5, "in kernel?", size=7.5, color=C["grey"])
    for i, (p, c) in enumerate(exp.items()):
        y = 2.15 - i * 0.28
        T(ax, 0.9, y, "$%d$" % p, size=8.5); T(ax, 2.9, y, "$(%d,%d,%d)$" % c, size=8.5, color=C["verm"] if any(c) else C["green"])
        T(ax, 5.3, y, "yes" if not any(c) else "no", size=8.5, color=C["green"] if not any(c) else C["grey"])
    box(ax, 1.4, 0.3, 1.1, 0.4, "$G_2$ (integers)", size=7.8, ec=C["blue"]); box(ax, 4.9, 0.3, 1.5, 0.4, "$G^{(2)}_2$ (order $8$)", size=7.8, ec=C["green"])
    arrow(ax, (1.95, 0.3), (4.15, 0.3), color=C["ink"], label="onto, not injective", loff=(0, 0.18), lsize=7.3)


@fig(81, "completed-relation-collapse", "Zero as a collapse vertex", "10", "thm:collapse",
     "Figure~\\ref{fig:completed-relation-collapse} shows how the completed relation forces a constant representation.",
     "In the completed relation $\\mathcal R_k$ every $x\\in\\mathbb Z_2$ reaches $0$ by the label $-1$ (triple $(x,-1,0)$ with $m=\\pm x$) and $0$ reaches every $y$ by the label $0$ (triple $(0,0,y)$ with $m=y$). Every representation therefore satisfies $f(0)=f(x)f(-1)$ and $f(y)=f(0)f(0)$, hence is constant with an idempotent value $e$. The universal monoid is $\\{1,e\\}$, and under left or right cancellation $e=1$, giving the trivial monoid. The nonzero carrier $D_2$ has no such collapse.",
     "Definition of the completed relation; collapse theorem; exact check of the two triples at k=2,3,4", h=2.4)
def f081(fig):
    for k in (2, 3, 4):
        for x in (1, 3, 8, -5):
            m = x * (-1) ** (k - 1)           # x = m*(-1)^(k-1)
            assert m * (-1) ** (k - 1) == x and m * (-1 + 1) ** k == 0
        for y in (1, 7, 10):
            assert 0 * 0 ** (k - 1) == 0 and y * (0 + 1) ** k == y   # (0, 0, y) with m=y
    ax = canvas(fig)
    for i, lab in enumerate(("$x$", "$x'$", "$\\dots$")):
        node(ax, 0.7, 1.9 - i * 0.65, lab, r=0.2, size=8, fc=C["paleblue"], ec=C["blue"])
        arrow(ax, (0.92, 1.9 - i * 0.65), (2.1, 1.0), color=C["blue"], lw=0.9, label="$-1$" if i == 0 else None, loff=(0.0, 0.25) if i == 0 else (0, 0), lsize=8.4)
    node(ax, 2.35, 1.0, "$0$", r=0.25, size=9, fc=C["paleverm"], ec=C["verm"])
    for i, lab in enumerate(("$y$", "$y'$", "$\\dots$")):
        node(ax, 4.0, 1.9 - i * 0.65, lab, r=0.2, size=8, fc=C["paleblue"], ec=C["blue"])
        arrow(ax, (2.6, 1.0), (3.78, 1.9 - i * 0.65), color=C["verm"], lw=0.9, label="$0$" if i == 0 else None, loff=(-0.2, 0.18) if i == 0 else (0, 0), lsize=7)
    box(ax, 5.6, 1.6, 1.3, 0.42, "$\\{1,e\\}$, $e^2=e$", size=8, ec=C["ink"])
    box(ax, 5.6, 0.55, 1.3, 0.42, "$\\{1\\}$", size=8.5, ec=C["green"], fc=C["palegreen"])
    arrow(ax, (5.6, 1.38), (5.6, 0.78), color=C["green"], label="$e=1$", loff=(0.45, 0), lsize=7.5)
    T(ax, 5.6, 2.1, "cancellation", size=7, color=C["grey"]) if False else T(ax, 5.6, 0.15, "left or right cancellation", size=7, color=C["grey"])
