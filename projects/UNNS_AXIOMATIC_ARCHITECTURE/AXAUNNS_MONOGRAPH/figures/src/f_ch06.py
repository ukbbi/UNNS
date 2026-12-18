from figstyle import *
from sympy import factorint, divisors
from f_ch03 import r, nest
from f_ch04 import rho
from f_ch05 import tau, lcm, vp
import math, itertools


def spectrum(c, k=2):
    return sorted({tau(w, k)[0] for w in set(itertools.permutations(c))})


def fibre(rh, k=2):
    """all label multisets with multiplier rh (exact search, last label solved)."""
    rh = Fraction(rh); out = set()
    def isqrt(n): 
        s = math.isqrt(n); return s if s * s == n else None
    def solve(t):
        # (N+1)^k / N^(k-1) = t ; k=2 only: N^2 + (2-t)N + 1 = 0
        assert k == 2
        if t < 4: return None
        # t rational p/q: q N^2 + (2q-p) N + q = 0
        p, q = t.numerator, t.denominator
        disc = (2 * q - p) ** 2 - 4 * q * q
        if disc < 0: return None
        s = isqrt(disc)
        if s is None: return None
        res = []
        for sg in (1, -1):
            num = (p - 2 * q) + sg * s
            if num > 0 and num % (2 * q) == 0: res.append(num // (2 * q))
        return res
    def rec(prefix, rem, lo):
        for N in solve(rem) or []:
            if N >= lo: out.add(tuple(prefix + [N]))
        N = lo
        while True:
            rN = r(N, k)
            if rN * 4 > rem: break
            rec(prefix + [N], rem / rN, N)
            N += 1
    rec([], rh, 1)
    return sorted(out, key=lambda c: (len(c), c))


def fibre_graph(rh):
    F = fibre(rh); S = {c: set(spectrum(c)) for c in F}
    edges = [(a, b, sorted(S[a] & S[b])) for a, b in itertools.combinations(F, 2) if S[a] & S[b]]
    return F, S, edges


def draw_fibre(ax, F, S, edges, pos, w=1.7, h=0.9, size=7.2, cols=None):
    for a, b, common in edges:
        arrow(ax, pos[a], pos[b], kind="line", color=C["green"], lw=2.0, label="adjacent: %s" % ",".join(map(str, common)), loff=(0, 0.16), lsize=7.2)
    for i, c in enumerate(F):
        col = (cols or [C["blue"], C["verm"], C["green"]])[i % 3]
        box(ax, pos[c][0], pos[c][1], w, h, "$(%s)$\n$\\mathcal{D}=\\{%s\\}$" % (",".join(map(str, c)), ",".join(map(str, sorted(S[c])))), size=size, fc="white", ec=col, lw=1.4)


@fig(45, "commutative-quotient-vs-free", "Free commutativization versus commutative quotient", "6", "def:commutative-quotient",
     "Figure~\\ref{fig:commutative-quotient-vs-free} compares permuting labels with the commutative quotient of transformations.",
     "Two stages of identification at $k=2$. Permuting the labels of a history gives a label multiset; this is the free commutative image. The universal commutative quotient identifies further: the transformations of the label multisets $(1,2,4)$ and $(8,9)$ (same multiplier $225/2$, spectra $\\{2,4,8\\}$ and $\\{8,18\\}$ meeting at $8$) are identified, although the multisets differ. It is not the free commutative monoid on the labels.",
     "Definition and theorem on the commutative quotient; exact k=2", h=2.6)
def f045(fig):
    F, S, E = fibre_graph(Fraction(225, 2))
    assert F == [(8, 9), (1, 2, 4)] and S[(1, 2, 4)] == {2, 4, 8} and S[(8, 9)] == {8, 18} and len(E) == 1 and E[0][2] == [8]
    ax = canvas(fig)
    cols = [("histories\n(words)", 0.8), ("label multisets\n(permutations identified)", 2.55), ("elements of $\\mathcal{C}_2$\n(transformations)", 4.55)]
    for t, x in cols: T(ax, x, 2.35, t, size=7.8, weight="bold")
    for y, w in ((1.7, "$(1,2,4)$"), (1.2, "$(2,4,1)$"), (0.7, "$(8,9)$"), (0.2, "$(9,8)$")):
        box(ax, 0.8, y, 1.0, 0.34, w, size=7.5)
    box(ax, 2.55, 1.45, 1.1, 0.4, "$\\{1,2,4\\}$", size=8, ec=C["blue"], fc=C["paleblue"]); box(ax, 2.55, 0.45, 1.1, 0.4, "$\\{8,9\\}$", size=8, ec=C["verm"], fc=C["paleverm"])
    box(ax, 4.55, 0.95, 1.4, 0.5, "one class over $\\frac{225}{2}$", size=7.5, ec=C["green"], fc=C["palegreen"])
    arrow(ax, (1.3, 1.7), (2.0, 1.55), color=C["blue"]); arrow(ax, (1.3, 1.2), (2.0, 1.4), color=C["blue"]); arrow(ax, (1.3, 0.7), (2.0, 0.5), color=C["verm"]); arrow(ax, (1.3, 0.2), (2.0, 0.4), color=C["verm"])
    arrow(ax, (3.1, 1.4), (3.85, 1.05), color=C["green"]); arrow(ax, (3.1, 0.5), (3.85, 0.85), color=C["green"], label="common least\nsource $8$", loff=(0.45, -0.38), lsize=8.4)
    T(ax, 5.55, 1.95, "extra identification from\nequal transformations", size=7, color=C["green"], ha="center")


@fig(46, "fibre-connected", "A connected multiplier fibre", "6", "ex:three-fibres",
     "Figure~\\ref{fig:fibre-connected} draws the fibre over $225/2$.",
     "The fibre graph over $\\rho=225/2$ at $k=2$ has the two vertices $(1,2,4)$ and $(8,9)$. Their domain spectra $\\{2,4,8\\}$ and $\\{8,18\\}$ share the least source $8$, so the vertices are adjacent and the graph is connected: a single element of the commutative quotient lies over $225/2$.",
     "Example of three fibres at k=2; exact search", h=1.6)
def f046(fig):
    F, S, E = fibre_graph(Fraction(225, 2)); assert len(F) == 2 and len(E) == 1
    ax = canvas(fig)
    draw_fibre(ax, F, S, E, {(1, 2, 4): (1.6, 0.8), (8, 9): (4.7, 0.8)}, w=2.0, h=0.8, size=8)
    T(ax, 3.15, 1.4, "one connected component", size=7.5, color=C["grey"])


@fig(47, "fibre-disconnected", "A disconnected multiplier fibre", "6", "ex:three-fibres",
     "Figure~\\ref{fig:fibre-disconnected} draws the fibre over $288$.",
     "The fibre over $\\rho=288$ at $k=2$ consists of $(1,1,1,2)$ with spectrum $\\{1,2\\}$ and $(3,3,8)$ with spectrum $\\{3,8,9\\}$. The spectra have no common element, so there is no edge: two components, and two different elements of the commutative quotient with the same multiplier. The obstruction is the absence of a common least source, not the disjointness of the domains (both domains are infinite sets of multiples).",
     "Example of three fibres at k=2; exact search", h=1.6)
def f047(fig):
    F, S, E = fibre_graph(288)
    assert set(F) == {(1, 1, 1, 2), (3, 3, 8)} and S[(1, 1, 1, 2)] == {1, 2} and S[(3, 3, 8)] == {3, 8, 9} and E == []
    ax = canvas(fig)
    draw_fibre(ax, [(1, 1, 1, 2), (3, 3, 8)], S, E, {(1, 1, 1, 2): (1.6, 0.8), (3, 3, 8): (4.7, 0.8)}, w=2.0, h=0.8, size=8)
    T(ax, 3.15, 0.8, "no common\nleast source", size=7.5, color=C["verm"])


@fig(48, "fibre-three-components", "A fibre with three components", "6", "ex:three-components",
     "Figure~\\ref{fig:fibre-three-components} draws the fibre over $73984/7$.",
     "The fibre over $\\rho=73984/7$ at $k=2$ has exactly three label multisets with pairwise disjoint complete spectra, hence three components and no edges. This exhibits at least three components in one fibre; it does not say that three is the maximum.",
     "Example of a fibre with three components; exact search at k=2", h=2.0)
def f048(fig):
    F, S, E = fibre_graph(Fraction(73984, 7))
    assert set(F) == {(1, 1, 1, 7, 16), (5, 15, 84), (11, 21, 33)} and E == []
    F = [(1, 1, 1, 7, 16), (5, 15, 84), (11, 21, 33)]
    assert sorted(S[(1, 1, 1, 7, 16)]) == [7, 28, 112] and sorted(S[(5, 15, 84)]) == [35, 84, 175, 252, 315, 525] and sorted(S[(11, 21, 33)]) == [21, 63, 77, 693, 847, 2541]
    ax = canvas(fig)
    pos = {F[0]: (3.15, 1.55), F[1]: (1.2, 0.5), F[2]: (5.1, 0.5)}
    for i, c in enumerate(F):
        col = [C["blue"], C["verm"], C["green"]][i]
        x, y = pos[c]
        box(ax, x, y, 2.1 if i else 1.6, 0.72, "$(%s)$\n$\\{%s\\}$" % (",".join(map(str, c)), ",".join(map(str, sorted(S[c])))), size=7, ec=col, lw=1.4)
    T(ax, 3.15, 0.5, "no edges", size=8, color=C["grey"])


@fig(49, "fibre-finiteness", "Why a fibre is finite", "6", "prop:fibre-finite",
     "Figure~\\ref{fig:fibre-finiteness} shows selected branches of the finite search for the fibre over $225/2$.",
     "Selected branches of the finite search for the fibre over $\\rho=225/2$ at $k=2$; the complete enumeration, run by the script that generates the figure, returns exactly $(1,2,4)$ and $(8,9)$. Every multiplier $r_2(N)$ is at least $4$ and exceeds $N$, so a multiset has at most $\\lfloor\\log_4\\rho\\rfloor=3$ labels, each less than $\\rho$. The search divides $\\rho$ successively by $r_2(N)$ in non-decreasing order of labels. Below the last possible depth the remaining quotient may be a product of further multipliers and the search continues; at the last possible depth it must equal a single multiplier $r_2(N)$ with $N$ not smaller than the previous label. A tick marks such a single multiplier and a cross a quotient that is not one at that depth.",
     "Proposition on finiteness of fibres; exact k=2, rho=225/2; complete enumeration asserted in the script", h=3.4)
def f049(fig):
    assert math.floor(math.log(112.5, 4)) == 3
    ax = canvas(fig, ylim=(-0.3, 3.1))
    rho0 = Fraction(225, 2)
    def enum(rem, lo, depth, cur):
        out = []
        if depth == 0: return out
        for N in range(lo, 113):
            q = rem / r(N)
            if q == 1: out.append(tuple(cur + [N]))
            elif q > 1: out += enum(q, N, depth - 1, cur + [N])
        return out
    assert sorted(enum(rho0, 1, 3, [])) == [(1, 2, 4), (8, 9)]
    def isr(t):
        for N in range(1, 200):
            if r(N) == t: return N
    T(ax, 3.15, 3.0, "selected branches;  remaining quotient $\\rho/\\prod r_2(N_i)$;  length $\\leq3$,  labels $<112.5$", size=7.5, color=C["grey"])
    box(ax, 0.55, 1.3, 0.95, 0.4, "$\\frac{225}{2}$", size=8.5, ec=C["blue"], fc=C["paleblue"])
    branches = [(1, 2.1), (2, 0.9), (8, 0.0)]
    for N, y in branches:
        rem = rho0 / r(N)
        box(ax, 2.0, y, 1.15, 0.4, "$N_1=%d$:  $\\frac{%d}{%d}$" % (N, rem.numerator, rem.denominator), size=7.2)
        arrow(ax, (1.03, 1.3), (1.42, y), color=C["ink"], lw=0.8, head=5)
    def leaf(x, y, N1, N2):
        rem = rho0 / r(N1) / r(N2)
        sol = isr(rem)
        ok = sol is not None and sol >= N2
        box(ax, x, y, 1.15, 0.34, "$N_2=%d$:  $\\frac{%d}{%d}$" % (N2, rem.numerator, rem.denominator), size=6.8)
        ex = "$\\checkmark\\ N_3=%d$" % sol if ok else "$\\times$"
        T(ax, x + 0.65, y, ex, size=7, color=C["green"] if ok else C["verm"], ha="left")
        return ok, sol
    res = []
    for yy, (n1, n2) in zip((2.6, 2.15, 1.7, 1.15, 0.7), ((1, 1), (1, 2), (1, 3), (2, 2), (2, 4))):
        res.append(leaf(4.1, yy, n1, n2))
    for yy in (2.6, 2.15, 1.7): arrow(ax, (2.58, 2.1), (3.52, yy), color=C["ink"], lw=0.6, head=4)
    for yy in (1.15, 0.7): arrow(ax, (2.58, 0.9), (3.52, yy), color=C["ink"], lw=0.6, head=4)
    rem8 = rho0 / r(8); assert isr(rem8) == 9
    T(ax, 3.4, 0.0, "$\\checkmark\\ N_2=9$ : $(8,9)$", size=7.2, color=C["green"], ha="left")
    arrow(ax, (2.58, 0.0), (3.35, 0.0), color=C["ink"], lw=0.6, head=4)
    assert (True, 4) in res
    T(ax, 6.0, 1.3, "found:\n$(1,2,4)$,\n$(8,9)$", size=7.5, color=C["green"])


@fig(50, "fibre-parametrization", "Exact fibre parametrization", "6", "thm:fibre-parametrization",
     "Figure~\\ref{fig:fibre-parametrization} enumerates the parameters $(a,b)$ for the fibre over $225/2$.",
     "Parameters $(a,b)$ of the parametrization theorem for the fibre containing $c_0=(1,2,4)$ at $k=2$, where $A_0=8$, $B_0=30$, $Q_0=15/4$. The admissible pairs satisfy $\\gcd(a,b)=1$, $b^2\\mid8$, $b\\mid30$, $1\\leq a<bQ_0$ and give $A=A_0a^2/b^2$, $B=B_0a/b$. Pairs for which the product fibre $\\Pi(A,B)$ is non-empty are shaded: $(1,1)$ with $(1,2,4)$ and $(3,1)$ with $(8,9)$. The fibre is the union of the product fibres over all pairs.",
     "Theorem on parametrization of a fibre in every degree; exact k=2", h=2.6)
def f050(fig):
    A0, B0, Q0, k = 8, 30, Fraction(30, 8), 2
    pairs = []
    for b in range(1, 20):
        for a in range(1, 100):
            if math.gcd(a, b) == 1 and A0 % b ** k == 0 and B0 % b ** (k - 1) == 0 and a < b * Q0:
                pairs.append((a, b))
    def prodfib(A, B):
        out = []
        def rec(rem_a, rem_b, lo, pre):
            if rem_a == 1 and rem_b == 1: out.append(tuple(pre)); return
            for N in range(lo, rem_a + 1):
                if rem_a % N == 0 and rem_b % (N + 1) == 0: rec(rem_a // N, rem_b // (N + 1), N, pre + [N])
        rec(A, B, 1, []); return out
    data = {}
    for a, b in pairs:
        A = Fraction(A0 * a ** k, b ** k); B = Fraction(B0 * a ** (k - 1), b ** (k - 1))
        assert A.denominator == 1 and B.denominator == 1
        data[(a, b)] = (int(A), int(B), prodfib(int(A), int(B)))
    nonempty = {ab: v[2] for ab, v in data.items() if v[2]}
    assert nonempty == {(1, 1): [(1, 2, 4)], (3, 1): [(8, 9)]}, nonempty
    ax = canvas(fig)
    T(ax, 3.15, 2.45, "$(a,b)$ admissible for $c_0=(1,2,4)$: $A=8a^2/b^2$, $B=30a/b$", size=8)
    for i, ((a, b), (A, B, fb)) in enumerate(sorted(data.items(), key=lambda kv: (kv[0][1], kv[0][0]))):
        row = 0 if b == 1 else 1
        col = sum(1 for kk in data if (kk[1] == 1) == (b == 1) and kk < (a, b) if kk[1] == b and kk[0] < a)
        x = 0.9 + ((a - 1) // 2 if b == 2 else a - 1) * 1.45
        y = 1.55 if b == 1 else 0.6
        on = bool(fb)
        box(ax, x, y, 1.3, 0.62, "$(%d,%d)$\n$A=%d,\\ B=%d$" % (a, b, A, B), size=7, fc=C["palegreen"] if on else "white", ec=C["green"] if on else C["grey"], lw=1.4 if on else 0.7)
        if on: T(ax, x, y - 0.5, "$\\Pi=\\{(%s)\\}$" % ",".join(map(str, fb[0])), size=7.2, color=C["green"])
    T(ax, 6.2, 1.55, "$b=1$", size=7.5, color=C["grey"], ha="right"); T(ax, 6.2, 0.6, "$b=2$", size=7.5, color=C["grey"], ha="right")


@fig(51, "separation-witness", "All-degree separation witness", "6", "thm:universal-separation",
     "Figure~\\ref{fig:separation-witness} compares the witnesses $U$ and $V$ of the separation theorem.",
     "The multisets $U=(4,14,15)$ and $V=(5,7,24)$ have $A=840$ and $B=1200$ and hence the same multiplier $B^k/A^{k-1}$ in every degree $k\\geq2$. Their domain spectra are disjoint in every degree: at $k=2$ they are $\\{14,56,84,105\\}$ and $\\{21,35,70,168\\}$ (computed from the six orderings of each); in general the least sources are the numbers of the table of the lemma on spectra. The fibre is $\\{U,V\\}$ and has two components.",
     "Theorem on universal separation; lemma on spectra; exact k=2, 3", h=2.1)
def f051(fig):
    U, V = (4, 14, 15), (5, 7, 24)
    assert math.prod(U) == math.prod(V) == 840 and math.prod(n + 1 for n in U) == math.prod(n + 1 for n in V) == 1200
    for k in (2, 3):
        sU, sV = set(spectrum(U, k)), set(spectrum(V, k)); assert not (sU & sV) and rho(U, k) == rho(V, k)
    sU, sV = spectrum(U, 2), spectrum(V, 2)
    assert sU == [14, 56, 84, 105] and sV == [21, 35, 70, 168]
    ax = canvas(fig)
    box(ax, 1.4, 1.2, 2.0, 0.9, "$U=(4,14,15)$\n$\\mathcal{D}_2=\\{%s\\}$" % ",".join(map(str, sU)), size=8, ec=C["blue"], fc=C["paleblue"])
    box(ax, 4.9, 1.2, 2.0, 0.9, "$V=(5,7,24)$\n$\\mathcal{D}_2=\\{%s\\}$" % ",".join(map(str, sV)), size=8, ec=C["verm"], fc=C["paleverm"])
    T(ax, 3.15, 1.35, "$A=840,\\ B=1200$\n$\\rho_k=\\dfrac{1200^k}{840^{k-1}}$", size=8) if False else T(ax, 3.15, 1.35, "same $A=840$, $B=1200$", size=8)
    T(ax, 3.15, 1.0, "disjoint spectra: no edge", size=7.5, color=C["verm"])
    T(ax, 3.15, 0.3, "multiplier $\\frac{1200^k}{840^{k-1}}$ in every degree $k\\geq2$; computed spectra shown for $k=2$", size=7.5, color=C["grey"])


@fig(52, "quotient-chain-strict", "Distinct universal abstraction requirements", "6", "thm:comparison",
     "Figure~\\ref{fig:quotient-chain-strict} places the two universal quotients of the monoid of transformations in one chain.",
     "The chain of universal quotients $\\mathcal T_k\\xrightarrow{\\alpha}\\mathcal C_k\\xrightarrow{\\beta}\\mathcal M_k$ with $\\rho_k=\\beta\\circ\\alpha$. Commutativity ($\\alpha$) and one-sided cancellation ($\\rho_k$) are different requirements: $\\ker\\alpha\\subsetneq\\ker\\rho_k$ because of the disconnected fibres (for instance the fibre over $288$ at $k=2$ and the pair $U,V$ in every degree), so $\\mathcal C_k$ is neither left nor right cancellative. A cancellative quotient is commutative; the converse fails. Scope: quotients of the monoid of partial transformations.",
     "Theorem on comparison of the two quotients; theorem on universal separation", h=2.1)
def f052(fig):
    ax = canvas(fig)
    for x, t, col in ((0.95, "$\\mathcal{T}_k$", C["blue"]), (3.15, "$\\mathcal{C}_k$", C["green"]), (5.35, "$\\mathcal{M}_k$", C["verm"])):
        box(ax, x, 1.3, 1.1, 0.6, t, size=11, ec=col, fc="white", lw=1.5)
    arrow(ax, (1.5, 1.3), (2.6, 1.3), color=C["ink"], label="$\\alpha$", loff=(0, 0.17), lsize=8.5)
    arrow(ax, (3.7, 1.3), (4.8, 1.3), color=C["ink"], label="$\\beta$", loff=(0, 0.17), lsize=8.5)
    arrow(ax, (0.95, 1.0), (5.35, 1.0), color=C["ink"], rad=0.18, label="$\\rho_k=\\beta\\circ\\alpha$", loff=(0, -0.62), lsize=8.5)
    T(ax, 3.15, 1.85, "$\\alpha$: universal commutative quotient;  $\\rho_k$: universal cancellative quotient;  $\\ker\\alpha\\subsetneq\\ker\\rho_k$", size=7.3, color=C["verm"])
    T(ax, 3.15, 0.1, "cancellative $\\Rightarrow$ commutative quotient; the converse fails", size=7.5, color=C["grey"])
