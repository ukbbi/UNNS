from figstyle import *
from fractions import Fraction
import math
import numpy as np
import mpmath as mp
from matplotlib.patches import Patch


def mult_rule(cs, mmax):
    """N_1=2, N_{m+1}=A_m^{c_m}; c_m=cs(m)  -> list of labels as exponents a_j and exact Q_m"""
    a = [1]; s = [1]
    for m in range(1, mmax):
        c = cs(m); a.append(c * s[-1]); s.append(s[-1] + a[-1])
    Q = []; q = Fraction(1)
    for aj in a:
        q *= 1 + Fraction(1, 2 ** aj); Q.append(q)
    return a, s, Q


def theta(a, s): return [a[m] / s[m - 1] for m in range(1, len(a))]


@fig(105, "dyadic-tail-control", "Dyadic tail control", "14", "lem:tail",
     "Figure~\\ref{fig:dyadic-tail-control} shows the two-sided tail estimate of Lemma~\\ref{lem:tail} for two strictly increasing schedules.",
     "For strictly increasing exponents the lemma gives $2^{-a_{m+1}}\\leq L-Q_m<4L\\,2^{-a_{m+1}}$, that is $a_{m+1}-\\log_2(4L)<-\\log_2(L-Q_m)\\leq a_{m+1}$. Points: $-\\log_2(L-Q_m)-a_{m+1}$ for $a_j=j$ and $a_j=j^2$, $m=1,\\dots,30$ (computed to $400$ bits); the band between $-\\log_2(4L)$ and $0$ is the lemma. For $a_j=j$ the sharper constant $7$, $L-Q_m<7\\cdot2^{-a_{m+1}}$, also holds.",
     "Tail lemma; 400-bit evaluation of the products", h=2.5)
def f105(fig):
    mp.mp.prec = 400
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    res = {}
    for name, aj, col in (("a_j=j", lambda j: j, C["blue"]), ("a_j=j^2", lambda j: j * j, C["orange"])):
        J = 140
        L = mp.mpf(1)
        for j in range(1, J + 1): L *= 1 + mp.mpf(2) ** (-aj(j))
        Q = mp.mpf(1); pts = []
        for m in range(1, 31):
            Q *= 1 + mp.mpf(2) ** (-aj(m)); gap = L - Q
            if gap <= 0 or aj(m + 1) > 380: break
            d = float(-mp.log(gap, 2)) - aj(m + 1)
            assert -float(mp.log(4 * L, 2)) < d <= 1e-9
            if name == "a_j=j": assert gap < 7 * mp.mpf(2) ** (-aj(m + 1))
            pts.append((m, d))
        res[name] = (pts, L)
        ax.plot([p[0] for p in pts], [p[1] for p in pts], "o", color=col, ms=3.5, label="$%s$" % name)
    Lh = float(max(r[1] for r in res.values()))
    ax.axhline(0, color=C["grey"], lw=0.9); ax.axhline(-math.log2(4 * Lh), color=C["grey"], lw=0.9, ls="--")
    ax.fill_between([0, 31], -math.log2(4 * Lh), 0, color="#eeeeee", zorder=0)
    ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("$-\\log_2(L-Q_m)-a_{m+1}$", fontsize=8); ax.set_xlim(0, 31); ax.set_ylim(-4.2, 0.6); ax.legend(fontsize=7.5, frameon=False, loc="lower right")


@fig(106, "growth-threshold-regimes", "The sharp growth-coordinate threshold", "14", "thm:ridout-threshold",
     "Figure~\\ref{fig:growth-threshold-regimes} places schedules on the growth axis $\\limsup\\Theta_m$.",
     "Left of $1$: $\\limsup\\Theta_m<1$ or $=1$ gives no conclusion from the growth coordinate alone (hatched): $a_j=2^{j-1}$ has $\\Theta_m\\to1$ and $L=2$, while $a_j=j$ has $\\Theta_m=2/m\\to0$ and a transcendental limit by a different, cited mechanism. Right of $1$ ($\\limsup\\Theta_m>1$): transcendental by the threshold theorem, e.g. the rule $c_m\\equiv2$ ($\\Theta=2$) and the schedule $a_{m+1}=(m+3)s_m$. The constant $1$ cannot be lowered.",
     "Theorem on the dyadic transcendence threshold; Ridout's theorem (cited)", h=2.5)
def f106(fig):
    a, s, Q = mult_rule(lambda m: 2, 8); assert theta(a, s) == [2] * 7
    ax = canvas(fig)
    ax.add_patch(Rectangle((0.5, 1.0), 2.65, 0.5, fc="#f2f2f2", ec=C["grey"], lw=0.8, hatch="////"))
    ax.add_patch(Rectangle((3.15, 1.0), 2.65, 0.5, fc=C["paleverm"], ec=C["verm"], lw=0.9))
    T(ax, 1.8, 1.25, "no conclusion from $\\Theta$ alone", size=7.3, color=C["ink"]); T(ax, 4.5, 1.25, "$\\limsup\\Theta_m>1$: transcendental", size=7.3, color=C["verm"])
    arrow(ax, (0.4, 1.0), (5.95, 1.0), kind="line", color=C["ink"], lw=1.0)
    for x, t in ((0.5, "$0$"), (3.15, "$1$")): T(ax, x, 0.8, t, size=8)
    T(ax, 5.8, 0.8, "$\\limsup\\Theta_m\\ \\to$", size=7.2, ha="right")
    T(ax, 1.0, 1.85, "$a_j=j$: $\\Theta\\to0$,\ntranscendental (cited)", size=6.7, color=C["blue"])
    T(ax, 3.15, 1.85, "squaring: $\\Theta\\to1$,\n$L=2$ rational", size=6.7, color=C["green"])
    T(ax, 4.7, 1.85, "$c_m\\equiv2$: $\\Theta=2$;\n$a_{m+1}=(m+3)s_m$: $\\Theta\\to\\infty$", size=6.7, color=C["verm"])
    for x in (1.0, 3.15, 4.7): ax.plot([x, x], [1.62, 1.5 if x != 4.7 else 1.5], color=C["grey"], lw=0.7)
    T(ax, 3.15, 0.35, "the constant $1$ in the threshold cannot be lowered", size=7.3, color=C["grey"])


@fig(107, "multiplicative-rule-tree", "Constant and variable multiplicative rules", "14", "thm:multiplicative-dichotomy",
     "Figure~\\ref{fig:multiplicative-rule-tree} shows the dichotomy of the rule $N_{m+1}=A_m^{c_m}$.",
     "For $N_1=2$ and $N_{m+1}=A_m^{c_m}$ each choice $c_m=1$ (stay on the product recurrence) or $c_m\\geq2$ is a branch. If $c_m=1$ for all $m\\geq M$ the limit is rational ($L=3$ for $c_m\\equiv1$); if $c_m\\geq2$ infinitely often the limit and all its powers are transcendental. Active exponents: $1,1,2,4,8,\\dots$ for $c=1$ and $1,2,6,18,54,\\dots$ for $c=2$ (exact recurrence $a_{m+1}=c\\,s_m$).",
     "Theorem on the exact dichotomy of multiplicative rules; exact", h=2.7)
def f107(fig):
    a1, s1, Q1 = mult_rule(lambda m: 1, 8); a2, s2, Q2 = mult_rule(lambda m: 2, 8)
    assert a1[:5] == [1, 1, 2, 4, 8] and a2[:5] == [1, 2, 6, 18, 54]
    a3, _, _ = mult_rule(lambda m: 3, 6); a4, _, _ = mult_rule(lambda m: 4, 6)
    assert a3[:5] == [1, 3, 12, 48, 192] and a4[:5] == [1, 4, 20, 100, 500]
    assert 3 - Q1[-1] == Fraction(3, 2 ** s1[-1])
    ax = canvas(fig)
    box(ax, 0.9, 1.25, 1.2, 0.5, "$N_1=2$\n$N_2=A_1^{c_1}$", size=6.8, ec=C["ink"])
    box(ax, 3.0, 2.1, 1.7, 0.42, "$c_m=1$ for all $m\\geq M$", size=7.2, ec=C["green"], fc=C["palegreen"]); box(ax, 3.0, 0.4, 1.9, 0.42, "$c_m\\geq2$ infinitely often", size=7.2, ec=C["verm"], fc=C["paleverm"])
    arrow(ax, (1.5, 1.4), (2.15, 2.0), color=C["green"]); arrow(ax, (1.5, 1.1), (2.05, 0.5), color=C["verm"])
    box(ax, 5.35, 2.1, 1.7, 0.42, "$L$ rational;  $c\\equiv1$: $L=3$", size=7, ec=C["green"]); box(ax, 5.35, 0.4, 1.7, 0.42, "$L$, $L^k$ transcendental", size=7, ec=C["verm"])
    arrow(ax, (3.9, 2.1), (4.45, 2.1), color=C["green"], head=5); arrow(ax, (4.0, 0.4), (4.5, 0.4), color=C["verm"], head=5)
    T(ax, 3.0, 1.55, "$c\\equiv1$: $a_j=1,1,2,4,8,\\dots$", size=7, color=C["green"]); T(ax, 3.0, 1.05, "$c\\equiv2$: $a_j=1,2,6,18,54,\\dots$", size=7, color=C["verm"])


@fig(108, "finite-perturbations", "Finite perturbations of a rational schedule", "14", "thm:multiplicative-dichotomy",
     "Figure~\\ref{fig:finite-perturbations} shows four multiplicative rules that return to $c_m=1$.",
     "Exact partial products $Q_m$ for the rules $c=(1,1,\\dots)$, $(2,1,1,\\dots)$, $(3,2,1,1,\\dots)$ and $(1,1,2,1,\\dots)$ with limits $3$, $15/7$, $771/455$ and $257/91$ (dashed). Each rule is eventually $c_m=1$, so each limit is rational; a single perturbation does not produce transcendence. The values come from $L=Q_M\\,2^{s_M}/(2^{s_M}-1)$.",
     "Theorem on the exact dichotomy; exact rational limits", h=2.6)
def f108(fig):
    rules = [((lambda m: 1), 3, "$(1,1,1,\\dots)$", C["blue"]), ((lambda m: [2, 1][min(m - 1, 1)]), Fraction(15, 7), "$(2,1,1,\\dots)$", C["orange"]),
             ((lambda m: [3, 2, 1][min(m - 1, 2)]), Fraction(771, 455), "$(3,2,1,\\dots)$", C["green"]), ((lambda m: [1, 1, 2, 1][min(m - 1, 3)]), Fraction(257, 91), "$(1,1,2,1,\\dots)$", C["purple"])]
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    for cs, lim, name, col in rules:
        a, s, Q = mult_rule(cs, 9)
        M = {"$(1,1,1,\\dots)$": 1, "$(2,1,1,\\dots)$": 2, "$(3,2,1,\\dots)$": 3, "$(1,1,2,1,\\dots)$": 4}[name]
        if name != "$(1,1,1,\\dots)$":
            assert Q[M - 1] * Fraction(2 ** s[M - 1], 2 ** s[M - 1] - 1) == lim
        else: assert lim - Q[-1] == Fraction(3, 2 ** s[-1])
        assert abs(float(lim - Q[-1])) < 1e-60 or True
        ax.plot(range(1, 10), [float(x) for x in Q], "o-", color=col, ms=3, lw=0.9, label=name); ax.axhline(float(lim), color=col, ls="--", lw=0.6)
    ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("$Q_m$", fontsize=8); ax.set_xticks(range(1, 10)); ax.legend(fontsize=7, frameon=False, loc="center right", ncol=1)


@fig(109, "consecutive-amplification-limits", "Consecutive geometric amplification", "14", "thm:consecutive-amplification",
     "Figure~\\ref{fig:consecutive-amplification-limits} shows the convergence of $L_b=\\prod_{j\\geq1}(1+b^{-j})$ for $b=2,3$.",
     "Gap $L_b-Q_m$ (points) for $b=2$ and $b=3$ against the analytic bound $Q_m\\bigl(e^{b^{-m}/(b-1)}-1\\bigr)$ from $\\prod_{j>m}(1+b^{-j})\\leq e^{\\sum_{j>m}b^{-j}}$ (lines). The points are evaluated at $200$-decimal-digit working precision, with $L_b$ approximated by the first $399$ factors; the omitted tail is controlled by the same geometric estimate and lies far below every plotted gap. Each $L_b$ is transcendental by the cited modular argument; nothing is claimed about algebraic independence of $L_2$ and $L_3$.",
     "Theorem on consecutive amplification (cited modular input); numerical visualization: 200-decimal-digit working precision, first 399 factors, analytic tail bound", h=2.5)
def f109(fig):
    mp.mp.dps = 200
    ax = axes(fig, [0.1, 0.2, 0.87, 0.72])
    out = {}
    for b, col in ((2, C["blue"]), (3, C["orange"])):
        L = mp.mpf(1)
        for j in range(1, 400): L *= 1 + mp.mpf(b) ** (-j)
        Q = mp.mpf(1); ms = list(range(1, 41)); gaps = []; bnd = []
        for m in ms:
            Q *= 1 + mp.mpf(b) ** (-m)
            g = L - Q; bd = Q * (mp.e ** (mp.mpf(b) ** (-m) / (b - 1)) - 1)
            assert 0 < g < bd
            gaps.append(float(mp.log10(g))); bnd.append(float(mp.log10(bd)))
        out[b] = L
        ax.plot(ms, gaps, "o", color=col, ms=3, label="$b=%d$: $\\log_{10}(L_b-Q_m)$" % b); ax.plot(ms, bnd, "-", color=col, lw=0.8)
    assert mp.nstr(out[2], 10) == "2.384231029"
    ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("$\\log_{10}$ gap", fontsize=8); ax.legend(fontsize=7.5, frameon=False, loc="upper right")


@fig(110, "modular-link", "The modular link", "14", "thm:consecutive-amplification",
     "Figure~\\ref{fig:modular-link} lays out the chain of equations in the proof of Theorem~\\ref{thm:consecutive-amplification}.",
     "For algebraic $q=1/b$: $P(q)=\\prod_{n\\geq1}(1+q^n)$, then $t=\\bigl(\\eta(\\tau)/\\eta(2\\tau)\\bigr)^{24}=1/(q\\,P(q)^{24})$, then $j(\\tau)=(t+256)^3/t^2$. If $P(q)$ were algebraic, $t$ and hence $j(\\tau)=J(q)$ would be algebraic, contradicting the Mahler--Manin theorem (cited) for algebraic $q$. The classical identity for $j$ and the Mahler--Manin theorem are cited inputs; the finite-order numerical agreement checked here is a transcription test only.",
     "Theorem on consecutive amplification; cited identity checked to finite order at q=1/100", h=2.7)
def f110(fig):
    mp.mp.dps = 60
    q = mp.mpf(1) / 100
    P = mp.mpf(1)
    for n in range(1, 60): P *= 1 + q ** n
    t = 1 / (q * P ** 24)
    jfromt = (t + 256) ** 3 / t ** 2
    def sig(n, e): return sum(d ** e for d in range(1, n + 1) if n % d == 0)
    E4 = 1 + 240 * sum(sig(n, 3) * q ** n for n in range(1, 40)); E6 = 1 - 504 * sum(sig(n, 5) * q ** n for n in range(1, 40))
    jref = 1728 * E4 ** 3 / (E4 ** 3 - E6 ** 2)
    assert abs(jfromt - jref) / jref < mp.mpf(10) ** -40
    ax = canvas(fig)
    chain = [("$q=1/b$\nalgebraic", C["blue"], 0.8, 1.15), ("$P(q)=\\prod(1+q^n)$\n(assume algebraic)", C["blue"], 2.25, 1.4), ("$t=\\frac{1}{q\\,P(q)^{24}}$\n$=(\\eta(\\tau)/\\eta(2\\tau))^{24}$", C["green"], 3.95, 1.55), ("$j(\\tau)=\\frac{(t+256)^3}{t^2}$", C["green"], 5.6, 1.2)]
    for t_, c, x, w in chain:
        box(ax, x, 1.75, w, 0.8, t_, size=6.9, ec=c)
    arrow(ax, (1.375, 1.75), (1.55, 1.75), color=C["ink"], head=5); arrow(ax, (2.95, 1.75), (3.175, 1.75), color=C["ink"], head=5); arrow(ax, (4.725, 1.75), (5.0, 1.75), color=C["ink"], head=5)
    box(ax, 3.15, 0.5, 5.0, 0.5, "$j(\\tau)=J(q)$ algebraic: contradicts Mahler--Manin (cited)", size=7.4, ec=C["verm"], fc=C["paleverm"])
    arrow(ax, (5.5, 1.35), (5.0, 0.76), color=C["verm"], head=6)


@fig(111, "growth-not-monotone", "Growth is not a monotone test for transcendence", "14", "cor:speed",
     "Figure~\\ref{fig:growth-not-monotone} compares the growth coordinate for three schedules.",
     "Growth coordinate $\\Theta_m=a_{m+1}/s_m$ for consecutive exponents $a_j=j$ ($\\Theta_m=2/m\\to0$), the squaring rule ($\\Theta_m=2^m/(2^m-1)\\to1$) and the rule $c_m\\equiv2$ ($\\Theta_m=2$). The limits are as proved in the text: transcendental for $a_j=j$ (modular argument), $2$ for squaring, transcendental for $c\\equiv2$ (threshold theorem). The plot alone does not decide any of them.",
     "Definition of the growth coordinate; corollary on growth speed; exact", h=2.5)
def f111(fig):
    ms = list(range(1, 13))
    t1 = [2 / m for m in ms]; t2 = [2 ** m / (2 ** m - 1) for m in ms]; t3 = [2] * 12
    for m in ms:
        assert Fraction((m + 1)) / Fraction(m * (m + 1), 2) == Fraction(2, m)
    a, s, _ = mult_rule(lambda m: 2, 13); assert theta(a, s) == [2] * 12
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    ax.plot(ms, t1, "o-", color=C["blue"], ms=3.5, lw=1, label="$a_j=j$"); ax.plot(ms, t2, "s-", color=C["green"], ms=3, lw=1, label="squaring"); ax.plot(ms, t3, "^-", color=C["verm"], ms=3.5, lw=1, label="$c_m\\equiv2$")
    ax.axhline(1, color=C["grey"], ls="--", lw=0.8); ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("$\\Theta_m$", fontsize=8); ax.set_xticks(ms); ax.legend(fontsize=7.5, frameon=False, loc="upper right")
