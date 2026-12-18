from figstyle import *
from fractions import Fraction
import math
import numpy as np
import mpmath as mp
from matplotlib.patches import Patch
from f_ch10 import v2, rmult


def sim(x0, labels, k):
    x = Fraction(x0); out = [x]
    for N in labels:
        N = Fraction(N); assert N != 0 and N != -1
        q = x / N ** (k - 1); assert q.denominator == 1, (x, N)
        x = x * rmult(N, k); out.append(x)
    return out


@fig(97, "raw-versus-normalized", "Raw state versus normalized state", "13", "eq:endpoint",
     "Figure~\\ref{fig:raw-versus-normalized} follows one marked history and its normalized states.",
     "History at $k=2$ from $x_0=1$ with padding steps (label $1$) and active labels $2$ and $4$. Top: raw states $1,4,18,72,450$. Bottom: normalized states $x/(PA_m)=Q_m^k$, which equal $1,1,9/4,9/4,225/64$. At the end $P=x_0\\cdot r_1r_1=16$, $A_2=8$, $Q_2=15/8$ and $x=PA_2Q_2^2=450$. Padding changes the raw state but not the normalized one.",
     "Normalized states and the endpoint identity; exact k=2", h=2.7)
def f097(fig):
    k = 2
    labs = [1, 2, 1, 4]; st = sim(1, labs, k)
    assert st == [1, 4, 18, 72, 450]
    P = Fraction(1); A = Fraction(1); Q = Fraction(1); norm = []
    for x, N in zip(st, labs):
        pass
    P = Fraction(1); A = Fraction(1); Q = Fraction(1); norm = [Fraction(1)]
    for N in labs:
        if N == 1: P *= rmult(1, k)
        else: A *= N; Q *= (1 + Fraction(1, N))
        norm.append(Q ** k)
    assert norm == [1, 1, Fraction(9, 4), Fraction(9, 4), Fraction(225, 64)]
    assert P == 16 and A == 8 and Q == Fraction(15, 8) and P * A * Q ** k == 450
    ax = canvas(fig)
    T(ax, 0.15, 2.2, "raw", size=8, ha="left", color=C["blue"]); T(ax, 0.15, 0.95, "normalized", size=8, ha="left", color=C["verm"])
    kinds = ["pad $N=1$", "active $N=2$", "pad $N=1$", "active $N=4$"]
    for i, x in enumerate(st):
        X = 1.4 + i * 1.07
        box(ax, X, 2.2, 0.8, 0.4, "$%d$" % x, size=8.5, ec=C["blue"], fc=C["paleblue"])
        n = norm[i]
        box(ax, X, 0.95, 0.8, 0.4, "$%s$" % (str(n.numerator) if n.denominator == 1 else "%d/%d" % (n.numerator, n.denominator)), size=8, ec=C["verm"], fc=C["paleverm"] if i in (0, 1, 2, 3, 4) and (i == 0 or labs[i - 1] != 1) else "white")
        if i < 4:
            arrow(ax, (X + 0.42, 2.2), (X + 0.65, 2.2), color=C["blue"], head=6)
            T(ax, X + 0.53, 1.72, kinds[i], size=6.0, color=C["grey"])
            arrow(ax, (X + 0.47, 0.95), (X + 0.6, 0.95), color=C["verm"], head=5)
    T(ax, 3.9, 0.3, "$x_m=P\\,A_m\\,Q_m^{\\,2}$,  $P=16$,  $A=8$,  $Q=15/8$", size=7.8, color=C["grey"])


@fig(98, "active-schedule-embedding", "Embedding an active schedule by admissible preparation", "13", "thm:schedule-embedding",
     "Figure~\\ref{fig:active-schedule-embedding} shows preparation by label-$1$ steps for a dyadic schedule and by divisibility reachability for a general label.",
     "At $k=3$ from the state $1=2^0\\cdot1^3$. Dyadic schedule $(a_j)=(1,2)$: the label $2$ needs $v\\geq(k-1)a_1=2$, so one label-$1$ step ($v:0\\to3$) prepares it, giving $54=2^1\\cdot3^3$; the label $4$ needs $v\\geq4$, so one more label-$1$ step ($v:1\\to4$) gives $432$, and the label $4$ gives $3375=15^3$. Non-dyadic label $N=3$ needs $9\\mid x$: label $1$ gives $8$, label $2=p-1$ gives $54$, and then $N=3$ is admissible and gives $384$.",
     "Theorems on dyadic realization, divisibility reachability and schedule embedding; exact k=3", h=2.9)
def f098(fig):
    k = 3
    st = sim(1, [1, 2, 1, 4], k); assert st == [1, 8, 54, 432, 3375] and st[2] == 2 * 27 and st[3] == 16 * 27 and st[4] == 15 ** 3
    assert v2(st[1]) == 3 and v2(st[2]) == 1 and v2(st[3]) == 4 and v2(st[4]) == 0
    st2 = sim(1, [1, 2, 3], k); assert st2 == [1, 8, 54, 384] and 54 % 9 == 0
    ax = canvas(fig)
    T(ax, 0.1, 2.5, "dyadic", size=8, ha="left", color=C["blue"]); T(ax, 0.1, 1.1, "general", size=8, ha="left", color=C["orange"])
    labs = ["pad $1$", "act. $2$", "pad $1$", "act. $4$"]
    for i, x in enumerate(st):
        X = 1.4 + i * 1.07
        box(ax, X, 2.5, 0.8, 0.4, "$%d$" % x, size=8, ec=C["blue"], fc=C["paleblue"] if i in (2, 4) else "white")
        T(ax, X, 2.1, "$v=%d$" % v2(x), size=6.8, color=C["grey"])
        if i < 4: arrow(ax, (X + 0.42, 2.5), (X + 0.65, 2.5), color=C["blue"], head=5); T(ax, X + 0.53, 2.85, labs[i], size=6.0, color=C["grey"])
    labs2 = ["pad $1$", "pad $p-1=2$", "act. $3$"]
    for i, x in enumerate(st2):
        X = 1.4 + i * 1.4
        box(ax, X, 1.1, 0.8, 0.4, "$%d$" % x, size=8, ec=C["orange"], fc=C["paleorange"] if i == 3 else "white")
        if i < 3: arrow(ax, (X + 0.42, 1.1), (X + 0.98, 1.1), color=C["orange"], head=5); T(ax, X + 0.7, 1.45, labs2[i], size=6.3, color=C["grey"])
    T(ax, 3.15, 0.45, "need $N^{k-1}=9\\mid x$: reached at $54$, then $54\\perp_33=384$", size=7.3, color=C["grey"])


@fig(99, "strict-greedy-expansion", "The strict greedy dyadic expansion", "13", "thm:every-real",
     "Figure~\\ref{fig:strict-greedy-expansion} computes the strict greedy expansion of $3/2$.",
     "Strict rule: $a_j=\\min\\{a\\geq1:1+2^{-a}<r_{j-1}\\}$, $r_j=r_{j-1}/(1+2^{-a_j})$. For $r_0=3/2$ the exponents are $2,3,4,8,16,\\dots$ and the residuals $6/5,16/15,256/255,65536/65535,\\dots$ decrease strictly to $1$ without terminating. The non-strict rule would stop at once with $3/2=1+2^{-1}$; the two conventions are kept separate here.",
     "Theorem on dyadic product expansion; remark on terminating expansions; exact", h=2.8)
def f099(fig):
    r = Fraction(3, 2); rows = []
    for j in range(1, 7):
        a = 1
        while not (1 + Fraction(1, 2 ** a) < r): a += 1
        rn = r / (1 + Fraction(1, 2 ** a)); assert 1 < rn < r
        rows.append((r, a, rn)); r = rn
    assert [a for _, a, _ in rows] == [2, 3, 4, 8, 16, 32]
    assert [rn for _, _, rn in rows][:4] == [Fraction(6, 5), Fraction(16, 15), Fraction(256, 255), Fraction(65536, 65535)]
    ax = canvas(fig)
    for x, t in ((0.9, "$r_{j-1}$"), (2.55, "chosen $a_j$"), (4.2, "$1+2^{-a_j}$"), (5.65, "$r_j$")): T(ax, x, 2.6, t, size=7.5, color=C["grey"])
    for i, (r0, a, rn) in enumerate(rows):
        y = 2.2 - i * 0.37
        fmt = lambda q: "$%d/%d$" % (q.numerator, q.denominator) if len(str(q.denominator)) < 5 else "$1+\\frac{1}{%d}$" % (q.numerator - q.denominator) if q.numerator - q.denominator == 1 else "$1+\\frac{1}{%d}$" % ((q.denominator) // (q.numerator - q.denominator)) if False else "$1+\\frac{1}{%d}$" % (q.denominator) if False else "$1+2^{-%d}\\cdot\\cdots$"
        def f2(q):
            d = q.numerator - q.denominator
            e = q.numerator.bit_length() - 1
            if q.numerator == 2 ** e and e >= 8 and d == 1: return "$2^{%d}/(2^{%d}-1)$" % (e, e)
            return "$%d/%d$" % (q.numerator, q.denominator) if q.denominator < 100000 and q.numerator < 100000 else "$%d/%d$" % (q.numerator, q.denominator)
        T(ax, 0.9, y, f2(r0), size=7.2); T(ax, 2.55, y, "$a_%d=%d$" % (i + 1, a), size=7.5, color=C["blue"]); T(ax, 4.2, y, "$1+2^{-%d}$" % a, size=7.2); T(ax, 5.65, y, f2(rn), size=7.2)
        ax.plot([0.15, 6.15], [y - 0.19, y - 0.19], color="#e2e2e2", lw=0.5)
    T(ax, 3.15, 0.0, "", size=1)


@fig(100, "product-and-normalized-limits", "Product and normalized limits", "13", "prop:exact-schedules",
     "Figure~\\ref{fig:product-and-normalized-limits} separates the product limit from the normalized limit for the squaring schedule.",
     "Squaring schedule $N_1=2$, $N_{j+1}=N_j^2$: $Q_m=2(1-2^{-2^m})\\to2$ (left, exact) and the normalized states $Q_m^k\\to2^k$ (right, for $k=2,3,4,6$; dashed lines are the limits $2^k$). The two limits are different numbers, $2$ and $2^k$; the raw states diverge to infinity.",
     "Proposition on exact schedules; exact", h=2.5)
def f100(fig):
    ms = list(range(0, 7))
    N = [2]; 
    Qs = []
    q = Fraction(1); lab = 2
    Qm = [Fraction(1)]
    for m in range(1, 7):
        q *= 1 + Fraction(1, lab); lab = lab * lab; Qm.append(q)
        assert q == 2 * (1 - Fraction(1, 2 ** (2 ** m)))
    ax = axes(fig, [0.08, 0.18, 0.38, 0.74])
    ax.plot(ms, [float(x) for x in Qm], "o-", color=C["blue"], ms=3.5, lw=1); ax.axhline(2, color=C["grey"], ls="--", lw=0.8)
    ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("$Q_m$", fontsize=8); ax.set_ylim(0.9, 2.1); ax.text(0.3, 2.02, "limit $2$", fontsize=7)
    ax2 = axes(fig, [0.58, 0.18, 0.39, 0.74])
    cols = [C["blue"], C["orange"], C["green"], C["purple"]]
    for k, c in zip((2, 3, 4, 6), cols):
        ax2.plot(ms, [float(x ** k) for x in Qm], "o-", color=c, ms=3, lw=0.9, label="$k=%d$" % k); ax2.axhline(2 ** k, color=c, ls="--", lw=0.6)
    ax2.set_yscale("log"); ax2.set_xlabel("$m$", fontsize=8); ax2.set_ylabel("$Q_m^k$ (log scale)", fontsize=8); ax2.legend(fontsize=6.5, frameon=False, loc="lower right")


@fig(101, "squaring-schedule", "The squaring schedule", "13", "prop:exact-schedules",
     "Figure~\\ref{fig:squaring-schedule} shows the gap $2-Q_m$ for the squaring schedule on a logarithmic scale.",
     "Labels $2,4,16,256,\\dots$ ($N_1=2$, $N_{j+1}=N_j^2$). The identity $Q_m=2(1-2^{-2^m})$ gives the gap $2-Q_m=2^{1-2^m}$, plotted as $\\log_{10}$ of the gap using the analytic value $(1-2^m)\\log_{10}2$ so that no underflow occurs; the gap $g_m=2-Q_m$ satisfies $g_{m+1}=g_m^2/2$ exactly, equivalently the relative gap $g_m/2$ squares at every step (its exponent doubles).",
     "Proposition on exact schedules, part (1); exact identity checked for m<=8", h=2.4)
def f101(fig):
    lab = 2; q = Fraction(1)
    for m in range(1, 9):
        g_old = 2 - q
        q *= 1 + Fraction(1, lab); lab *= lab; assert 2 - q == Fraction(1, 2 ** (2 ** m - 1))
        if m > 1: assert 2 - q == g_old ** 2 / 2 and (2 - q) / 2 == ((g_old) / 2) ** 2
    ms = np.arange(1, 13)
    ax = axes(fig, [0.1, 0.2, 0.87, 0.72])
    ax.plot(ms, (1 - 2.0 ** ms) * math.log10(2), "o-", color=C["blue"], ms=3.5, lw=1)
    ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("$\\log_{10}(2-Q_m)$", fontsize=8); ax.set_xticks(ms)


@fig(102, "accumulated-product-schedule", "The accumulated-product schedule", "13", "prop:exact-schedules",
     "Figure~\\ref{fig:accumulated-product-schedule} compares the accumulated-product schedule with the squaring schedule.",
     "Accumulated-product schedule $N_1=2$, $N_{m+1}=A_m=N_1\\cdots N_m$ (labels $2,2,4,16,256,\\dots$): $3-Q_m=3/A_m$ with $A_m=2^{2^{m-1}}$, so $Q_m\\to3$. The squaring schedule (labels $2,4,16,256,\\dots$) has $Q_m\\to2$ although its labels coincide with those of the accumulated schedule after the first step. Gaps are plotted as $\\log_{10}$ using analytic values.",
     "Proposition on exact schedules, parts (1),(2); exact identity checked for m<=8", h=2.5)
def f102(fig):
    A = 2; lab = 2; q = Fraction(1); labs = []
    for m in range(1, 9):
        N = 2 if m == 1 else A
        q *= 1 + Fraction(1, N); A = A * N if m > 1 else 2
        if m == 1: A = 2
        assert 3 - q == Fraction(3, A), m
        labs.append(N)
    assert labs[:5] == [2, 2, 4, 16, 256] and A == 2 ** (2 ** 7)
    ms = np.arange(1, 13)
    g_acc = math.log10(3) - 2.0 ** (ms - 1) * math.log10(2)
    g_sq = (1 - 2.0 ** ms) * math.log10(2)
    ax = axes(fig, [0.1, 0.2, 0.87, 0.72])
    ax.plot(ms, g_acc, "o-", color=C["orange"], ms=3.5, lw=1, label="accumulated: $\\log_{10}(3-Q_m)$"); ax.plot(ms, g_sq, "s-", color=C["blue"], ms=3, lw=1, label="squaring: $\\log_{10}(2-Q_m)$")
    ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("$\\log_{10}$ gap", fontsize=8); ax.set_xticks(ms); ax.legend(fontsize=7.5, frameon=False, loc="lower left")


@fig(103, "euler-finite-words", "Euler's finite words", "13", "prop:euler",
     "Figure~\\ref{fig:euler-finite-words} plots the gap between $e^k$ and the amplification of the word $(N,\\dots,N)$.",
     "For the finite word of $N$ repetitions of the label $N$ the normalized amplification is $(1+1/N)^{kN}$, and $0<e^k-(1+1/N)^{kN}<ke^k/N$. Gap (solid) and bound (dashed) for $k=2,3$ and $N=1,\\dots,60$. These are finite words, one for each $N$; the realization of $e^k$ by one infinite greedy history is a separate construction.",
     "Proposition on Euler's number; exact simulation for N<=6, k<=4; high-precision gaps", h=2.6)
def f103(fig):
    for k in (2, 3, 4):
        for N in range(1, 7):
            st = sim(Fraction(N) ** ((k - 1) * N), [N] * N, k); assert st[-1] == Fraction(N + 1) ** (k * N)
    mp.mp.dps = 40
    ax = axes(fig, [0.1, 0.2, 0.87, 0.72])
    Ns = list(range(1, 61))
    for k, c in ((2, C["blue"]), (3, C["orange"])):
        gap = []; bound = []
        for N in Ns:
            g = mp.e ** k - (1 + mp.mpf(1) / N) ** (k * N); b = k * mp.e ** k / N
            assert 0 < g < b; gap.append(float(g)); bound.append(float(b))
        ax.plot(Ns, gap, "-", color=c, lw=1.1, label="$k=%d$ gap" % k); ax.plot(Ns, bound, "--", color=c, lw=0.8, label="$k=%d$ bound" % k)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("$N$", fontsize=8); ax.set_ylabel("$e^k-(1+1/N)^{kN}$", fontsize=8); ax.legend(fontsize=7, frameon=False, ncol=2, loc="lower left")


@fig(104, "liouville-growth", "Liouville growth", "13", "ex:liouville-schedule",
     "Figure~\\ref{fig:liouville-growth} shows the growth of the schedule of Example~\\ref{ex:liouville-schedule} and the approximation quality of its partial products.",
     "Schedule $a_1=1$, $a_{m+1}=(m+3)s_m$ with exponents $1,4,25,180,1470,13440$ and sums $s_m=1,5,30,210,1680,15120$, so $a_{m+1}/s_m=m+3$ (line, exact). Points are numerical: $-\\log_2(L-Q_m)/s_m$, where the partial products $Q_m=B_m/2^{s_m}$ are exact rationals and $L$ is approximated by the product of its first seven factors at $150000$-bit working precision; the neglected factors change $L$ by less than $2^{1-a_8}$ with $a_8>10^6$, far below the working precision. Every plotted ratio exceeds $m+2$ for $m\\leq5$, consistent with the bound $L-Q_m<7\\cdot2^{-a_{m+1}}$. The analytic criterion of the theorem, not the numerical value $L=1.59375004749745\\ldots$, establishes transcendence.",
     "Theorem on a threshold for transcendence; numerical visualization: exact partial products, limit approximated at 150000-bit precision with an analytic tail bound", h=2.7)
def f104(fig):
    a = [1]; s = [1]
    for m in range(1, 9):
        a.append((m + 3) * s[-1]); s.append(s[-1] + a[-1])
    assert a[:6] == [1, 4, 25, 180, 1470, 13440] and s[:6] == [1, 5, 30, 210, 1680, 15120]
    assert all(s[m - 1] == math.factorial(m + 3) // 24 for m in range(1, 9))
    assert a[7] > 10 ** 6 and a[7] == 10 * s[6]
    mp.mp.prec = 150000
    L = mp.mpf(1)
    for j in range(7): L *= 1 + mp.mpf(2) ** (-a[j])
    assert str(mp.nstr(L, 15)).startswith("1.5937500474974")
    pts = []
    for m in range(1, 6):
        Q = mp.mpf(1)
        for j in range(m): Q *= 1 + mp.mpf(2) ** (-a[j])
        gap = L - Q
        assert 0 < gap < 7 * mp.mpf(2) ** (-a[m])
        pts.append(float(-mp.log(gap, 2) / s[m - 1]))
        assert pts[-1] > m + 2
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    ms = np.arange(1, 9)
    ax.plot(ms, ms + 3, "-", color=C["grey"], lw=0.9, label="$a_{m+1}/s_m=m+3$")
    ax.plot(range(1, 6), pts, "o", color=C["blue"], ms=5, label="$-\\log_2(L-Q_m)/s_m$ (numerical)")
    ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("ratio", fontsize=8); ax.set_xticks(ms); ax.legend(fontsize=7.5, frameon=False, loc="upper left")
