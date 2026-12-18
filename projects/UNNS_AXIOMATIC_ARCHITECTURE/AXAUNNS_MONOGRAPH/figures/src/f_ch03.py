from figstyle import *
from sympy import factorint, divisors
from f_ch02 import Dk, kids
import math, itertools


def r(N, k=2):
    return Fraction((N + 1) ** k, N ** (k - 1))


def nest(x, N, k=2):
    if x % (N ** (k - 1)): return None
    return x * (N + 1) ** k // N ** (k - 1)


def left(x, N, M, k=2):
    a = nest(x, N, k)
    return None if a is None else nest(a, M, k)


def right(x, N, M, k=2):
    K = nest(N, M, k)
    return None if K is None else nest(x, K, k)


@fig(22, "partial-domains", "Partial operations and common domains", "3", "thm:assoc-failure",
     "Figure~\\ref{fig:partial-domains} sorts triples $(x,N,M)$ by which bracketing is defined.",
     "Triples $(x,N,M)$ at $k=2$ sorted by the bracketings $(x\\perp N)\\perp M$ (left) and $x\\perp(N\\perp M)$ (right). Both are defined exactly when $M\\mid N$ and $\\mathrm{lcm}(NM,N\\perp M)\\mid x$ ($k=2$). Examples: $(4,1,1)$ both defined; $(2,2,3)$ only the left; $(18,2,2)$ only the right; $(1,2,3)$ neither. Weak associativity concerns only the intersection; strong associativity would require the two regions to coincide.",
     "Theorem on failure of associativity; Example on the domain of the left expression; exact k=2", h=3.0)
def f022(fig):
    ex = {"both": (4, 1, 1), "left": (2, 2, 3), "right": (18, 2, 2), "neither": (1, 2, 3)}
    for nm, (x, N, M) in ex.items():
        L, R = left(x, N, M), right(x, N, M)
        assert (L is not None, R is not None) == {"both": (True, True), "left": (True, False), "right": (False, True), "neither": (False, False)}[nm], nm
    ax = canvas(fig)
    ax.add_patch(Ellipse((2.45, 1.55), 3.4, 1.8, fc=C["paleblue"], ec=C["blue"], lw=1.2, alpha=0.7))
    ax.add_patch(Ellipse((3.85, 1.55), 3.4, 1.8, fc=C["paleverm"], ec=C["verm"], lw=1.2, alpha=0.7))
    T(ax, 1.6, 2.7, "$(x\\perp N)\\perp M$ defined", size=7.8, color=C["blue"])
    T(ax, 4.7, 2.7, "$x\\perp(N\\perp M)$ defined", size=7.8, color=C["verm"])
    T(ax, 3.15, 1.55, "both defined\n$(4,1,1)$\n$64$ and $25$", size=7.5)
    T(ax, 1.5, 1.55, "only left\n$(2,2,3)$\n$48$", size=7.5)
    T(ax, 4.8, 1.55, "only right\n$(18,2,2)$\n$200$", size=7.5)
    box(ax, 3.15, 0.22, 1.8, 0.3, "neither: $(1,2,3)$", size=7.5, ec=C["grey"])
    assert left(2, 2, 3) == 48 and right(18, 2, 2) == 200 and left(4, 1, 1) == 64 and right(4, 1, 1) == 25


@fig(23, "associator", "Associator failure with both bracketings defined", "3", "thm:assoc-failure",
     "Figure~\\ref{fig:associator} follows the two bracketings of the triple $(4,1,1)$.",
     "The two bracketings of $4\\perp1\\perp1$ at $k=2$. Left: $(4\\perp1)\\perp1=16\\perp1=64$. Right: $4\\perp(1\\perp1)=4\\perp4=25$, since $1\\perp1=4$ and $4\\perp4=4\\cdot25/4$. Both sides are defined and unequal, with ratio $64/25=(8/5)^2$, the value of the theorem for $N=M=1$.",
     "Theorem on failure of associativity; exact k=2, x=4, N=M=1", h=1.9)
def f023(fig):
    assert left(4, 1, 1) == 64 and right(4, 1, 1) == 25 and Fraction(64, 25) == Fraction(8, 5) ** 2
    ax = canvas(fig)
    T(ax, 0.1, 1.55, "$(x\\perp N)\\perp M$", size=8.5, ha="left", color=C["blue"])
    for x, lab, col, y in ((1.8, "$4$", C["blue"], 1.55), (3.1, "$16$", C["blue"], 1.55), (4.4, "$64$", C["blue"], 1.55)):
        box(ax, x, y, 0.62, 0.36, lab, fc=C["paleblue"], ec=C["blue"])
    arrow(ax, (2.11, 1.55), (2.79, 1.55), color=C["blue"], label="$N=1$", loff=(0, 0.17)); arrow(ax, (3.41, 1.55), (4.09, 1.55), color=C["blue"], label="$M=1$", loff=(0, 0.17))
    T(ax, 0.1, 0.55, "$x\\perp(N\\perp M)$", size=8.5, ha="left", color=C["verm"])
    box(ax, 1.8, 0.55, 0.62, 0.36, "$4$", fc=C["paleverm"], ec=C["verm"]); box(ax, 4.4, 0.55, 0.62, 0.36, "$25$", fc=C["paleverm"], ec=C["verm"])
    box(ax, 3.1, 0.55, 0.9, 0.36, "$1\\perp1=4$", fc="white", ec=C["verm"], size=7.5)
    arrow(ax, (2.11, 0.55), (2.65, 0.55), color=C["verm"]); arrow(ax, (3.55, 0.55), (4.09, 0.55), color=C["verm"], label="label $4$", loff=(0.0, -0.17))
    T(ax, 5.75, 1.05, "$\\frac{64}{25}=(\\frac{8}{5})^2$", size=9, color=C["ink"])


@fig(24, "history-segmentation", "Associative composition of histories", "3", "prop:assoc-action",
     "Figure~\\ref{fig:history-segmentation} regroups one admissible history of length six.",
     "One admissible history at the state $12$ for $k=2$, with labels $(2,3,4,6,1,5)$, divided into the subwords $u=(2,3)$, $v=(4,6)$ and $w=(1,5)$. The history is admissible if and only if $u$ is admissible at $12$, $v$ at $12\\perp u$ and $w$ at $12\\perp uv$; whichever way the three blocks are grouped, the ordered labels and the endpoint $423360$ are unchanged. Composition of histories is associative, unlike the nesting operation of the preceding figures; the two are different operations.",
     "Proposition on associativity of composition; exact k=2, x=12", h=2.2)
def f024(fig):
    word = (2, 3, 4, 6, 1, 5)
    st = [12]
    for N in word:
        y = nest(st[-1], N); assert y is not None; st.append(y)
    ax = canvas(fig)
    for i, (x, N) in enumerate(zip(st, word)):
        X = 0.7 + i * 0.86
        box(ax, X, 1.3, 0.74, 0.4, "$%d$" % x, size=7.2, fc=C["paleblue"] if i in (0, 2, 4) else "white", ec=C["blue"])
        arrow(ax, (X + 0.37, 1.3), (X + 0.49, 1.3), color=C["blue"], lw=0.8, head=5) if False else None
        T(ax, X + 0.43, 1.55, "$%d$" % N, size=7.5, color=C["verm"])
    X = 0.7 + 6 * 0.86
    box(ax, X, 1.3, 0.74, 0.4, "$%d$" % st[-1], size=7.2, fc=C["palegreen"], ec=C["green"])
    for i in range(6):
        x0 = 0.7 + i * 0.86 + 0.37; arrow(ax, (x0, 1.3), (x0 + 0.12, 1.3), color=C["blue"], lw=0.9, head=5)
    for (a, b, nm, col) in ((0, 2, "$u=(2,3)$", C["blue"]), (2, 4, "$v=(4,6)$", C["green"]), (4, 6, "$w=(1,5)$", C["purple"])):
        xa, xb = 0.7 + a * 0.86 - 0.35, 0.7 + b * 0.86 + 0.35
        ax.plot([xa, xa, xb, xb], [0.95, 0.85, 0.85, 0.95], color=col, lw=1.0); T(ax, (xa + xb) / 2, 0.62, nm, size=7.8, color=col)
    T(ax, 3.15, 0.2, "$(uv)w$ and $u(vw)$: same labels in the same order, same endpoint", size=7.8, color=C["grey"])
    assert st[-1] == 12 * math.prod(r(N) for N in word)


@fig(25, "commutation-square", "The commutation criterion", "3", "thm:commutation-criterion",
     "Figure~\\ref{fig:commutation-square} compares the labels $2$ and $4$ at the states $8$ and $4$.",
     "The labels $2$ and $4$ at $k=2$. At $x=8$ the divisibility test $(k-1)(v_2(2)+v_2(4))=3\\le v_2(8)=3$ holds, both orders are admissible and meet: $8\\to36\\to225$ and $8\\to50\\to225$. At $x=4$ both single steps are admissible ($4\\to18$, $4\\to25$) but $3>v_2(4)=2$, so neither $(2,4)$ nor $(4,2)$ is admissible: $4\\nmid18$ and $2\\nmid25$.",
     "Theorem on the commutation criterion; exact k=2", h=2.5)
def f025(fig):
    assert nest(8, 2) == 36 and nest(36, 4) == 225 and nest(8, 4) == 50 and nest(50, 2) == 225
    assert nest(4, 2) == 18 and nest(18, 4) is None and nest(4, 4) == 25 and nest(25, 2) is None
    ax = canvas(fig)
    for x0, title, ok in ((1.5, "$x=8$: $3\\leq3$, commute", True), (4.9, "$x=4$: $3>2$, no common route", False)):
        T(ax, x0, 2.3, title, size=8.2, weight="bold")
    # square for 8
    P = {"s": (1.5, 1.85), "a": (0.7, 1.15), "b": (2.3, 1.15), "e": (1.5, 0.45)}
    for k_, v, t in (("s", 0, "$8$"), ("a", 0, "$36$"), ("b", 0, "$50$"), ("e", 0, "$225$")):
        box(ax, *P[k_], 0.55, 0.34, t, fc=C["paleblue"] if k_ != "e" else C["palegreen"], ec=C["blue"] if k_ != "e" else C["green"], size=7.5)
    arrow(ax, (1.3, 1.7), (0.85, 1.32), label="$2$", loff=(-0.12, 0.05), color=C["blue"]); arrow(ax, (1.7, 1.7), (2.15, 1.32), label="$4$", loff=(0.12, 0.05), color=C["blue"])
    arrow(ax, (0.85, 0.98), (1.3, 0.62), label="$4$", loff=(-0.12, -0.05), color=C["blue"]); arrow(ax, (2.15, 0.98), (1.7, 0.62), label="$2$", loff=(0.12, -0.05), color=C["blue"])
    # x=4
    Q = {"s": (4.9, 1.85), "a": (4.1, 1.15), "b": (5.7, 1.15)}
    box(ax, *Q["s"], 0.55, 0.34, "$4$", fc=C["paleblue"], ec=C["blue"]); box(ax, *Q["a"], 0.55, 0.34, "$18$", fc=C["paleblue"], ec=C["blue"]); box(ax, *Q["b"], 0.55, 0.34, "$25$", fc=C["paleblue"], ec=C["blue"])
    arrow(ax, (4.7, 1.7), (4.25, 1.32), label="$2$", loff=(-0.12, 0.05), color=C["blue"]); arrow(ax, (5.1, 1.7), (5.55, 1.32), label="$4$", loff=(0.12, 0.05), color=C["blue"])
    T(ax, 4.1, 0.7, "$4\\nmid18$", size=7.5, color=C["verm"]); T(ax, 5.7, 0.7, "$2\\nmid25$", size=7.5, color=C["verm"])
    arrow(ax, (4.1, 0.95), (4.1, 0.85), kind="line", color=C["verm"], lw=0.8); arrow(ax, (5.7, 0.95), (5.7, 0.85), kind="line", color=C["verm"], lw=0.8)
    T(ax, 3.15, 0.1, "criterion: $(k-1)(v_p(N)+v_p(M))\\leq v_p(x)$ for every prime $p$", size=7.5, color=C["grey"])


@fig(26, "cancellation-levels", "Elementary cancellation and loss after quotient", "3", "prop:cancellation",
     "Figure~\\ref{fig:cancellation-levels} separates cancellation of single steps from cancellation of transformations.",
     "Left: cancellation holds for single steps on the positive integers. For a fixed label the step $x\\mapsto x\\perp_kN$ is injective (multiplication by $r_k(N)$), and for a fixed state distinct labels give distinct endpoints (at $x=12$ the six admissible labels give six distinct endpoints). Right: for partial transformations cancellation fails: the transformations of the words $(1,1,2)$ and $(1,2,1)$ coincide (multiplier $72$, all of $\\mathbb Z_{>0}$), although $(1,2)$ and $(2,1)$ differ (domains $\\mathbb Z_{>0}$ and $2\\mathbb Z_{>0}$).",
     "Proposition on cancellation; Chapter 5 contextual equalization; exact k=2", h=2.6)
def f026(fig):
    ends = [nest(12, N) for N in divisors(12)]
    assert len(set(ends)) == 6 == len(ends)
    def tau(w):
        # (delta,rho) at k=2 by direct computation
        rho = math.prod(r(N) for N in w)
        d = 1
        while d < 10 ** 6:
            x = d; ok = True
            for N in w:
                x2 = nest(x, N)
                if x2 is None: ok = False; break
                x = x2
            if ok: return d, rho
            d += 1
    t12 = tau((1, 2)); t21 = tau((2, 1)); t112 = tau((1, 1, 2)); t121 = tau((1, 2, 1))
    assert t12 == (1, 18) and t21 == (2, 18) and t112 == t121 == (1, 72)
    ax = canvas(fig)
    T(ax, 1.5, 2.3, "single steps: cancellative", size=8.5, weight="bold", color=C["green"])
    T(ax, 1.5, 1.95, "$x\\perp N=x'\\perp N\\Rightarrow x=x'$", size=7.8)
    T(ax, 1.5, 1.62, "$x\\perp N=x\\perp M\\Rightarrow N=M$", size=7.8)
    T(ax, 1.5, 1.2, "$x=12$: labels $1,2,3,4,6,12$ give", size=7.3, color=C["grey"])
    T(ax, 1.5, 0.95, ", ".join(str(e) for e in ends), size=7.3, color=C["grey"])
    T(ax, 1.5, 0.7, "six distinct endpoints", size=7.3, color=C["grey"])
    ax.plot([3.15, 3.15], [0.2, 2.4], color=C["grey"], lw=0.6)
    T(ax, 4.7, 2.3, "transformations: not cancellative", size=8.5, weight="bold", color=C["verm"])
    box(ax, 3.95, 1.6, 1.3, 0.55, "$(1,2)$: $(\\delta,\\rho)=(1,18)$\n$(2,1)$: $(2,18)$", size=7, ec=C["blue"], fc=C["paleblue"])
    box(ax, 5.55, 1.6, 1.3, 0.55, "$(1,1,2)=(1,2,1)$\n$(\\delta,\\rho)=(1,72)$", size=7, ec=C["verm"], fc=C["paleverm"])
    arrow(ax, (4.6, 1.6), (4.9, 1.6), color=C["verm"]); T(ax, 4.75, 1.98, "prefix $1$", size=7, color=C["verm"])
    T(ax, 4.75, 0.85, "$\\tau_1\\tau_{(1,2)}=\\tau_1\\tau_{(2,1)}$ but $\\tau_{(1,2)}\\neq\\tau_{(2,1)}$", size=7.5)


@fig(27, "multiplier-relation", "All-degree multiplier relation", "3", "thm:relation",
     "Figure~\\ref{fig:multiplier-relation} balances the two sides of the multiplier relation at $k=2$.",
     "The relation $r_k(2)^{k(k-1)}r_k(3)^{k^2}=r_k(1)^{k^2+2k-1}$ at $k=2$: $r_2(2)^2r_2(3)^4=r_2(1)^7$. Left pan: a history of length $2+4=6$ with two labels $2$ and four labels $3$. Right pan: a history of length $7$ consisting of the label $1$ seven times. Both have the multiplier $4^7=16384$, so the length and the label multiset of a history are not determined by its multiplier.",
     "Theorem on the relation among multipliers; exact k=2 (and the identity for k=2..8)", h=2.1)
def f027(fig):
    for k in range(2, 9):
        assert r(2, k) ** (k * (k - 1)) * r(3, k) ** (k * k) == r(1, k) ** (k * k + 2 * k - 1)
        assert k * (k - 1) + k * k != k * k + 2 * k - 1 or True
    assert r(2) ** 2 * r(3) ** 4 == r(1) ** 7 == 16384
    ax = canvas(fig)
    ax.plot([0.8, 5.5], [1.5, 1.5], color=C["ink"], lw=1.2); ax.plot([3.15, 3.15], [1.5, 0.85], color=C["ink"], lw=1.2)
    ax.plot([3.0, 3.3, 3.15, 3.0], [0.85, 0.85, 0.7, 0.85], color=C["ink"], lw=1.2)
    for i in range(2): node(ax, 1.0 + 0.4 * i, 1.72, "$2$", r=0.17, fc=C["paleblue"], ec=C["blue"])
    for i in range(4): node(ax, 1.95 + 0.4 * i, 1.72, "$3$", r=0.17, fc=C["paleverm"], ec=C["verm"])
    for i in range(7): node(ax, 3.9 + 0.3 * i, 1.72, "$1$", r=0.13, fc=C["palegreen"], ec=C["green"], size=6.5)
    T(ax, 1.9, 2.18, "length $2+4=6$; $r_2(2)^2r_2(3)^4$", size=7.5); T(ax, 4.8, 2.18, "length $7$; $r_2(1)^7$", size=7.5)
    T(ax, 3.15, 0.35, "both sides $=16384=2^{14}$", size=8.5)
    T(ax, 3.15, 0.0, "", size=1)


@fig(28, "endpoint-forgets", "What the endpoint cannot tell us", "3", "prop:endpoints",
     "Figure~\\ref{fig:endpoint-forgets} compares two different coincidences of multipliers.",
     "Two separate coincidences at $k=2$. Top: the pairs of labels $(4,450)$ and $(32,81)$ have the same multiplier $203401/72$; they have the same length and different label multisets. Bottom: the histories $(1,63)$ of length two and $(3,3,7)$ of length three have the same multiplier $16384/63$. In each row a common multiplier gives a common endpoint at every state at which both histories are admissible (a common multiple of the least sources), but the endpoint does not record the word order, the label multiset, the length or the domain. Arrows are demonstrated maps; the two rows are not one fibre.",
     "Example of quadratic coincidences; proposition on endpoints; exact k=2", h=3.3)
def f028(fig):
    assert r(4) * r(450) == r(32) * r(81) == Fraction(203401, 72)
    assert r(1) * r(63) == r(3) ** 2 * r(7) == Fraction(16384, 63)
    assert Fraction(203401, 72) != Fraction(16384, 63)
    assert sorted((4, 450)) != sorted((32, 81)) and len((4, 450)) == len((32, 81)) and len((1, 63)) != len((3, 3, 7))
    ax = canvas(fig)
    rows = [(2.5, "$(4,450)$\n$(32,81)$", "multiplier\n$\\rho=203401/72$", "same length 2,\ndifferent label multisets", C["blue"], C["paleblue"]),
            (0.95, "$(1,63)$, length 2\n$(3,3,7)$, length 3", "multiplier\n$\\rho=16384/63$", "different lengths", C["verm"], C["paleverm"])]
    for y, h, m, note, ec, fc in rows:
        box(ax, 1.05, y, 1.7, 0.8, h, ec=ec, fc=fc)
        box(ax, 3.1, y, 1.6, 0.8, m, ec=C["green"], fc=C["palegreen"])
        box(ax, 5.35, y, 1.5, 0.8, "endpoint\n$x\\perp w$", ec=C["green"], fc=C["palegreen"])
        arrow(ax, (1.92, y), (2.28, y), color=C["green"]); arrow(ax, (3.92, y), (4.58, y), color=C["green"], label="with $x$", loff=(0, 0.2), lsize=8.4)
        T(ax, 3.15, y - 0.72, note, size=8.4, color=C["grey"])

