from figstyle import *
from sympy import factorint, divisors
from f_ch03 import r, nest
from f_ch04 import rho, v2
import math, itertools


def vp(n, p):
    n = Fraction(n); c = 0; a, b = n.numerator, n.denominator
    while a % p == 0: a //= p; c += 1
    while b % p == 0: b //= p; c -= 1
    return c


def lcm(a, b): return a * b // math.gcd(a, b)


def compose(t1, t2):
    (d1, r1), (d2, r2) = t1, t2
    return lcm(d1, (r1 / d2).denominator), r1 * r2


def tau(w, k=2):
    t = (N0 := w[0]) ** (k - 1), r(w[0], k)
    for N in w[1:]:
        t = compose(t, (N ** (k - 1), r(N, k)))
    return t


def tau_brute(w, k=2, cap=20000):
    for x in range(1, cap):
        y = x
        for N in w:
            y = nest(y, N, k)
            if y is None: break
        if y is not None: return x, rho(w, k)


def domain_marks(ax, y, dom, x0, dx, n, col, r_=0.08):
    for x in range(1, n + 1):
        on = dom(x)
        ax.add_patch(Circle((x0 + (x - 1) * dx, y), r_, fc=col if on else "white", ec=col if on else C["grey"], lw=0.8))


@fig(38, "delta-rho-plane", "A partial transformation in two coordinates", "5", "prop:pair",
     "Figure~\\ref{fig:delta-rho-plane} shows partial transformations as points $(\\delta,\\rho)$.",
     "Partial transformations at $k=2$ of the histories with labels at most $4$ and length at most two, drawn at the point (least source $\\delta$, multiplier $\\rho$) on a logarithmic multiplier axis. A transformation is the pair $(\\delta,\\rho)$ (proposition on pairs). The histories $(1,2)$ and $(2,1)$ have the same multiplier $18$ and different least sources $1$ and $2$: they are different transformations. The least image $E=\\delta\\rho$ is $18$ and $36$.",
     "Proposition on transformations as pairs; exact k=2", h=2.6)
def f038(fig):
    pts = {}
    for L in (1, 2):
        for w in itertools.product(range(1, 5), repeat=L):
            t = tau(w); assert tau_brute(w) == t
            pts.setdefault(t, []).append(w)
    assert (1, Fraction(18)) in pts and (2, Fraction(18)) in pts
    assert pts[(1, Fraction(18))] == [(1, 2)] and pts[(2, Fraction(18))] == [(2, 1)]
    ax = axes(fig, [0.11, 0.18, 0.86, 0.76])
    for (d, rh), ws in pts.items():
        hl = rh == 18
        ax.semilogy([d], [float(rh)], "o", color=C["verm"] if hl else C["blue"], ms=5 if hl else 3.5)
    ax.text(0.3, 0.9, "red points: $(1,2)$ has $(\\delta,\\rho)=(1,18)$, $E=18$;\n$(2,1)$ has $(\\delta,\\rho)=(2,18)$, $E=36$", transform=ax.transAxes, fontsize=8.4, va="top")
    ax.set_xlabel("least source $\\delta$", fontsize=8); ax.set_ylabel("multiplier $\\rho$", fontsize=8)
    ax.set_ylim(3, 300)


@fig(39, "composition-interaction", "Composition as interaction of divisibility demands", "5", "prop:composition-law",
     "Figure~\\ref{fig:composition-interaction} follows the demands of two successive transformations.",
     "Composition of the transformations of $u=(2)$ and $v=(4)$ at $k=2$, with $u$ performed first. The demands of $v$ ($4$) are met either by the image of $u$ or by a strengthened demand on the source: $\\delta(uv)=\\mathrm{lcm}(\\delta_u,\\mathrm{den}(\\rho_u/\\delta_v))$, here $\\mathrm{lcm}(2,\\mathrm{den}(9/8))=8$, and $\\rho(uv)=\\rho_u\\rho_v=\\frac{9}{2}\\cdot\\frac{25}{4}=225/8$.",
     "Proposition on composition; exact k=2; direct check of the least source", h=2.1)
def f039(fig):
    tu, tv = tau((2,)), tau((4,))
    assert tu == (2, Fraction(9, 2)) and tv == (4, Fraction(25, 4)) and compose(tu, tv) == (8, Fraction(225, 8)) == tau_brute((2, 4))
    ax = canvas(fig)
    box(ax, 1.0, 1.4, 1.5, 0.75, "$u=(2)$\n$\\delta_u=2,\\ \\rho_u=\\frac{9}{2}$", size=8, fc=C["paleblue"], ec=C["blue"])
    box(ax, 3.15, 1.4, 1.5, 0.75, "$v=(4)$\n$\\delta_v=4,\\ \\rho_v=\\frac{25}{4}$", size=8, fc=C["paleverm"], ec=C["verm"])
    arrow(ax, (1.78, 1.4), (2.37, 1.4), color=C["ink"], label="then", loff=(0, 0.15), lsize=7.2)
    box(ax, 5.35, 1.4, 1.7, 0.75, "$uv$\n$\\delta=8,\\ \\rho=\\frac{225}{8}$", size=8, fc=C["palegreen"], ec=C["green"])
    arrow(ax, (3.93, 1.4), (4.5, 1.4), color=C["ink"])
    T(ax, 3.15, 0.55, "$\\delta(uv)=\\mathrm{lcm}\\left(\\delta_u,\\ \\mathrm{den}(\\rho_u/\\delta_v)\\right)=\\mathrm{lcm}(2,\\ \\mathrm{den}\\,\\frac{9}{8})=8$,   $\\rho(uv)=\\rho_u\\rho_v$", size=8)
    T(ax, 3.15, 0.15, "layer 1: divisibility demands (least sources); layer 2: multipliers", size=7.2, color=C["grey"])


@fig(40, "valuation-composition", "Valuation-level composition", "5", "prop:composition-law",
     "Figure~\\ref{fig:valuation-composition} derives the least source of a composition prime by prime.",
     "Prime-by-prime derivation of $\\delta(uv)$ at $k=2$: $v_p(\\delta(uv))=\\max(v_p(\\delta_u),\\,v_p(\\delta_v)-v_p(\\rho_u))$. For $u=(2)$, $v=(4)$ the exponent of $2$ is $\\max(1,2-(-1))=3$, so the demand of $v$ is passed back to the source. For $u=(2)$, $v=(3)$ the exponent of $3$ is $\\max(0,1-2)\\to0$: the factor $3$ required by $v$ is already supplied by $u$, and $\\delta(uv)=2$.",
     "Proposition on composition; exact k=2", h=2.6)
def f040(fig):
    cases = [((2,), (4,)), ((2,), (3,))]
    ax = canvas(fig)
    for c, (u, v) in enumerate(cases):
        tu, tv = tau(u), tau(v); tw = compose(tu, tv)
        assert tw == tau_brute(u + v) or tw[0] == tau_brute(u + v)[0]
        x0 = 0.15 + c * 3.1
        T(ax, x0 + 1.4, 2.4, "$u=(%d),\\ v=(%d)$, $\\delta(uv)=%d$" % (u[0], v[0], tw[0]), size=8, weight="bold")
        for j, p in enumerate((2, 3)):
            a, b, rr = vp(tu[0], p), vp(tv[0], p), vp(tu[1], p)
            out = vp(tw[0], p)
            assert out == max(a, b - rr, 0)
            y = 1.7 - j * 0.85
            T(ax, x0 + 0.0, y, "$p=%d$" % p, size=8, ha="left", weight="bold")
            cells = [("$v_p(\\delta_u)$", a), ("$v_p(\\delta_v)$", b), ("$-v_p(\\rho_u)$", -rr), ("$v_p(\\delta_{uv})$", out)]
            for i, (nm, val) in enumerate(cells):
                xx = x0 + 0.65 + i * 0.62
                box(ax, xx, y, 0.5, 0.36, "$%d$" % val, size=8, fc=C["palegreen"] if i == 3 else "white", ec=C["green"] if i == 3 else C["ink"])
                T(ax, xx, y + 0.3, nm, size=5.8, color=C["grey"])
    T(ax, 3.15, 0.1, "$v_p(\\delta_{uv})=\\max\\bigl(v_p(\\delta_u),\\ v_p(\\delta_v)-v_p(\\rho_u),\\ 0\\bigr)$", size=8)


@fig(41, "left-equalization", "Left contextual equalization", "5", "thm:equalization",
     "Figure~\\ref{fig:left-equalization} prefixes the label $1$ to the words $(1,2)$ and $(2,1)$.",
     "A common context performed before. At $k=2$ the transformations of $(1,2)$ and $(2,1)$ have the same multiplier $18$ and different domains (all positive integers, respectively the even ones; shown for $x=1,\\dots,12$). After the prefix $1$ the words $(1,1,2)$ and $(1,2,1)$ have the same transformation: multiplier $72$ and domain all positive integers.",
     "Theorem on contextual equalization; example (1,2),(2,1); exact k=2", h=2.3)
def f041(fig):
    for w, d in (((1, 2), lambda x: True), ((2, 1), lambda x: x % 2 == 0), ((1, 1, 2), lambda x: True), ((1, 2, 1), lambda x: True)):
        for x in range(1, 13):
            y = x
            for N in w:
                y = nest(y, N) if y is not None else None
            assert (y is not None) == d(x), (w, x)
    assert rho((1, 1, 2)) == rho((1, 2, 1)) == 72
    ax = canvas(fig)
    rows = [("$(1,2)$", 1.9, lambda x: True, "$\\rho=18$", C["blue"]), ("$(2,1)$", 1.5, lambda x: x % 2 == 0, "$\\rho=18$", C["verm"]),
            ("$(1,1,2)$", 0.8, lambda x: True, "$\\rho=72$", C["blue"]), ("$(1,2,1)$", 0.4, lambda x: True, "$\\rho=72$", C["verm"])]
    for nm, y, dom, rh, col in rows:
        T(ax, 0.1, y, nm, size=8, ha="left"); domain_marks(ax, y, dom, 1.35, 0.3, 12, col); T(ax, 5.35, y, rh, size=8, ha="left", color=col)
    arrow(ax, (3.0, 1.2), (3.0, 1.0), color=C["ink"]); T(ax, 3.35, 1.1, "prefix $1$", size=7.5, ha="left")
    T(ax, 3.1, 2.25, "different domains, equal multiplier", size=7.5, color=C["grey"]); T(ax, 3.1, 0.08, "equal transformations", size=7.5, color=C["green"])


@fig(42, "right-equalization", "Right contextual equalization", "5", "thm:equalization",
     "Figure~\\ref{fig:right-equalization} appends the label $4$ to the same words.",
     "A common context performed after. The words $(1,2)$ and $(2,1)$ of the previous figure have different domains. After the suffix $4$ the words $(1,2,4)$ and $(2,1,4)$ have the same transformation at $k=2$: multiplier $225/2$ and the domain of even positive integers (shown for $x=1,\\dots,12$), which is the intersection of the two original domains with the demand of the new label.",
     "Theorem on contextual equalization; exact k=2", h=2.3)
def f042(fig):
    for w, d in (((1, 2, 4), lambda x: x % 2 == 0), ((2, 1, 4), lambda x: x % 2 == 0)):
        for x in range(1, 25):
            y = x
            for N in w:
                y = nest(y, N) if y is not None else None
            assert (y is not None) == d(x), (w, x)
    assert rho((1, 2, 4)) == rho((2, 1, 4)) == Fraction(225, 2)
    ax = canvas(fig)
    rows = [("$(1,2)$", 1.9, lambda x: True, C["blue"]), ("$(2,1)$", 1.5, lambda x: x % 2 == 0, C["verm"]),
            ("$(1,2,4)$", 0.8, lambda x: x % 2 == 0, C["blue"]), ("$(2,1,4)$", 0.4, lambda x: x % 2 == 0, C["verm"])]
    for nm, y, dom, col in rows:
        T(ax, 0.1, y, nm, size=8, ha="left"); domain_marks(ax, y, dom, 1.35, 0.3, 12, col)
    T(ax, 5.35, 1.7, "$\\rho=18$", size=8, ha="left"); T(ax, 5.35, 0.6, "$\\rho=\\frac{225}{2}$", size=8, ha="left")
    arrow(ax, (3.0, 1.2), (3.0, 1.0), color=C["ink"]); T(ax, 3.35, 1.1, "suffix $4$", size=7.5, ha="left")
    T(ax, 3.1, 2.25, "different domains, equal multiplier", size=7.5, color=C["grey"]); T(ax, 3.1, 0.08, "equal transformations", size=7.5, color=C["green"])


@fig(43, "equalizing-labels", "One-label equalizing contexts in general degree", "5", "thm:equalization",
     "Figure~\\ref{fig:equalizing-labels} shows how a single label absorbs the difference of least sources.",
     "For $\\rho_k(u)=\\rho_k(v)=\\rho$ with $L=\\mathrm{lcm}(\\delta_k(u),\\delta_k(v))>1$: the prefix $N=L-1$ is defined on $N^{k-1}\\mathbb Z_{>0}$ and sends it into $L^k\\mathbb Z_{>0}$, which lies in both domains, so the two composites coincide; the suffix $N'=\\rho L$ gives the common domain $LN'^{\\,k-2}\\mathbb Z_{>0}$. Drawn for $u=(1,2)$, $v=(2,1)$ at $k=2$ ($L=2$, $N=1$, $N'=36$): $\\mathbb Z_{>0}\\to4\\mathbb Z_{>0}\\subset2\\mathbb Z_{>0}$. The condition $\\rho_k(u)=\\rho_k(v)$ is necessary and sufficient.",
     "Theorem on contextual equalization (equalizing contexts); exact k=2 values", h=2.9)
def f043(fig):
    tu, tv = tau((1, 2)), tau((2, 1)); L = lcm(tu[0], tv[0]); N = L - 1; Np = int(tu[1] * L)
    assert (tu[0], tv[0], L, N, Np) == (1, 2, 2, 1, 36) and tu[1] == tv[1] == 18
    assert nest(5, 1) == 20 and 20 % L == 0
    ax = canvas(fig)
    for i, (x0, w, nm, col) in enumerate(((0.6, 1.75, "$\\mathrm{dom}\\,\\tau_u=\\delta_u\\mathbb{Z}_{>0}$", C["blue"]), (0.8, 1.35, "$\\mathrm{dom}\\,\\tau_v=\\delta_v\\mathbb{Z}_{>0}$", C["verm"]))):
        pass
    box(ax, 1.5, 1.5, 2.9, 2.0, "", fc="white", ec=C["blue"], lw=1.1); T(ax, 1.5, 2.3, "$\\delta_u\\mathbb{Z}_{>0}$  ($u$: $\\delta_u=1$)", size=8.4, color=C["blue"])
    box(ax, 1.5, 1.2, 2.2, 1.1, "", fc=C["paleverm"], ec=C["verm"], lw=1.1); T(ax, 1.5, 1.55, "$\\delta_v\\mathbb{Z}_{>0}$  ($v$: $\\delta_v=2$)", size=8.4, color=C["verm"])
    box(ax, 1.5, 0.95, 1.1, 0.45, "$L^k\\mathbb{Z}_{>0}$", size=8.4, fc=C["palegreen"], ec=C["green"])
    box(ax, 4.9, 1.9, 2.3, 0.7, "prefix $N=L-1=1$:\n$N^{k-1}\\mathbb{Z}_{>0}=\\mathbb{Z}_{>0}$", size=8.4, ec=C["ink"])
    arrow(ax, (3.75, 1.9), (2.05, 1.0), color=C["green"], rad=0.25, lw=1.2, label="$\\times L^k$", lpos=0.5, loff=(0.3, 0.25))
    box(ax, 4.9, 0.75, 2.3, 0.7, "suffix $N'=\\rho L=36$:\ndomain $LN'^{\\,k-2}=2$", size=8.4, ec=C["ink"])
    T(ax, 3.15, 0.15, "$\\rho(u)=\\rho(v)$  iff  some context equalizes the two", size=8.4, color=C["grey"])


@fig(44, "universal-cancellative", "Universal cancellative quotient", "5", "thm:cancellative-quotient",
     "Figure~\\ref{fig:universal-cancellative} gives the universal property of the multiplier monoid.",
     "Universal property of the multiplier. Every homomorphism $\\varphi$ from the monoid $\\mathcal T_k$ of partial transformations to a left- or right-cancellative monoid $G$ factors uniquely as $\\psi\\circ\\rho_k$ through the multiplier monoid $\\mathcal M_k$. The kernel of $\\rho_k$ is exactly the relation ``equal multiplier''. The statement concerns homomorphisms out of $\\mathcal T_k$ into cancellative monoids and says nothing about other constructions.",
     "Theorem on the universal cancellative quotient", h=2.0)
def f044(fig):
    ax = canvas(fig)
    box(ax, 1.2, 1.5, 1.4, 0.55, "$\\mathcal{T}_k$", size=10, fc=C["paleblue"], ec=C["blue"]); box(ax, 5.0, 1.5, 1.6, 0.55, "$G$ (cancellative)", size=8.5, fc=C["paleverm"], ec=C["verm"]); box(ax, 3.1, 0.35, 1.4, 0.55, "$\\mathcal{M}_k$", size=10, fc=C["palegreen"], ec=C["green"])
    arrow(ax, (1.9, 1.5), (4.2, 1.5), color=C["ink"], label="$\\varphi$ (any homomorphism)", loff=(0, 0.17))
    arrow(ax, (1.5, 1.2), (2.5, 0.5), color=C["blue"], label="$\\rho_k$: onto, kernel = equal multiplier", loff=(-0.95, -0.05), lsize=7)
    arrow(ax, (3.7, 0.5), (4.85, 1.2), color=C["green"], label="$\\psi$ (unique)", loff=(0.55, -0.12))
    T(ax, 3.1, 1.05, "$\\varphi=\\psi\\circ\\rho_k$", size=8.5)
