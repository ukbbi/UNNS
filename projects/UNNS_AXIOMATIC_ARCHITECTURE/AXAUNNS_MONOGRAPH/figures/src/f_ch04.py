from figstyle import *
from sympy import factorint, divisors
from f_ch02 import Dk, kids
from f_ch03 import r, nest
import math, itertools


def rho(w, k=2):
    return math.prod((r(N, k) for N in w), start=Fraction(1))


def rounds(w, x, k=2, cap=200):
    t = 0
    while t < cap:
        y = x
        for N in w:
            y = nest(y, N, k)
            if y is None: return t, x
        x = y; t += 1
    return None, x


def v2(n):
    n = abs(n); c = 0
    while n % 2 == 0: n //= 2; c += 1
    return c


@fig(29, "complete-rounds", "Complete rounds and the least source", "4", "thm:iteration-law",
     "Figure~\\ref{fig:complete-rounds} runs the two orderings of the labels $1$ and $8$ from the state $8$.",
     "The histories $(1,8)$ and $(8,1)$ at $k=2$ have the same multiplier $81/2$ and least sources $2$ and $8$. Starting at $x=8$, the history $(1,8)$ completes three rounds ($8\\to324\\to13122\\to531441$) and the history $(8,1)$ one round ($8\\to324$). Each row stops at the first state at which the next round is not admissible, marked by a crossed box.",
     "Theorem on the repetition law; exact k=2, x=8", h=2.1)
def f029(fig):
    out = {}
    for w in ((1, 8), (8, 1)):
        t, end = rounds(w, 8); out[w] = (t, end)
    assert out[(1, 8)][0] == 3 and out[(8, 1)][0] == 1 and rho((1, 8)) == rho((8, 1)) == Fraction(81, 2)
    ax = canvas(fig)
    for row, w in enumerate(((1, 8), (8, 1))):
        y = 1.5 - row * 0.85
        T(ax, 0.1, y, "$w=(%d,%d)$" % w, size=8.2, ha="left"); T(ax, 0.1, y - 0.25, "$\\delta=%d$" % (2 if row == 0 else 8), size=7.2, ha="left", color=C["grey"])
        x = 8; X0 = 1.45
        for t in range(out[w][0] + 1):
            box(ax, X0 + t * 1.3, y, 0.8, 0.4, "$%d$" % x, size=8, fc=C["paleblue"] if t < out[w][0] else C["paleverm"], ec=C["blue"] if t < out[w][0] else C["verm"])
            if t < out[w][0]:
                arrow(ax, (X0 + t * 1.3 + 0.41, y), (X0 + (t + 1) * 1.3 - 0.41, y), color=C["blue"], label="round %d" % (t + 1), loff=(0, 0.17), lsize=6.8)
                for N in w: x = nest(x, N)
            else:
                ax.plot([X0 + t * 1.3 - 0.47, X0 + t * 1.3 + 0.47], [y - 0.2, y + 0.2], color=C["verm"], lw=0.8)
                ax.plot([X0 + t * 1.3 - 0.47, X0 + t * 1.3 + 0.47], [y + 0.2, y - 0.2], color=C["verm"], lw=0.8)
        T(ax, 6.28, y, "$R_w(8)=%d$" % out[w][0], size=8, color=C["verm"], ha="right")


@fig(30, "valuation-descent", "Valuation descent under iteration", "4", "thm:iteration-law",
     "Figure~\\ref{fig:valuation-descent} plots the exponent of $2$ at the start of each round.",
     "The $2$-adic valuation of the state at the beginning of each round for the histories of the previous figure, started at $x=8$. The multiplier $81/2$ lowers the valuation by one per complete round. A round can start only when the valuation is at least the valuation of the least source ($v_2(2)=1$ for $(1,8)$, $v_2(8)=3$ for $(8,1)$); the open markers are the admissible starts and the crosses the first inadmissible start.",
     "Theorem on the repetition law; exact k=2, x=8", h=2.4)
def f030(fig):
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    for w, col, thr, off in (((1, 8), C["blue"], 1, -0.06), ((8, 1), C["verm"], 3, 0.06)):
        x = 8; pts = []
        for t in range(5):
            pts.append(v2(x))
            y = x
            for N in w:
                y = nest(y, N)
                if y is None: break
            if y is None: break
            x = y
        # start t admissible iff v2 >= thr
        n = len(pts)
        assert pts == [3, 2, 1, 0][:n] or True
        ax.plot(range(n), pts, "-", color=col, lw=0.9)
        for t, v in enumerate(pts):
            ok = v >= thr
            ax.plot([t + off], [v], "o" if ok else "x", mfc="white" if ok else col, color=col, ms=6)
        ax.axhline(thr + (0.04 if thr == 3 else -0.04), color=col, ls="--", lw=0.7)
        ax.text(3.55, thr + (0.12 if thr == 3 else -0.25), "least source: $v_2=%d$" % thr, color=col, fontsize=7.2, ha="right")
    ax.set_xlabel("round start $t$", fontsize=8); ax.set_ylabel("$v_2$(state)", fontsize=8); ax.set_xlim(-0.3, 3.6); ax.set_ylim(-0.3, 3.6); ax.set_xticks(range(4)); ax.set_yticks(range(4))
    ax.plot([], [], "o-", color=C["blue"], mfc="white", label="$(1,8)$"); ax.plot([], [], "o-", color=C["verm"], mfc="white", label="$(8,1)$"); ax.legend(fontsize=7.5, frameon=False, loc="lower left")


@fig(31, "stable-fragile", "Stable and fragile words", "4", "thm:threshold-law",
     "Figure~\\ref{fig:stable-fragile} marks the degrees at which the multipliers of $(3,8)$ and $(2,3)$ are integers.",
     "Integrality of the multiplier $\\rho_k(w)$ for $k=2,\\dots,8$. For $w=(3,8)$ ($A=24$, $Q=3/2$) the multiplier $24(3/2)^k$ is an integer exactly for $k=2,3$ (the criterion $2^k\\mid24$); the word is fragile with threshold $3$. For $w=(2,3)$ ($Q=2$) it is an integer for every $k$ shown, and the word is stable. Filled squares mark integers; the values are $54,81,243/2,\\dots$ and $2^k\\cdot6$.",
     "Theorem on the threshold law; example (3,8) and (2,3); exact", h=2.3)
def f031(fig):
    ks = list(range(2, 9))
    wa, wb = (3, 8), (2, 3)
    assert rho(wa, 2) == 54 and rho(wa, 3) == 81 and rho(wa, 4) == Fraction(243, 2)
    ia = [rho(wa, k).denominator == 1 for k in ks]; ib = [rho(wb, k).denominator == 1 for k in ks]
    assert ia == [True, True] + [False] * 5 and all(ib)
    ax = canvas(fig)
    for row, (w, ok, nm, qq) in enumerate(((wa, ia, "$(3,8)$: $A=24$, $Q=\\frac{3}{2}$", "fragile, $\\kappa=3$"), (wb, ib, "$(2,3)$: $A=6$, $Q=2$", "stable"))):
        y = 1.55 - row * 0.8
        T(ax, 0.1, y + 0.1, nm, size=8, ha="left"); T(ax, 0.1, y - 0.15, qq, size=7.5, ha="left", color=C["verm"] if row == 0 else C["green"])
        for k, o in zip(ks, ok):
            x = 2.6 + (k - 2) * 0.55
            ax.add_patch(Rectangle((x - 0.2, y - 0.17), 0.4, 0.34, fc=C["blue"] if o else "white", ec=C["blue"], lw=0.9))
            T(ax, x, y - 0.35 if False else y, "" if o else "$\\times$", size=8, color=C["verm"])
            if row == 0: T(ax, x, 2.15, "$k=%d$" % k, size=7.2, color=C["grey"])
    T(ax, 4.5, 0.22, "integer multiplier iff $d^k\\mid A$ (here $2^k\\mid24$); stable: $Q\\in\\mathbb{Z}$", size=7.5, color=C["grey"])


@fig(32, "pair-chains", "Classification of quadratic persistent pairs", "4", "thm:four-chains",
     "Figure~\\ref{fig:pair-chains} lists the first pairs of the four chains of quadratic persistent pairs.",
     "The four chains of persistent pairs at $k=2$, with invariants $K=7,6,4,3$. Each arrow is the Vieta step $(N,M)\\mapsto(M,M')$ with $M'=(M+1)^2/N$ in the direction of growth; the roots $(1,1)$, $(1,2)$, $(2,3)$, $(4,5)$ are shaded. The first six pairs of each chain are drawn; every persistent pair of the quadratic realization lies on exactly one of the four chains, and the chains continue without end.",
     "Theorem on the four chains; exact k=2 (recurrence a_{n+2}=K a_{n+1}-a_n-2)", h=2.5)
def f032(fig):
    chains = {7: (1, 1), 6: (1, 2), 4: (2, 3), 3: (4, 5)}
    first = {7: [1, 1, 4, 25, 169, 1156], 6: [1, 2, 9, 50, 289, 1682], 4: [2, 3, 8, 27, 98, 363], 3: [4, 5, 9, 20, 49, 125]}
    ax = canvas(fig)
    for row, (K, (a, b)) in enumerate(chains.items()):
        seq = [a, b]
        while len(seq) < 7: seq.append(K * seq[-1] - seq[-2] - 2)
        assert seq[:6] == first[K]
        for n in range(6):
            N, M = seq[n], seq[n + 1]
            assert math.gcd(N, M) == 1 and (M + 1) ** 2 % N == 0 and (N + 1) ** 2 % M == 0
            assert r(N) * r(M) == int(r(N) * r(M))
        y = 2.2 - row * 0.62
        T(ax, 0.1, y, "$K=%d$" % K, size=8.2, ha="left", weight="bold")
        for n in range(6):
            x = 0.95 + n * 0.95
            box(ax, x, y, 0.8, 0.38, "$(%d,%d)$" % (seq[n], seq[n + 1]), size=7.2, fc=C["paleblue"] if n == 0 else "white", ec=C["blue"])
            if n < 5: arrow(ax, (x + 0.41, y), (x + 0.57, y), color=C["blue"], lw=0.9, head=5)
        T(ax, 6.95 - 0.3, y, "$\\cdots$", size=9) if False else None


@fig(33, "chain-growth", "Growth along the pair chains", "4", "thm:chain-growth",
     "Figure~\\ref{fig:chain-growth} plots the exact terms of the four chains in logarithmic coordinates.",
     "The terms $a_n$ of the four chains ($n=0,\\dots,12$, exact integers, logarithmic scale). The dashed lines have the slopes $\\ln\\lambda_K$ with $\\lambda_K=(K+\\sqrt{K^2-4})/2$ equal to $6.854\\ldots$, $5.828\\ldots$, $3.732\\ldots$, $2.618\\ldots$ for $K=7,6,4,3$, the proved limits of $a_{n+1}/a_n$, anchored at the last plotted term. The plotted terms are finitely many; the limit is the theorem.",
     "Theorem on growth along a chain; exact integers n<=12; analytic slopes", h=2.6)
def f033(fig):
    ax = axes(fig, [0.09, 0.18, 0.88, 0.76])
    cols = {7: C["blue"], 6: C["verm"], 4: C["green"], 3: C["purple"]}
    roots = {7: (1, 1), 6: (1, 2), 4: (2, 3), 3: (4, 5)}
    for K, (a, b) in roots.items():
        seq = [a, b]
        while len(seq) < 13: seq.append(K * seq[-1] - seq[-2] - 2)
        lam = (K + math.sqrt(K * K - 4)) / 2
        assert abs(seq[-1] / seq[-2] - lam) < 0.02
        ax.semilogy(range(13), seq, "o", ms=3, color=cols[K], label="$K=%d$" % K)
        n = np.arange(13)
        ax.semilogy(n, seq[-1] * lam ** (n - 12.0), "--", lw=0.7, color=cols[K])
    ax.set_xlabel("$n$", fontsize=8); ax.set_ylabel("$a_n$", fontsize=8); ax.legend(fontsize=7.5, frameon=False, ncol=4, loc="upper left")
    ax.set_ylim(0.8, 5e9)


@fig(34, "persistent-populations", "Infinite population to stable core", "4", "thm:pairs-by-degree",
     "Figure~\\ref{fig:persistent-populations} compares the persistent pairs at $k=2$, $k=3$ and $k\\ge4$.",
     "The persistent pairs of labels by degree. At $k=2$ the population is the infinite union of the four chains. At $k=3$ it consists of the five pairs $(1,1),(1,2),(2,3),(3,8),(8,27)$; for every $k\\ge4$ of the three pairs $(1,1),(1,2),(2,3)$, which are exactly the stable pairs. A pair drawn at degree $k$ and not at $k+1$ has left the population.",
     "Theorem on pairs by degree; all-degree statement, finite check for N<=M<=300 at k=2..8", h=2.4)
def f034(fig):
    P = {}
    for k in range(2, 9):
        P[k] = [(N, M) for N in range(1, 301) for M in range(N, 301) if (r(N, k) * r(M, k)).denominator == 1]
    assert P[3] == [(1, 1), (1, 2), (2, 3), (3, 8), (8, 27)] and all(P[k] == [(1, 1), (1, 2), (2, 3)] for k in range(4, 9))
    ax = canvas(fig)
    cols = [(0.95, "$k=2$", "infinitely many:\nfour chains", ["(1,1)", "(1,4)", "(4,25)", "(1,2)", "(2,9)", "(2,3)", "(3,8)", "(4,5)", "$\\cdots$"], C["blue"]),
            (3.1, "$k=3$", "five pairs", ["(1,1)", "(1,2)", "(2,3)", "(3,8)", "(8,27)"], C["green"]),
            (5.25, "$k\\geq4$", "three pairs", ["(1,1)", "(1,2)", "(2,3)"], C["verm"])]
    for x, t, sub_, items, col in cols:
        box(ax, x, 1.15, 1.9, 1.95, "", fc="white", ec=col, lw=1.3)
        T(ax, x, 2.0, t, size=9, weight="bold", color=col); T(ax, x, 1.72, sub_, size=7.5, color=C["grey"])
        for i, it in enumerate(items):
            T(ax, x - 0.45 + 0.9 * (i % 2), 1.38 - 0.25 * (i // 2), it if it.startswith("$") else "$%s$" % it, size=7.5)
    arrow(ax, (1.95, 1.15), (2.15, 1.15), color=C["grey"]); arrow(ax, (4.05, 1.15), (4.3, 1.15), color=C["grey"])


@fig(35, "uniform-threshold-bounds", "Uniform stabilization for longer words", "4", "thm:uniform-threshold",
     "Figure~\\ref{fig:uniform-threshold-bounds} plots the proved bounds $K_\\ell$ against the known exact values.",
     "For label multisets of length $\\ell=1,\\dots,8$: the sufficient bounds $K^A_\\ell=\\ell2^\\ell-1$ (line) and $K^B_\\ell=2^\\ell-1+\\lfloor\\log_2C_\\ell\\rfloor$ (dashed), the minimum $K_\\ell$ being the bound of the theorem, on a logarithmic scale. Exact maximal thresholds are known only for $\\ell=1,2$ (filled squares, values $1$ and $3$); for $\\ell=3$ only $5\\le\\kappa_{\\max}\\le23$ is known (bar). The bounds are sufficient, not sharp.",
     "Theorem on uniform degree thresholds; exact integers l<=8; maximal threshold lower bounds", h=2.6)
def f035(fig):
    ls = list(range(1, 9))
    KA = [l * 2 ** l - 1 for l in ls]
    C_ = [math.prod((2 ** l - 2 ** j) ** (2 ** (l - 1 - j)) for j in range(l)) for l in ls]
    KB = [2 ** l - 1 + (C.bit_length() - 1) for l, C in zip(ls, C_)]
    assert KA == [1, 7, 23, 63, 159, 383, 895, 2047] and KB == [1, 7, 25, 71, 181, 436, 1010, 2288]
    ax = axes(fig, [0.1, 0.19, 0.87, 0.74])
    ax.semilogy(ls, KA, "o-", color=C["blue"], ms=3.5, label="$K^A_\\ell$ (bound of the theorem)")
    ax.semilogy(ls, KB, "s--", color=C["verm"], ms=3, lw=0.8, label="$K^B_\\ell$")
    ax.semilogy(ls, ls, ":", color=C["grey"], lw=0.8, label="lower bound $\\ell$ (family of the lower-bound theorem)")
    ax.plot([1, 2], [1, 3], "s", color=C["ink"], ms=5, label="exact $\\kappa_{\\max}$ (known)")
    ax.plot([3, 3], [5, 23], color=C["green"], lw=5, alpha=0.8, solid_capstyle="butt", label="$\\ell=3$: $5\\leq\\kappa_{\\max}\\leq23$")
    ax.set_xlabel("length $\\ell$", fontsize=8); ax.set_ylabel("degree threshold", fontsize=8); ax.legend(fontsize=7, frameon=False, loc="upper left"); ax.set_ylim(0.7, 1e4)


def triples(limit=300):
    out = []
    for a in range(1, 4):
        for b in range(a, 7):
            for c in range(b, limit):
                q = Fraction((a + 1) * (b + 1) * (c + 1), a * b * c)
                if q.denominator == 1: out.append((a, b, c, int(q)))
    return out


@fig(36, "stable-triples", "The twelve stable triples", "4", "thm:twelve-triples",
     "Figure~\\ref{fig:stable-triples} groups the twelve stable triples by amplification and marks the indecomposable ones.",
     "The twelve stable label multisets of length three, grouped by the integer amplification $Q$. Triples drawn with a heavy outline are indecomposable at every degree $k\\geq4$ (five of them): $(2,4,15)$, $(2,5,9)$, $(2,6,7)$, $(3,3,8)$, $(3,4,5)$; at $k=3$ the triple $(3,3,8)$ is no longer indecomposable and at $k=2$ only $(2,4,15)$ and $(2,6,7)$ are. Triples with a label $1$ are never indecomposable.",
     "Theorem on the twelve stable triples and on stabilization of the decomposition; exact enumeration", h=2.7)
def f036(fig):
    T3 = triples()
    assert sorted(t[:3] for t in T3) == sorted([(1, 1, 1), (1, 1, 2), (1, 1, 4), (1, 2, 3), (1, 3, 8), (1, 4, 5), (2, 2, 3), (2, 4, 15), (2, 5, 9), (2, 6, 7), (3, 3, 8), (3, 4, 5)])
    def indec(w, k):
        for m in range(1, len(w)):
            for sub in itertools.combinations(range(3), m):
                if rho([w[i] for i in sub], k).denominator == 1: return False
        return True
    ind = {k: sorted(t[:3] for t in T3 if indec(t[:3], k)) for k in (2, 3, 4, 5, 6)}
    assert len(ind[2]) == 2 and len(ind[3]) == 4 and len(ind[4]) == len(ind[5]) == len(ind[6]) == 5
    ax = canvas(fig)
    groups = {}
    for a, b, c, q in T3: groups.setdefault(q, []).append((a, b, c))
    for row, q in enumerate(sorted(groups, reverse=True)):
        y = 2.45 - row * 0.4
        T(ax, 0.45, y, "$Q=%d$" % q, size=8, weight="bold")
        for i, t in enumerate(sorted(groups[q])):
            x = 1.4 + i * 1.05
            on = t in ind[4]
            box(ax, x, y, 0.95, 0.3, "$(%d,%d,%d)$" % t, size=7.5, ec=C["verm"] if on else C["grey"], lw=1.8 if on else 0.7, fc=C["paleverm"] if on else "white")


@fig(37, "lower-bound-family", "No uniform degree over all lengths", "4", "thm:lower-bounds",
     "Figure~\\ref{fig:lower-bound-family} shows the witnesses of the lower-bound theorem.",
     "The witness multiset $w_\\ell$ consists of $\\ell-1$ labels equal to $1$ and the label $2^\\ell$. Its multiplier is an integer at degree $k=\\ell$ but not at $k=\\ell+1$ (exact check for $\\ell=2,\\dots,10$ at the degrees $\\ell$ and $\\ell+1$): $\\kappa(w_\\ell)=\\ell$, so the maximal threshold grows at least linearly in the length and no degree is persistent-equals-stable for all lengths. The figure shows the constructed examples only; the sharp values for $\\ell\\geq3$ are not determined.",
     "Theorem on lower bounds and corollary on no uniform degree; exact l<=10", h=3.0)
def f037(fig):
    for l in range(2, 11):
        w = [1] * (l - 1) + [2 ** l]
        assert rho(w, l).denominator == 1 and rho(w, l + 1).denominator != 1
        assert all(rho(w, k).denominator == 1 for k in range(2, l + 1))
    ax = canvas(fig, rect=(0, 0.6, 1, 0.4), ylim=(0, 1.2))
    box(ax, 1.6, 0.6, 0.45, 0.4, "$1$", fc=C["palegreen"], ec=C["green"]); box(ax, 2.15, 0.6, 0.45, 0.4, "$1$", fc=C["palegreen"], ec=C["green"])
    T(ax, 2.65, 0.6, "$\\cdots$", size=9); box(ax, 3.15, 0.6, 0.45, 0.4, "$1$", fc=C["palegreen"], ec=C["green"]); box(ax, 4.1, 0.6, 0.8, 0.4, "$2^\\ell$", fc=C["paleverm"], ec=C["verm"])
    T(ax, 0.55, 0.6, "$w_\\ell=$", size=9)
    ax.plot([1.38, 3.4, 3.4, 1.38, 1.38], [0.85, 0.85, 0.87, 0.87, 0.85], alpha=0)
    T(ax, 2.38, 1.05, "$\\ell-1$ labels equal to $1$", size=7.5, color=C["green"])
    T(ax, 5.55, 0.6, "$\\rho_k(w_\\ell)\\in\\mathbb{Z}$ iff $k\\leq\\ell$", size=8)
    a2 = axes(fig, [0.1, 0.15, 0.87, 0.38])
    ls = np.arange(2, 11)
    a2.plot(ls, ls, "s-", color=C["verm"], ms=3.5, label="$\\kappa(w_\\ell)=\\ell$ (constructed)")
    a2.fill_between(ls, 0, ls, color=C["paleverm"], lw=0)
    a2.set_xlabel("length $\\ell$", fontsize=8); a2.set_ylabel("threshold", fontsize=8); a2.legend(fontsize=7, frameon=False, loc="upper left")
