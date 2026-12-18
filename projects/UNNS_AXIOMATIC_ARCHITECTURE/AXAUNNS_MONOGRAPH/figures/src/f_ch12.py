from figstyle import *
from fractions import Fraction
import math
import numpy as np
import sympy as sp
from matplotlib.patches import Patch
from f_ch10 import rmult


@fig(91, "finite-closure-tower", "Finite histories stay in the field of their data", "12", "thm:finite-closure",
     "Figure~\\ref{fig:finite-closure-tower} shows the field containing every state of a finite history.",
     "Every state of the history $x_0\\to x_1\\to\\dots\\to x_m$ lies in $\\mathbb Q(x_0,N_1,\\dots,N_m)$, because each step multiplies by a rational function of the label. Example at $k=2$ with $x_0=\\sqrt2$, $N_1=\\sqrt3$, $N_2=\\sqrt5$: $x_1=\\sqrt2(\\sqrt3+1)^2/\\sqrt3\\in\\mathbb Q(\\sqrt2,\\sqrt3)$ has degree at most $4$, and $x_2\\in\\mathbb Q(\\sqrt2,\\sqrt3,\\sqrt5)$ has degree at most $8$ (degrees computed exactly). Only finitely many rational operations are used; no limit is taken.",
     "Theorem on closure of finite histories; exact algebraic computation", h=2.3)
def f091(fig):
    r2, r3, r5 = sp.sqrt(2), sp.sqrt(3), sp.sqrt(5)
    x1 = sp.simplify(r2 * (r3 + 1) ** 2 / r3); x2 = sp.simplify(x1 * (r5 + 1) ** 2 / r5)
    d1 = sp.degree(sp.minimal_polynomial(x1, sp.Symbol("X")), sp.Symbol("X")); d2 = sp.degree(sp.minimal_polynomial(x2, sp.Symbol("X")), sp.Symbol("X"))
    assert d1 <= 4 and d2 <= 8 and d1 == 4
    ax = canvas(fig)
    for i, t in enumerate(("$\\mathbb{Q}(x_0)$", "$\\mathbb{Q}(x_0,N_1)$", "$\\mathbb{Q}(x_0,N_1,N_2)$")):
        box(ax, 0.9 + i * 2.2 if i < 2 else 5.25, 1.55, 1.7 if i < 2 else 1.9, 0.45, t, size=8, ec=C["blue"], fc=C["paleblue"])
    arrow(ax, (1.75, 1.55), (2.35, 1.55), color=C["blue"], kind="line", lw=0.9); arrow(ax, (3.95, 1.55), (4.3, 1.55), color=C["blue"], kind="line", lw=0.9)
    T(ax, 2.05, 1.8, "$\\subseteq$", size=8, color=C["grey"]); T(ax, 4.15, 1.8, "$\\subseteq$", size=8, color=C["grey"])
    for i, (x, t) in enumerate(((0.9, "$x_0$"), (3.1, "$x_1=x_0r_{N_1}$"), (5.25, "$x_2=x_1r_{N_2}$"))):
        T(ax, x, 0.85, t, size=8.2)
    T(ax, 3.15, 0.3, "each step: a rational function of the label over $\\mathbb{Q}$", size=7.5, color=C["grey"])


@fig(92, "transcendental-label-polynomial", "Transcendental label from an algebraic state", "12", "thm:finite-closure",
     "Figure~\\ref{fig:transcendental-label-polynomial} gives the polynomial argument of part (3) of Theorem~\\ref{thm:finite-closure}.",
     "If $x_0$ is algebraic and nonzero and $\\alpha=x_0r_N$ were algebraic, then $N$ would be a root of $x_0(X+1)^k-\\alpha X^{k-1}$, a nonzero polynomial with algebraic coefficients whose coefficient of $X^k$ is $x_0\\neq0$ since $k\\geq2$; so $N$ would be algebraic. Check (exact): $k=2$, $x_0=1$, $N=1$, $\\alpha=4$: $(X+1)^2-4X$ vanishes at $X=1$.",
     "Theorem on closure of finite histories, part (3); exact check", h=2.2)
def f092(fig):
    for k in (2, 3, 4):
        for x0 in (Fraction(1), Fraction(3, 2)):
            for N in (Fraction(1), Fraction(2), Fraction(-3), Fraction(5, 7)):
                al = x0 * rmult(N, k)
                assert x0 * (N + 1) ** k - al * N ** (k - 1) == 0
    ax = canvas(fig)
    items = ["$x_0$ algebraic, $x_0\\neq0$", "$\\alpha=x_0r_N$ algebraic?", "$N$ root of $x_0(X+1)^k-\\alpha X^{k-1}$", "leading coefficient $x_0\\neq0$ ($k\\geq2$)", "$N$ algebraic: contradiction"]
    pos = [(1.0, 1.7), (3.15, 1.7), (5.2, 1.7), (2.1, 0.6), (4.4, 0.6)]
    for (x, y), t in zip(pos, items):
        box(ax, x, y, 1.9, 0.55, t, size=6.6, ec=C["blue"] if "contra" not in t else C["verm"], fc="white" if "contra" not in t else C["paleverm"])
    arrow(ax, (1.95, 1.7), (2.2, 1.7), color=C["blue"], head=5); arrow(ax, (4.1, 1.7), (4.25, 1.7), color=C["blue"], head=5)
    arrow(ax, (5.2, 1.42), (4.4, 0.88), color=C["blue"], head=6, rad=0.0); arrow(ax, (3.05, 0.6), (3.45, 0.6), color=C["blue"], head=5)
    arrow(ax, (5.0, 1.42), (2.3, 0.88), color=C["grey"], kind="dashed", lw=0.7, head=0) if False else None


@fig(93, "indeterminate-factorization", "Adjoining an indeterminate", "12", "thm:purely-transcendental",
     "Figure~\\ref{fig:indeterminate-factorization} decomposes an element of $\\mathbb Q(t)^\\times$ and reads off its power-class coordinates.",
     "Every $f\\in F(t)^\\times$ is uniquely $c\\prod_PP^{n_P}$ with $c\\in F^\\times$ and $P$ monic irreducible. Modulo $k$-th powers the class is $(c\\,(F^\\times)^k;\\ n_P\\bmod k)$: the base class plus independent coordinates in $\\mathbb Z/k\\mathbb Z$, one for each $P$. Example $F=\\mathbb Q$, $k=2$: $f=12\\,t^2(t+1)^3/(t^2+1)$ has base class $12\\equiv3$ (mod squares) and coordinates $0,1,1$ at $t,\\ t+1,\\ t^2+1$. The base group embeds injectively.",
     "Theorem on purely transcendental extensions; exact factorization", h=2.4)
def f093(fig):
    t = sp.symbols("t")
    f = 12 * t ** 2 * (t + 1) ** 3 / (t ** 2 + 1)
    num, den = sp.fraction(sp.together(f))
    fl_n = sp.factor_list(num); fl_d = sp.factor_list(den)
    exps = {}
    for p, e in fl_n[1]: exps[sp.expand(p)] = exps.get(sp.expand(p), 0) + e
    for p, e in fl_d[1]: exps[sp.expand(p)] = exps.get(sp.expand(p), 0) - e
    c = sp.Rational(fl_n[0], fl_d[0])
    assert c == 12 and exps == {t: 2, t + 1: 3, t ** 2 + 1: -1}
    assert sp.factorint(12) == {2: 2, 3: 1}  # squarefree part 3
    ax = canvas(fig)
    T(ax, 0.3, 2.0, "$f=12\\cdot t^{2}\\cdot(t+1)^{3}\\cdot(t^{2}+1)^{-1}$", size=8.5, ha="left")
    cols = [("$c=12$", "base $F^\\times/(F^\\times)^2$", "class of $3$", C["green"]), ("$t$", "$n=2$", "$0$", C["blue"]), ("$t+1$", "$n=3$", "$1$", C["blue"]), ("$t^2+1$", "$n=-1$", "$1$", C["blue"])]
    for i, (a, b, d, col) in enumerate(cols):
        x = 0.9 + i * 1.5
        box(ax, x, 1.3, 1.3, 0.42, a, size=8.2, ec=col); T(ax, x, 0.85, b, size=6.8, color=C["grey"]); T(ax, x, 0.45, d, size=8.5, color=C["verm"])
    T(ax, 6.0, 1.3, "", size=1)
    T(ax, 0.15, 0.45, "", size=1); T(ax, 6.05, 0.45, "$\\bmod2$", size=7, color=C["grey"]) if False else None


@fig(94, "abstract-versus-relative", "Abstract isomorphism versus retained coordinates", "12", "cor:abstract-relative",
     "Figure~\\ref{fig:abstract-versus-relative} aligns the power-class groups of $\\mathbb Q$ and $\\mathbb Q(t)$.",
     "Both $\\mathbb Q^\\times/(\\mathbb Q^\\times)^k$ and $\\mathbb Q(t)^\\times/(\\mathbb Q(t)^\\times)^k$ are abstractly $\\mathbb Z/\\gcd(2,k)\\oplus\\bigoplus_{n\\geq1}\\mathbb Z/k$. Over the embedded $\\mathbb Q$ the inclusion is injective and its cokernel is a countable direct sum of copies of $\\mathbb Z/k$ (new coordinates, shaded). The comparison concerns these two fields only; it is not claimed that arbitrary fields share an abstract group.",
     "Corollary on abstract isomorphism versus relative gain", h=3.1)
def f094(fig):
    ax = canvas(fig)
    T(ax, 1.4, 2.85, "$\\mathbb{Q}^\\times/(\\mathbb{Q}^\\times)^k$", size=8.5); T(ax, 4.7, 2.85, "$\\mathbb{Q}(t)^\\times/(\\mathbb{Q}(t)^\\times)^k$", size=8.5)
    left = ["sign: $\\mathbb{Z}/\\gcd(2,k)$", "$p=2$: $\\mathbb{Z}/k$", "$p=3$: $\\mathbb{Z}/k$", "$p=5$: $\\mathbb{Z}/k$", "$\\dots$"]
    for i, t in enumerate(left):
        box(ax, 1.4, 2.4 - i * 0.36, 2.0, 0.28, t, size=7, ec=C["blue"])
    box(ax, 4.7, 2.28, 2.6, 0.52, "base classes of $\\mathbb{Q}^\\times$\n(sign, primes): embedded", size=6.8, ec=C["blue"])
    for i, t in enumerate(["$P=t$: $\\mathbb{Z}/k$", "$P=t+1$: $\\mathbb{Z}/k$", "$P=t^2+1$: $\\mathbb{Z}/k$", "$\\dots$"]):
        box(ax, 4.7, 1.8 - i * 0.36, 2.0, 0.28, t, size=7, ec=C["orange"], fc=C["paleorange"])
    arrow(ax, (2.45, 2.4), (3.4, 2.3), color=C["blue"], label="injective", loff=(0, 0.17), lsize=7)
    T(ax, 3.15, 0.15, "abstractly isomorphic; cokernel $\\bigoplus\\mathbb{Z}/k$ (shaded)", size=7.4, color=C["grey"])


@fig(95, "real-multiplier-ranges", "Real multipliers by parity", "12", "thm:atlas",
     "Figure~\\ref{fig:real-multiplier-ranges} plots the real multiplier $r_k(N)=(N+1)^k/N^{k-1}$ for $k=2$ and $k=3$.",
     "Real multipliers $r_k(N)$ for $k=2$ (left) and $k=3$ (right) on $N<-1$, $-1<N<0$ and $N>0$; the labels $N=0,-1$ are excluded and $N=0$ is a vertical asymptote. On $N>0$ the minimum is $c_k=k^k/(k-1)^{k-1}$ at $N=k-1$ ($c_2=4$, $c_3=27/4$). For even $k$ the range is $(-\\infty,0)\\cup[c_k,\\infty)$, so two steps are needed in general (directed diameter $2$); for odd $k$ the range is all of $\\mathbb R^\\times$ (diameter $1$). The vertical axis is clipped.",
     "Theorem on the atlas of fields, part (3); exact minimum", h=2.6)
def f095(fig):
    for k in (2, 3):
        assert rmult(k - 1, k) == Fraction(k ** k, (k - 1) ** (k - 1))
        ck = rmult(k - 1, k)
        assert all(rmult(Fraction(j, 10), k) >= ck for j in range(1, 400))
    for k, x0 in ((2, 0.07), (3, 0.57)):
        ax = axes(fig, [x0, 0.17, 0.4, 0.74])
        r = lambda N: (N + 1) ** k / N ** (k - 1)
        for lo, hi in ((-8, -1.0), (-1.0, 0.0), (0.0, 8)):
            N = np.linspace(lo, hi, 4000)[1:-1]
            y = r(N)
            y = np.where(np.abs(y) > 25, np.nan, y)
            ax.plot(N, y, color=C["blue"] if lo >= 0 else C["verm"] if hi <= -1 else C["green"], lw=1.1)
        ck = k ** k / (k - 1) ** (k - 1)
        ax.axhline(ck, color=C["grey"], lw=0.7, ls="--"); ax.axvline(0, color=C["grey"], lw=0.7, ls=":"); ax.axvline(-1, color=C["grey"], lw=0.7, ls=":")
        ax.plot([k - 1], [ck], "o", color=C["blue"], ms=4); ax.text(k - 1 + 0.4, ck + 1.0, "$c_%d=%s$" % (k, {2: "4", 3: "27/4"}[k]), fontsize=7)
        ax.set_ylim(-25, 25); ax.set_xlim(-8, 8); ax.set_title("$k=%d$" % k, fontsize=8); ax.set_xlabel("$N$", fontsize=8)
        if k == 2: ax.set_ylabel("$r_k(N)$", fontsize=8)


@fig(96, "closure-blindness", "Algebraic-closure blindness", "12", "thm:atlas",
     "Figure~\\ref{fig:closure-blindness} contrasts $\\overline{\\mathbb Q}$ and $\\mathbb C$ as carriers.",
     "The fields $\\overline{\\mathbb Q}$ (countable, transcendence degree $0$ over $\\mathbb Q$) and $\\mathbb C$ (cardinality of the continuum, transcendence degree of the continuum) both have the trivial power-class group, hence the same trivial universal representation and directed diameter $1$: every $y\\neq0$ is a multiplier. Example $k=2$: $y=2=r_N$ for $N=i$, since $(X+1)^2-2X=X^2+1$. The comparison concerns this representation only and does not say the two fields are equivalent.",
     "Theorem on the atlas of fields, parts (1),(2),(5); exact example", h=2.5)
def f096(fig):
    N = 1j
    assert abs((N + 1) ** 2 / N - 2) < 1e-12
    x = sp.symbols("X"); assert sp.expand((x + 1) ** 2 - 2 * x) == x ** 2 + 1
    ax = canvas(fig)
    box(ax, 1.5, 1.4, 2.3, 1.45, "$\\overline{\\mathbb{Q}}$\ncountable\ntrdeg $0$ over $\\mathbb{Q}$", size=7.8, ec=C["blue"], fc=C["paleblue"]); box(ax, 4.8, 1.4, 2.3, 1.45, "$\\mathbb{C}$\ncontinuum\ntrdeg continuum", size=7.8, ec=C["orange"], fc=C["paleorange"])
    box(ax, 3.15, 0.35, 5.0, 0.42, "$F^\\times/(F^\\times)^k=1$;  every $y\\neq0$ is a multiplier;  diameter $1$", size=7.5, ec=C["green"], fc=C["palegreen"])
    arrow(ax, (1.7, 0.7), (2.0, 0.58), color=C["green"], head=5, kind="line") if False else None
    arrow(ax, (1.5, 0.66), (1.5, 0.56), color=C["green"], head=4); arrow(ax, (4.8, 0.66), (4.8, 0.56), color=C["green"], head=4)
    T(ax, 3.15, 1.4, "same\nrepresentation", size=7, color=C["grey"])
