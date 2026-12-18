from figstyle import *
from fractions import Fraction
import math
import numpy as np
import mpmath as mp
import sympy as sp
from f_ch10 import v2, rmult


def dyadic_history(a, k):
    """exact history from 1 with label-1 padding: returns list of (v_m, B_m, x_m) after each active step"""
    x = Fraction(1); out = []; B = 1
    for aj in a:
        while v2(x) < (k - 1) * aj: x = x * rmult(1, k)
        assert (x / Fraction(2 ** aj) ** (k - 1)).denominator == 1
        x = x * rmult(2 ** aj, k); B *= 2 ** aj + 1
        out.append((v2(x), B, x))
    return out


def witness(sigma, K, mmax):
    a = [next(n for n in range(1, 10 * K) if (n - sigma[0]) % K == 0)]; s = [a[0]]
    for m in range(1, mmax):
        lo = max(a[-1] + 1, (m + 1) * s[-1]); tgt = (sigma[m] - s[-1]) % K
        n = lo + ((tgt - lo) % K); a.append(n); s.append(s[-1] + n)
    return a, s


@fig(112, "synchronized-dyadic-classes", "Class coordinates of a synchronized dyadic history", "15", "thm:history-class",
     "Figure~\\ref{fig:synchronized-dyadic-classes} aligns the labels, partial sums and classes of a dyadic history.",
     "Squaring schedule $a_j=2^{j-1}$ at degree $k=3$, history from $1$ prepared by label-$1$ steps (exact). Rows: active label $N_j=2^{a_j}$, accumulated exponent $s_m$, residue $s_m\\bmod3$, the actual exponent $v_m$ of $2$ in the state $x_m=2^{v_m}B_m^3$ (so $v_m\\equiv s_m$) and the class $\\eta_3(x_m)=(s_m\\bmod3)\\,e_2$. The odd factor $B_m^3$ contributes nothing to the class.",
     "Theorem on the class of a dyadic history; exact k=3", h=2.6)
def f112(fig):
    k = 3; a = [1, 2, 4, 8, 16]; H = dyadic_history(a, k)
    s = np.cumsum(a)
    for (v, B, x), sm in zip(H, s):
        assert x == Fraction(2) ** v * B ** k and v % k == sm % k
    ax = canvas(fig)
    rows = ["label $N_j$", "$s_m$", "$s_m\\bmod3$", "$v_m$", "class $\\eta_3(x_m)$"]
    for i, r in enumerate(rows): T(ax, 0.15, 2.2 - i * 0.42, r, size=7.2, ha="left", color=C["grey"])
    for j, ((v, B, x), aj, sm) in enumerate(zip(H, a, s)):
        X = 1.9 + j * 0.9
        vals = ["$2^{%d}$" % aj, "$%d$" % sm, "$%d$" % (sm % k), "$%d$" % v, ["$0$", "$e_2$", "$2e_2$"][sm % k]]
        for i, t in enumerate(vals):
            box(ax, X, 2.2 - i * 0.42, 0.78, 0.32, t, size=7.5, ec=C["blue"] if i < 2 else C["verm"] if i == 4 else C["grey"], fc=C["paleverm"] if i == 4 else "white", lw=0.8)
    T(ax, 3.15, 0.0, "", size=1)


@fig(113, "finite-blindness-residues", "Finite-observation blindness", "15", "thm:finite-blindness",
     "Figure~\\ref{fig:finite-blindness-residues} compares the residues of the partial sums of the squaring reference and of the constructed transcendental schedule.",
     "Reference schedule $b_j=2^{j-1}$ and degrees $D=\\{2,3,4\\}$, $K=\\mathrm{lcm}=12$. The witness is built by the rule of the theorem: $a'_{m+1}$ is the least integer $\\geq\\max(a'_m+1,(m+1)s'_m)$ in the class of $\\sigma_{m+1}-s'_m$ modulo $12$. The cells give $s_m\\bmod k$ for the reference (R) and the witness (W) at each degree and stage $m=1,\\dots,8$: the rows agree. The witness exponents grow as $a'_{m+1}\\geq(m+1)s'_m$.",
     "Theorem on finite blindness; exact construction", h=2.9)
def f113(fig):
    M = 8; b = [2 ** j for j in range(M)]; sig = list(np.cumsum(b))
    a, s = witness(sig, 12, M)
    assert all(a[i + 1] > a[i] for i in range(M - 1)) and all(a[m] >= (m + 1) * s[m - 1] for m in range(1, M))
    assert all((s[m] - sig[m]) % 12 == 0 for m in range(M))
    ax = canvas(fig)
    cols = [C["paleblue"], "white", C["paleorange"], C["palegreen"]]
    for m in range(M): T(ax, 1.4 + m * 0.62, 2.55, "$%d$" % (m + 1), size=7.5, color=C["grey"])
    T(ax, 0.1, 2.55, "stage $m$", size=7, ha="left", color=C["grey"])
    for r, (k, who) in enumerate([(k, w) for k in (2, 3, 4) for w in ("R", "W")]):
        y = 2.15 - r * 0.33
        T(ax, 0.1, y, "$k=%d$ %s" % (k, who), size=7, ha="left")
        for m in range(M):
            v = (sig[m] if who == "R" else s[m]) % k
            box(ax, 1.4 + m * 0.62, y, 0.52, 0.27, "$%d$" % v, size=7.2, ec=C["grey"], fc=[C["paleblue"], C["paleorange"], C["palegreen"], C["palepurple"]][v], lw=0.6)
    T(ax, 6.0, 1.3, "", size=1)
    T(ax, 3.15, 0.0, "witness exponents $a'_j$: $%s,\\dots$" % ",".join(str(x) if x < 10 ** 5 else "\\cdot" for x in a[:3]), size=7, color=C["grey"]) if False else None
    T(ax, 3.15, 0.1, "R: $s_m=2^m-1$ (limit $2$);  W: $a'_{m+1}\\geq(m+1)s'_m$ (transcendental)", size=7.2, color=C["grey"])


@fig(114, "indistinguishable-traces", "Two indistinguishable traces with different limits", "15", "thm:finite-blindness",
     "Figure~\\ref{fig:indistinguishable-traces} sets the reference and the witness side by side.",
     "Synchronized stages of the squaring reference (rational product limit $2$) and of the witness of the preceding figure (product limit transcendental, proved by the threshold theorem). Their class traces at degrees $2,3,4$ coincide stage by stage, while the normalized limits at each degree differ: $2^k$ against $L'^k$ with $L'=\\prod(1+2^{-a'_j})\\neq2$ (decimal values, from the finitely many factors of the displayed schedule, are for display only). Stages are matched, not raw times.",
     "Theorem on finite blindness; exact classes, high-precision decimals", h=2.7)
def f114(fig):
    M = 9; b = [2 ** j for j in range(M)]; sig = list(np.cumsum(b)); a, s = witness(sig, 12, M)
    mp.mp.prec = 200
    Lp = mp.mpf(1)
    for aj in a: Lp *= 1 + mp.mpf(2) ** (-aj)
    f = float(Lp)
    ax = canvas(fig)
    T(ax, 0.1, 2.1, "reference", size=8, ha="left", color=C["blue"]); T(ax, 0.1, 0.95, "witness", size=8, ha="left", color=C["verm"])
    for m in range(6):
        X = 1.3 + m * 0.75
        box(ax, X, 2.1, 0.65, 0.3, "$%s$" % ",".join(str(sig[m] % k) for k in (2, 3, 4)), size=6.8, ec=C["blue"], fc=C["paleblue"], lw=0.8)
        box(ax, X, 0.95, 0.65, 0.3, "$%s$" % ",".join(str(s[m] % k) for k in (2, 3, 4)), size=6.8, ec=C["verm"], fc=C["paleverm"], lw=0.8)
        arrow(ax, (X, 1.93), (X, 1.12), kind="line", color=C["grey"], lw=0.6)
        assert all(sig[m] % k == s[m] % k for k in (2, 3, 4))
    T(ax, 3.4, 2.55, "residues $(s_m\\bmod2,\\ \\bmod3,\\ \\bmod4)$ at stages $1,\\dots,6$", size=7, color=C["grey"])
    T(ax, 5.75, 2.1, "$L=2$,\n$L^k=2^k$", size=7.2, color=C["blue"]); T(ax, 5.75, 0.95, "$L'\\approx%.4f$,\n$L'^k\\neq2^k$" % f, size=7.2, color=C["verm"])
    assert abs(f - 2) > 1e-3
    T(ax, 3.15, 0.3, "$k=2$: $4$ vs $%.4f$;  $k=3$: $8$ vs $%.4f$;  $k=4$: $16$ vs $%.4f$" % (f ** 2, f ** 3, f ** 4), size=7.2, color=C["grey"])


@fig(115, "unbounded-recovery", "Unbounded observations recover the exponent", "15", "thm:complete-family",
     "Figure~\\ref{fig:unbounded-recovery} shows which degrees separate two histories whose partial sums differ by $d$.",
     "If two partial sums differ by $d\\neq0$, a degree $k$ fails to separate them exactly when $k\\mid d$. For $d=12$: the degrees $2,3,4,6,12$ do not separate; the least separating degree is $5$; every $k>|d|=12$ separates. Below: if the partial sums $s_m$ are recovered at every stage the exponents follow from $a_m=s_m-s_{m-1}$ (squaring reference: $s_m=1,3,7,15,31$ gives $a_m=1,2,4,8,16$). No single finite family of degrees works for all histories.",
     "Theorem on unbounded families of degrees; exact", h=2.5)
def f115(fig):
    d = 12; ks = list(range(2, 18))
    sep = {k: d % k != 0 for k in ks}
    assert [k for k in ks if not sep[k]] == [2, 3, 4, 6, 12] and min(k for k in ks if sep[k]) == 5 and all(sep[k] for k in ks if k > d)
    ax = canvas(fig)
    for i, k in enumerate(ks):
        X = 0.45 + i * 0.37
        box(ax, X, 1.8, 0.32, 0.38, "$%d$" % k, size=7, ec=C["grey"] if not sep[k] else C["blue"], fc="white" if not sep[k] else C["paleblue"], lw=0.8)
    T(ax, 0.1, 2.25, "degree $k$:  grey $=k\\mid12$ (no separation),  blue = separates;  all $k>12$ separate", size=7, ha="left", color=C["grey"])
    S = [1, 3, 7, 15, 31]; A = [S[0]] + [S[i] - S[i - 1] for i in range(1, 5)]; assert A == [1, 2, 4, 8, 16]
    for i, (sv, av) in enumerate(zip(S, A)):
        X = 1.0 + i * 1.1
        box(ax, X, 0.95, 0.7, 0.34, "$s_%d=%d$" % (i + 1, sv), size=7.2, ec=C["blue"]); box(ax, X, 0.3, 0.7, 0.34, "$a_%d=%d$" % (i + 1, av), size=7.2, ec=C["green"], fc=C["palegreen"])
        arrow(ax, (X, 0.78), (X, 0.47), color=C["green"], head=4)


@fig(116, "consecutive-degree-operators", "Two consecutive labelled degrees separate the operations", "15", "thm:two-degrees",
     "Figure~\\ref{fig:consecutive-degree-operators} derives the scalings $S_N$ and $M_N$ from $T_{k,N}$ and $T_{k+1,N}$.",
     "Each $T_{k,N}$ is multiplication by $(N+1)^k/N^{k-1}$, and these scalings commute. $S_N=T_{k+1,N}T_{k,N}^{-1}$ multiplies by $(N+1)/N$, and $M_N=T_{k,N}S_N^{-k}$ multiplies by $N$. Example $N=2$: the scalings for $k=2$ and $k=3$ multiply by $9/2$ and $27/4$, $S_2=3/2$ and $M_2=2$. The symbolic identities are verified for $k=2,3,4$.",
     "Theorem on two consecutive degrees (proof computation); exact", h=2.4)
def f116(fig):
    N = sp.symbols("N")
    for k in (2, 3, 4, 5):
        Tk = (N + 1) ** k / N ** (k - 1); Tk1 = (N + 1) ** (k + 1) / N ** k
        S = sp.simplify(Tk1 / Tk); Mm = sp.simplify(Tk * S ** (-k))
        assert sp.simplify(S - (N + 1) / N) == 0 and sp.simplify(Mm - N) == 0
    assert rmult(2, 2) == Fraction(9, 2) and rmult(2, 3) == Fraction(27, 4) and rmult(2, 3) / rmult(2, 2) == Fraction(3, 2) and rmult(2, 2) * Fraction(3, 2) ** -2 == 2
    ax = canvas(fig)
    box(ax, 1.0, 1.6, 1.5, 0.55, "$T_{k,N}$\n$\\times\\frac{(N+1)^k}{N^{k-1}}$", size=7, ec=C["blue"]); box(ax, 1.0, 0.6, 1.5, 0.55, "$T_{k+1,N}$\n$\\times\\frac{(N+1)^{k+1}}{N^{k}}$", size=7, ec=C["blue"])
    box(ax, 3.4, 1.1, 1.5, 0.55, "$S_N=T_{k+1,N}T_{k,N}^{-1}$\n$\\times\\frac{N+1}{N}$", size=6.6, ec=C["green"], fc=C["palegreen"])
    box(ax, 5.55, 1.1, 1.3, 0.55, "$M_N=T_{k,N}S_N^{-k}$\n$\\times N$", size=6.6, ec=C["verm"], fc=C["paleverm"])
    arrow(ax, (1.75, 1.45), (2.65, 1.2), color=C["blue"], head=6); arrow(ax, (1.75, 0.75), (2.65, 1.0), color=C["blue"], head=6)
    arrow(ax, (4.15, 1.1), (4.9, 1.1), color=C["green"], head=6, label="$S_N^{-k}$, then $T_{k,N}$", loff=(0, 0.45), lsize=6.3)
    T(ax, 3.15, 0.2, "all four maps are scalings of $F^\\times$; they commute", size=7.3, color=C["grey"])


@fig(117, "field-reconstruction-map", "Reconstruction of the distinguished elements", "15", "thm:two-degrees",
     "Figure~\\ref{fig:field-reconstruction-map} lists the identifications obtained from the labelled data.",
     "From the carrier $F^\\times$, the legal labels $F\\setminus\\{0,-1\\}$ and the maps $S_N$, $M_N$: $1=M_N^{-1}(N)$; $-1$ is the unique non-label; $2=S_1(1)$; $-1/2=M_2^{-1}(-1)$; then $xy=M_x(y)$, $(-1)y=M_2(M_{-1/2}(y))$, $z+1=S_z(z)$ and $x+y=x\\,S_w(w)$ with $w=y/x$; a formal zero completes the field. The identities were checked on rational data at $k=2$. The statement concerns labelled data and does not claim any detection from unlabelled observations.",
     "Theorem on two consecutive degrees; exact check on rational data", h=2.8)
def f117(fig):
    k = 2
    T_ = lambda N, x: x * rmult(N, k)
    S_ = lambda N, x: x * (N + 1) / N          # T_{k+1} T_k^{-1}
    M_ = lambda N, x: N * x
    def Minv(N, y): return y / N
    assert Minv(5, 5) == 1 and S_(1, Fraction(1)) == 2 and Minv(2, Fraction(-1)) == Fraction(-1, 2)
    for x in (Fraction(3), Fraction(-5, 7), Fraction(2, 3)):
        for y in (Fraction(1), Fraction(7, 3), Fraction(-4)):
            if x + y == 0: continue
            assert M_(x, y) == x * y if x not in (0, -1) else True
            w = y / x; assert w not in (0, -1) and x + y == x * S_(w, w)
    assert M_(2, M_(Fraction(-1, 2), Fraction(3))) == -3
    ax = canvas(fig)
    items = [("$1=M_N^{-1}(N)$", 1.1, 2.4, C["blue"]), ("$-1$: unique non-label", 3.15, 2.4, C["blue"]), ("$2=S_1(1)$", 5.2, 2.4, C["blue"]),
             ("$-\\frac{1}{2}=M_2^{-1}(-1)$", 1.7, 1.55, C["green"]), ("$xy=M_x(y)$\n$(-1)y=M_2M_{-1/2}(y)$", 4.55, 1.55, C["green"]),
             ("$z+1=S_z(z)$", 1.2, 0.7, C["orange"]), ("$x+y=x\\,S_w(w)$,  $w=y/x$", 4.2, 0.7, C["orange"])]
    for t, x, y, c in items: box(ax, x, y, 1.95 if "xy" not in t else 2.1, 0.55 if "xy" in t else 0.4, t, size=6.9, ec=c)
    arrow(ax, (3.15, 2.18), (2.2, 1.78), color=C["ink"], head=5); arrow(ax, (5.2, 2.18), (4.2, 1.85), color=C["ink"], head=5)
    arrow(ax, (1.7, 1.33), (1.4, 0.93), color=C["ink"], head=5, lw=0.0) if False else None
    T(ax, 3.15, 0.15, "formal zero adjoined:  $x+0=x$,  $x\\cdot0=0$,  $x+(-1)x=0$", size=7, color=C["grey"])


@fig(118, "complementary-markings", "Marking a single fixed dyadic history", "15", "prop:marking",
     "Figure~\\ref{fig:complementary-markings} shows two complementary markings of the same history.",
     "One admissible history $H_k$ for the squaring schedule: steps with labels $N_j=2^{2^{j-1}}$ (i.e. $2,4,16,256,\\dots$) separated by label-$1$ padding. The marking $S$ (odd $j$) and its complement $S^{c}$ (even $j$) are active on complementary sets of the distinguished steps. Their product limits multiply to $L_SL_{S^c}=2$ and the normalized limits to $L_S^kL_{S^c}^k=2^k$. Exact partial products over $j\\leq6$ multiply to $2(1-2^{-64})$.",
     "Proposition on non-identifiability of the marking; exact", h=2.7)
def f118(fig):
    J = 6; LS = Fraction(1); LC = Fraction(1)
    for j in range(1, J + 1):
        f = 1 + Fraction(1, 2 ** (2 ** (j - 1)))
        if j % 2: LS *= f
        else: LC *= f
    assert LS * LC == 2 * (1 - Fraction(1, 2 ** 64))
    ax = canvas(fig)
    T(ax, 0.1, 2.3, "steps", size=7.5, ha="left", color=C["grey"]); T(ax, 0.1, 1.5, "$S$", size=8.5, ha="left", color=C["blue"]); T(ax, 0.1, 0.8, "$S^{c}$", size=8.5, ha="left", color=C["verm"])
    names = ["$2$", "$4$", "$16$", "$256$", "$2^{16}$", "$2^{32}$"]
    for j in range(J):
        X = 1.25 + j * 0.88
        box(ax, X, 2.3, 0.72, 0.34, names[j], size=7.5, ec=C["ink"])
        pad = X + 0.44
        T(ax, pad, 2.3, "$1$", size=6.5, color="#aaaaaa")
        on = (j + 1) % 2 == 1
        box(ax, X, 1.5, 0.72, 0.3, "active" if on else "pad", size=6.8, ec=C["blue"] if on else "#cccccc", fc=C["paleblue"] if on else "white", lw=0.9)
        box(ax, X, 0.8, 0.72, 0.3, "active" if not on else "pad", size=6.8, ec=C["verm"] if not on else "#cccccc", fc=C["paleverm"] if not on else "white", lw=0.9)
    T(ax, 3.15, 0.2, "$L_S\\,L_{S^c}=2$,   $L_S^k\\,L_{S^c}^k=2^k$", size=8, color=C["grey"])


@fig(119, "restricted-versus-unrestricted", "Unrestricted versus label-one marking", "15", "prop:marking",
     "Figure~\\ref{fig:restricted-versus-unrestricted} compares the restricted marking with the unrestricted $S$-markings.",
     "Restricted model: the active labels are the non-one labels and padding is exactly the label-$1$ steps, so the marking and the normalized limit are determined. Unrestricted model, $S$-markings of the same history: $S\\mapsto L_S$ is injective with values in $[1,2]$; $L_S$ is rational if $S$ is finite or cofinite and transcendental otherwise. Examples: $L_\\varnothing=1$, $L_{\\{1\\}}=3/2$, $L_{\\{2,3,\\dots\\}}=4/3$, $L_{\\{1,2,\\dots\\}}=2$. Marking a finite set $R$ of label-$1$ steps as active additionally multiplies the limit by $2^{|R|}$ (separate from the finiteness of $S$).",
     "Proposition on non-identifiability of the marking; exact", h=2.7)
def f119(fig):
    full = Fraction(2)
    L1 = 1 + Fraction(1, 2); assert full / L1 == Fraction(4, 3) and L1 == Fraction(3, 2)
    ax = canvas(fig)
    box(ax, 1.0, 2.25, 1.5, 0.42, "history $H_k$", size=8, ec=C["ink"])
    box(ax, 1.55, 1.25, 2.4, 0.8, "restricted model:\nnon-one labels active,\nlabel $1$ = padding\n$\\Rightarrow$ one normalized limit $2^k$", size=6.8, ec=C["blue"], fc=C["paleblue"])
    box(ax, 4.8, 1.25, 2.9, 0.8, "unrestricted: any $S\\subseteq\\{1,2,\\dots\\}$;\n$S\\mapsto L_S$ injective, $L_S\\in[1,2]$\nfinite/cofinite $S$: rational;\nother $S$: transcendental", size=6.6, ec=C["verm"], fc=C["paleverm"])
    arrow(ax, (1.2, 2.04), (1.5, 1.66), color=C["blue"], head=6); arrow(ax, (1.7, 2.1), (4.2, 1.66), color=C["verm"], head=6)
    T(ax, 3.15, 0.45, "$L_\\varnothing=1$,  $L_{\\{1\\}}=\\frac{3}{2}$,  $L_{\\{2,3,\\dots\\}}=\\frac{4}{3}$,  $L_{\\{1,2,\\dots\\}}=2$", size=7.3, color=C["grey"])
    T(ax, 3.15, 0.12, "finite sets $R$ of label-$1$ steps marked active: factor $2^{|R|}$ (separate)", size=7, color=C["grey"])
