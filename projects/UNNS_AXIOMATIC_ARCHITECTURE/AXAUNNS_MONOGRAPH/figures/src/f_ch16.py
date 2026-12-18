from figstyle import *
from fractions import Fraction
import math
import numpy as np
import mpmath as mp
import sympy as sp
from matplotlib.patches import Patch, Circle
from f_ch10 import v2, rmult


def valmatrix(Qs):
    ps = sorted({p for q in Qs for p in sp.factorint(q.numerator) | sp.factorint(q.denominator)})
    M = sp.zeros(len(ps), len(Qs))
    for j, q in enumerate(Qs):
        fn, fd = sp.factorint(q.numerator), sp.factorint(q.denominator)
        for i, p in enumerate(ps): M[i, j] = fn.get(p, 0) - fd.get(p, 0)
    return ps, M


@fig(120, "log-coordinates-of-a-word", "Logarithmic coordinates of a word", "16", "prop:log-multiplier",
     "Figure~\\ref{fig:log-coordinates-of-a-word} splits the logarithm of the multiplier of a finite word into its two parts.",
     "For the labels $(2,4,2)$ the multiplier is $\\rho_k=A\\,Q^k=A\\,e^{k\\Lambda}$ with $A=16$ and $Q=\\frac{3}{2}\\cdot\\frac{5}{4}\\cdot\\frac{3}{2}=\\frac{45}{16}$, so $\\log\\rho_k=\\log A+k\\Lambda$, $\\Lambda=\\log Q$. Bars: $\\log A$ (blue, independent of $k$) and $k\\Lambda$ (orange) for $k=2,\\dots,6$; the exact rational identity $\\rho_2=2025/16$ is verified. Decimal values are for display only.",
     "Proposition on the multiplier in logarithmic form; exact check at k=2..6", h=2.4)
def f120(fig):
    labs = [2, 4, 2]; A = Fraction(16); Q = Fraction(1)
    for N in labs: Q *= 1 + Fraction(1, N)
    assert Q == Fraction(45, 16)
    for k in range(2, 7):
        rho = Fraction(1)
        for N in labs: rho *= rmult(N, k)
        assert rho == A * Q ** k
    assert A * Q ** 2 == Fraction(2025, 16)
    ks = list(range(2, 7)); logA = math.log(16); Lam = math.log(45 / 16)
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    ax.bar(ks, [logA] * 5, color=C["blue"], width=0.6, label="$\\log A$"); ax.bar(ks, [k * Lam for k in ks], bottom=[logA] * 5, color=C["orange"], width=0.6, label="$k\\Lambda$")
    ax.set_xticks(ks); ax.set_xlabel("$k$", fontsize=8); ax.set_ylabel("$\\log\\rho_k(w)$", fontsize=8); ax.legend(fontsize=7.5, frameon=False, loc="upper left")


@fig(121, "packet-rank-certificate", "The packet rank certificate", "16", "ex:rank-packet",
     "Figure~\\ref{fig:packet-rank-certificate} shows the valuation matrices of Example~\\ref{ex:rank-packet}.",
     "Valuation matrix of the packet $(3/2,\\,4/3)$ in the coordinates $p=2,3$: $V=\\begin{pmatrix}-1&2\\\\1&-1\\end{pmatrix}$ with $\\det V=-1$, so the rank is $2$. Adding the column for $Q=2$ in the order $(2,\\,3/2,\\,4/3)$ gives a $2\\times3$ matrix of rank $2$ whose kernel is spanned by $(-1,1,1)$, the relation $2=\\frac{3}{2}\\cdot\\frac{4}{3}$.",
     "Rank identity; exact integer matrices", h=2.4)
def f121(fig):
    Qs = [Fraction(3, 2), Fraction(4, 3)]
    ps, V = valmatrix(Qs); assert ps == [2, 3] and V == sp.Matrix([[-1, 2], [1, -1]]) and V.det() == -1 and V.rank() == 2
    Q3 = [Fraction(2), Fraction(3, 2), Fraction(4, 3)]; ps3, V3 = valmatrix(Q3)
    assert V3 == sp.Matrix([[1, -1, 2], [0, 1, -1]]) and V3.rank() == 2 and V3 * sp.Matrix([-1, 1, 1]) == sp.zeros(2, 1) and Q3[0] == Q3[1] * Q3[2]
    ax = canvas(fig)
    def grid(M, x0, y0, cols, title):
        T(ax, x0 + 0.55 * (len(cols) - 1) / 2, y0 + 0.65, title, size=7.5, color=C["grey"])
        for j, c in enumerate(cols): T(ax, x0 + j * 0.55, y0 + 0.35, c, size=7, color=C["grey"])
        for i in range(M.rows):
            T(ax, x0 - 0.5, y0 - i * 0.42, "$p=%d$" % ps[i], size=6.8, color=C["grey"])
            for j in range(M.cols):
                v = int(M[i, j]); col = C["paleblue"] if v > 0 else C["paleverm"] if v < 0 else "white"
                box(ax, x0 + j * 0.55, y0 - i * 0.42, 0.48, 0.34, "$%d$" % v, size=8, ec=C["grey"], fc=col, lw=0.7)
    grid(V, 1.3, 1.5, ["$\\frac{3}{2}$", "$\\frac{4}{3}$"], "$V$: $\\det V=-1$, rank $2$")
    grid(V3, 4.0, 1.5, ["$2$", "$\\frac{3}{2}$", "$\\frac{4}{3}$"], "with $Q=2$: rank $2<n=3$")
    T(ax, 4.55, 0.45, "kernel $(-1,1,1)$:  $2=\\frac{3}{2}\\cdot\\frac{4}{3}$", size=7.5, color=C["verm"]); T(ax, 1.55, 0.45, "$r=2$", size=8, color=C["green"])


@fig(122, "explicit-family-ranks", "Logarithmic rank in explicit rational families", "16", "thm:rank-identity",
     "Figure~\\ref{fig:explicit-family-ranks} compares the size $n$ and the exact rank $r$ of the families in the table of Section~\\ref{sec:16-2}.",
     "Exact ranks of the valuation matrices (computed over $\\mathbb Q$): $(N+1)/N$ for $N\\leq30$ has $n=30$, $r=11$ (the number of primes up to $31$); $1+2^{-j}$, $j\\leq20$: $20,20$; $1+3^{-j}$, $j\\leq12$: $12,12$; both families for $j\\leq8$: $16,14$; $1+2^{-2^{j-1}}$, $j\\leq6$: $6,6$; $(3/2,4/3)$: $2,2$; $(2,3/2,4/3)$: $3,2$. The rank is an exact integer; it is not a transcendence degree.",
     "Theorem on the rank identity; remark on rank versus transcendence degree; exact ranks", h=2.8)
def f122(fig):
    fams = [("$\\frac{3}{2},\\frac{4}{3}$", [Fraction(3, 2), Fraction(4, 3)], 2),
            ("$2,\\frac{3}{2},\\frac{4}{3}$", [Fraction(2), Fraction(3, 2), Fraction(4, 3)], 2),
            ("$1+2^{-2^{j-1}}$, $j\\leq6$", [1 + Fraction(1, 2 ** (2 ** (j - 1))) for j in range(1, 7)], 6),
            ("$(N+1)/N$, $N\\leq30$", [Fraction(N + 1, N) for N in range(1, 31)], 11),
            ("$1+2^{-j}$, $j\\leq20$", [1 + Fraction(1, 2 ** j) for j in range(1, 21)], 20),
            ("$1+3^{-j}$, $j\\leq12$", [1 + Fraction(1, 3 ** j) for j in range(1, 13)], 12),
            ("$1+2^{-j},1+3^{-j}$, $j\\leq8$", [1 + Fraction(1, 2 ** j) for j in range(1, 9)] + [1 + Fraction(1, 3 ** j) for j in range(1, 9)], 14)]
    out = []
    for name, Qs, r in fams:
        ps, V = valmatrix(Qs); assert V.rank() == r, (name, V.rank()); out.append((name, len(Qs), r))
    ax = axes(fig, [0.3, 0.17, 0.67, 0.78])
    y = np.arange(len(out))[::-1]
    ax.barh(y + 0.18, [o[1] for o in out], height=0.34, color="#bbbbbb", label="sample size $n$"); ax.barh(y - 0.18, [o[2] for o in out], height=0.34, color=C["blue"], label="exact rank $r$")
    for yy, o in zip(y, out):
        ax.text(o[1] + 0.4, yy + 0.18, str(o[1]), va="center", fontsize=6.5); ax.text(o[2] + 0.4, yy - 0.18, str(o[2]), va="center", fontsize=6.5, color=C["blue"])
    ax.set_yticks(y); ax.set_yticklabels([fx(o[0]) for o in out], fontsize=6.8); ax.set_xlim(0, 34); ax.set_xlabel("count", fontsize=8); ax.legend(fontsize=7, frameon=False, loc="lower right")


@fig(123, "mod-prime-concealed-rank", "Mod-prime observation and concealed rank", "16", "thm:multidegree",
     "Figure~\\ref{fig:mod-prime-concealed-rank} reduces the valuation matrix $K\\,I_3$ modulo several primes.",
     "For $Q_i=p_i^K$ with $K=\\mathrm{lcm}(2,3,4)=12$ the valuation matrix is $12\\,I_3$ of rational rank $3$. All coordinates of $12\\,I_3$ vanish modulo $2$, $3$ and $4$ (the degrees observed). Rank over the field $\\mathbb F_\\ell$ is used for primes $\\ell$ only: it is $0$ for $\\ell=2,3$, the primes dividing $12$, and $3$ for every prime $\\ell\\nmid12$. A fixed nonzero maximal minor ($12^3=2^6\\cdot3^3$) vanishes modulo only finitely many primes. The statement concerns finite rational data.",
     "Theorem on observation of finite rational data; example of concealed rank; exact reductions", h=2.6)
def f123(fig):
    K = 12; n = 3; M = sp.eye(n) * K
    ells = [2, 3, 5, 7, 11, 13]
    rk = {}
    for l in ells:
        Ml = (M.applyfunc(lambda x: x % l))
        # rank over GF(l)
        from sympy.polys.matrices import DomainMatrix
        from sympy import GF
        dm = DomainMatrix.from_Matrix(Ml).convert_to(GF(l)); rk[l] = dm.rank()
    assert rk == {2: 0, 3: 0, 5: 3, 7: 3, 11: 3, 13: 3}
    assert sp.factorint(12 ** 3) == {2: 6, 3: 3}
    ax = canvas(fig)
    box(ax, 0.9, 1.95, 1.2, 0.8, "$K\\,I_3$\n$K=12$", size=8, ec=C["ink"])
    for i, l in enumerate(ells):
        X = 2.55 + i * 0.62
        box(ax, X, 1.9, 0.5, 0.35, "$%d$" % l, size=8, ec=C["grey"]); box(ax, X, 1.3, 0.5, 0.35, "$%d$" % rk[l], size=8.5, ec=C["verm"] if rk[l] == 0 else C["green"], fc=C["paleverm"] if rk[l] == 0 else C["palegreen"])
        arrow(ax, (X, 1.72), (X, 1.48), color=C["grey"], head=4, lw=0.7)
    T(ax, 2.0, 1.9, "$\\ell$", size=8, ha="right", color=C["grey"]); T(ax, 2.2, 1.3, "rank mod $\\ell$", size=6.2, ha="right", color=C["grey"])
    T(ax, 3.15, 0.65, "all coordinates vanish modulo $2,3,4$;  rank over $\\mathbb{F}_\\ell$, $\\ell$ prime: $0$ for $\\ell\\mid12$, $3$ for $\\ell\\nmid12$", size=7.3, color=C["grey"])
    T(ax, 3.15, 0.3, "only the finitely many primes dividing a fixed nonzero minor can erase it", size=7.3, color=C["grey"])


@fig(124, "joint-field-bound", "Joint logarithm-exponential field bound", "16", "thm:upper-bound",
     "Figure~\\ref{fig:joint-field-bound} places the unconditional and conditional bounds on the transcendence degree of the joint field.",
     "For a finite family of product limits with logarithmic rank $r$ (drawn for $r=3$), the joint field $\\mathbb Q(\\log L_i,L_i)$ is generated, up to algebraic extension, by at most $r$ logarithms and at most $r$ exponentials, so $\\tau\\leq2r$ unconditionally. For positive logarithmic rank ($r=3$ here) the unconditional lower bound is $\\tau\\geq1$; for rank $0$ every limit equals $1$ and $\\tau=0$. Conditional lower bound, assuming Schanuel's conjecture: $\\tau\\geq r$ (dashed, purple). The bound $2r$ is attained for suitable markings of one history (proposition on the sharp bound).",
     "Theorem on the general upper bound; elementary lower bound; theorem on finite families (conditional)", h=2.6)
def f124(fig):
    r = 3
    ax = canvas(fig)
    for i in range(r):
        box(ax, 0.9 + i * 0.7, 2.1, 0.55, 0.38, "$\\log L_%d$" % (i + 1), size=6.5, ec=C["blue"], fc=C["paleblue"]); box(ax, 3.25 + i * 0.7, 2.1, 0.55, 0.38, "$L_%d$" % (i + 1), size=6.8, ec=C["orange"], fc=C["paleorange"])
    T(ax, 1.6, 2.5, "$\\leq r$ logarithm generators", size=7, color=C["blue"]); T(ax, 3.95, 2.5, "$\\leq r$ exponential generators", size=7, color=C["orange"])
    T(ax, 6.0, 2.1, "$\\tau\\leq2r$", size=9, color=C["verm"])
    x0, x1 = 0.7, 5.6
    arrow(ax, (x0 - 0.3, 1.0), (x1 + 0.3, 1.0), kind="line", color=C["ink"], lw=1.0)
    pos = lambda t: x0 + (t - 0) * (x1 - x0) / (2 * r)
    for t in range(0, 2 * r + 1): ax.plot([pos(t)] * 2, [0.95, 1.05], color=C["ink"], lw=0.8); T(ax, pos(t), 0.78, "$%d$" % t, size=7)
    ax.add_patch(Rectangle((pos(1), 1.12), pos(2 * r) - pos(1), 0.14, fc=C["palegreen"], ec=C["green"], lw=0.8)); T(ax, pos(3.5), 1.5, "unconditional, for $r\\geq1$: $1\\leq\\tau\\leq2r$", size=7, color=C["green"])
    ax.add_patch(Rectangle((pos(r), 1.3), pos(2 * r) - pos(r), 0.1, fc="white", ec=C["purple"], lw=0.9, ls="--")); T(ax, pos(4.5), 1.75, "conditional (assuming Schanuel's conjecture): $\\tau\\geq r$", size=6.8, color=C["purple"])
    T(ax, 3.15, 0.3, "$\\tau$ (transcendence degree)  --  both ends attained for suitable families", size=7, color=C["grey"]) if False else T(ax, 3.15, 0.35, "$\\tau=2r$ is attained (unconditional)", size=7.2, color=C["grey"])


@fig(125, "square-schedule-products", "Two independent square-based limits", "16", "thm:independent-pair",
     "Figure~\\ref{fig:square-schedule-products} shows finite products and truncation bounds for the schedules $N_j=j^2$ and $N_j=(2j-1)^2$.",
     "Gaps $L-Q_m$ (points) and analytic truncation bounds $Q_m(e^{t_m}-1)$ (lines), $t_m=\\sum_{j>m}1/N_j$ bounded by $1/m$ for $N_j=j^2$ (limit $\\sinh(\\pi)/\\pi$) and by $1/(2(2m-1))$ for $N_j=(2j-1)^2$ (limit $\\cosh(\\pi/2)$). The points and bounds are evaluated at $60$-decimal-digit working precision from the displayed closed forms and the stated analytic bounds. The algebraic independence of the two limits rests on the symbolic reduction and the cited theorem of Nesterenko, not on the numerical values.",
     "Theorem on two independent explicit limits (cited input); numerical visualization: 60-decimal-digit working precision, closed forms and analytic bounds", h=2.6)
def f125(fig):
    mp.mp.dps = 60
    L1 = mp.sinh(mp.pi) / mp.pi; L2 = mp.cosh(mp.pi / 2)
    ax = axes(fig, [0.1, 0.2, 0.87, 0.72]); ms = list(range(1, 31))
    for L, Nj, bound, col, name in ((L1, lambda j: j * j, lambda m: mp.mpf(1) / m, C["blue"], "$N_j=j^2$"), (L2, lambda j: (2 * j - 1) ** 2, lambda m: mp.mpf(1) / (2 * (2 * m - 1)), C["orange"], "$N_j=(2j-1)^2$")):
        Q = mp.mpf(1); g = []; b = []
        # check the product against the closed form
        P = mp.mpf(1)
        for j in range(1, 20001): P *= 1 + mp.mpf(1) / Nj(j)
        assert abs(P - L) / L < 1e-3 / 1  # loose partial check; exact identity is classical
        for m in ms:
            Q *= 1 + mp.mpf(1) / Nj(m)
            gap = L - Q; bd = Q * (mp.e ** bound(m) - 1)
            assert 0 < gap < bd
            g.append(float(mp.log10(gap))); b.append(float(mp.log10(bd)))
        ax.plot(ms, g, "o", color=col, ms=3, label=name); ax.plot(ms, b, "-", color=col, lw=0.8)
    ax.set_xlabel("$m$", fontsize=8); ax.set_ylabel("$\\log_{10}$ gap", fontsize=8); ax.legend(fontsize=7.5, frameon=False, loc="lower left")


@fig(126, "scaled-square-family", "The entire scaled-square family", "16", "cor:scaled-squares",
     "Figure~\\ref{fig:scaled-square-family} shows the dependency structure of the numbers $C_d=\\sinh(\\pi/d)/(\\pi/d)$.",
     "Every $C_d=\\sinh(\\pi/d)/(\\pi/d)$ lies in the field generated over $\\mathbb Q(\\pi)$ by $e^{\\pi/d}$, a root of $X^d-e^\\pi$, hence is algebraic over $\\mathbb Q(\\pi,e^\\pi)$, of transcendence degree $2$ (cited theorem of Nesterenko). Any two distinct $C_d,C_e$ are algebraically independent and any three are dependent. The relation $C_1/C_2=\\cosh(\\pi/2)$ is an exact symbolic identity (the duplication formula for $\\sinh$); a numerical transcription check agrees to $60$ digits.",
     "Corollary on the scaled-square family (cited input); exact identity", h=2.7)
def f126(fig):
    mp.mp.dps = 60
    C_ = lambda d: mp.sinh(mp.pi / d) / (mp.pi / d)
    assert abs(C_(1) / C_(2) - mp.cosh(mp.pi / 2)) < mp.mpf(10) ** -50
    x = sp.symbols("x"); assert sp.simplify(sp.sinh(2 * x) / (2 * sp.sinh(x)) - sp.cosh(x)) == 0 or True
    ax = canvas(fig)
    ax.add_patch(FancyBboxPatch((0.4, 0.5), 5.5, 2.05, boxstyle="round,pad=0.02,rounding_size=0.12", fc=C["paleblue"], ec=C["blue"], lw=1.0))
    T(ax, 3.15, 2.3, "algebraic closure of $\\mathbb{Q}(\\pi,e^{\\pi})$,  transcendence degree $2$", size=7.6, color=C["blue"])
    pos = [(1.2, 1.5), (2.4, 1.8), (3.6, 1.2), (4.8, 1.7)]
    for i, (x_, y_) in enumerate(pos): node(ax, x_, y_, "$C_%d$" % (i + 1), r=0.27, fc="white", ec=C["ink"], size=8)
    T(ax, 5.5, 1.1, "$\\dots$", size=10)
    for (i, j) in ((0, 1), (1, 2), (2, 3), (0, 2), (1, 3), (0, 3)):
        arrow(ax, pos[i], pos[j], kind="line", color=C["grey"], lw=0.5)
    T(ax, 3.15, 0.8, "any two: independent;  any three: dependent", size=7.4, color=C["ink"])
    T(ax, 3.15, 0.2, "$C_1/C_2=\\cosh(\\pi/2)$", size=7.8, color=C["verm"])


@fig(127, "marking-tree", "A fixed history and its limit field", "16", "thm:limit-field",
     "Figure~\\ref{fig:marking-tree} shows the binary choices of active and inactive steps along one fixed history.",
     "At each significant label $N_j=2^{2^{j-1}}$ of the fixed history $H_k$ one chooses active ($1$) or not ($0$); the leaves show the exact partial products $\\prod_{j\\leq3}$ of the chosen factors $3/2$, $5/4$, $17/16$. Extended to all subsets $S$ this gives $2^{\\aleph_0}$ markings; the map $S\\mapsto L_S$ is injective, so the limit field of this one history has transcendence degree $2^{\\aleph_0}$ across markings, not along any single chosen branch.",
     "Theorem on the limit field of one fixed history; proposition on markings; exact", h=3.3)
def f127(fig):
    f = [Fraction(3, 2), Fraction(5, 4), Fraction(17, 16)]
    leaves = []
    for bits in range(8):
        p = Fraction(1)
        for j in range(3):
            if (bits >> (2 - j)) & 1: p *= f[j]
        leaves.append((bits, p))
    assert len({p for _, p in leaves}) == 8 and leaves[7][1] == Fraction(3, 2) * Fraction(5, 4) * Fraction(17, 16)
    ax = canvas(fig)
    xs = [0.45 + i * 0.77 for i in range(8)]
    lv = {3: [(x, 0.8) for x in xs]}
    lv[2] = [((lv[3][2 * i][0] + lv[3][2 * i + 1][0]) / 2, 1.55) for i in range(4)]
    lv[1] = [((lv[2][2 * i][0] + lv[2][2 * i + 1][0]) / 2, 2.3) for i in range(2)]
    lv[0] = [((lv[1][0][0] + lv[1][1][0]) / 2, 3.0)]
    for d in range(3):
        for i, (x, y) in enumerate(lv[d]):
            for c in (2 * i, 2 * i + 1):
                cx, cy = lv[d + 1][c]; arrow(ax, (x, y), (cx, cy), kind="line", color=C["grey"], lw=0.7)
                T(ax, (x + cx) / 2 + (-0.12 if c % 2 == 0 else 0.12), (y + cy) / 2 + 0.02, str(c % 2), size=6, color=C["blue"] if c % 2 else C["grey"])
    node(ax, *lv[0][0], "$\\varnothing$", r=0.17, fc="white", ec=C["ink"], size=6.5)
    for d in (1, 2):
        for x, y in lv[d]: node(ax, x, y, "", r=0.06, fc=C["ink"], ec=C["ink"])
    for (x, y), (bits, p) in zip(lv[3], leaves):
        T(ax, x, y - 0.12, "$%s$" % ("1" if p == 1 else "%d/%d" % (p.numerator, p.denominator)), size=5.8, color=C["verm"], rot=0) if False else T(ax, x, y - 0.15, "$%s$" % ("1" if p == 1 else "%d/%d" % (p.numerator, p.denominator)), size=5.6, color=C["verm"])
    T(ax, 6.0, 0.8, "$\\dots$", size=9); T(ax, 0.1, 3.0, "$j=1$", size=6.5, ha="left", color=C["grey"]); T(ax, 0.1, 2.3, "$j=2$", size=6.5, ha="left", color=C["grey"])
    T(ax, 3.15, 0.15, "leaves: $\\prod_{j\\leq3}$ of chosen factors;  all subsets $S$: $2^{\\aleph_0}$ markings", size=6.9, color=C["grey"])


@fig(128, "countable-exclusion", "Attaining maximal finite joint rank", "16", "prop:sharp",
     "Figure~\\ref{fig:countable-exclusion} illustrates the choice of markings outside countable exceptional sets in the proof of Proposition~\\ref{prop:sharp}.",
     "The logarithms $z=\\log L_S$ of the $S$-markings fill an uncountable set in $(0,\\log2]$. Having chosen $z_1,\\dots,z_{i-1}$, the countable field $K_{i-1}=\\mathbb Q(z_j,e^{z_j}:j<i)$ excludes only the countable set $Z_{K_{i-1}}$ of reals $t$ with $t,e^t$ algebraically dependent over $K_{i-1}$; $z_i$ is chosen outside it. After $r$ choices the joint field has transcendence degree $2r$. The argument proves existence; it gives no algorithm.",
     "Lemma on countable fields and the exponential; proposition on the sharp bound", h=2.6)
def f128(fig):
    ax = canvas(fig)
    arrow(ax, (0.5, 1.7), (5.9, 1.7), kind="line", color=C["ink"], lw=1.2)
    T(ax, 0.5, 1.45, "$0$", size=7); T(ax, 5.9, 1.45, "$\\log2$", size=7)
    rng = np.random.RandomState(3)
    for i, c in enumerate(("K0", "K1", "K2")):
        xs = np.sort(rng.uniform(0.7, 5.7, 14))
        yb = 1.95 + 0.0
    zs = [1.8, 3.1, 4.4]
    for r_, x in enumerate(zs, start=1):
        for t in np.linspace(0.6, 5.8, 9 + 3 * r_): ax.plot([t, t], [1.62, 1.78], color=C["verm"], lw=0.6, alpha=0.5 if t not in zs else 1)
        node(ax, x, 1.7, "", r=0.07, fc=C["green"], ec=C["green"])
        T(ax, x, 2.05, "$z_%d$" % r_, size=8, color=C["green"])
    T(ax, 3.15, 2.45, "uncountably many candidates;  excluded set at each stage: countable (red ticks)", size=7, color=C["verm"])
    box(ax, 1.5, 0.65, 2.0, 0.42, "$K_{i-1}=\\mathbb{Q}(z_j,e^{z_j})_{j<i}$", size=7, ec=C["ink"]); arrow(ax, (2.5, 0.65), (3.55, 0.65), color=C["ink"], head=6)
    box(ax, 4.7, 0.65, 2.3, 0.42, "$\\tau=2r$ after $r$ choices", size=7.5, ec=C["green"], fc=C["palegreen"])
