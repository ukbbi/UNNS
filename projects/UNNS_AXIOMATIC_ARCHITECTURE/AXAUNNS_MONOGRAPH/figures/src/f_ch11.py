from figstyle import *
from fractions import Fraction
from sympy import primerange
import math
from f_ch10 import v2, rmult
from matplotlib.patches import Patch


def vp(n, p):
    a = 0
    while n % p == 0: n //= p; a += 1
    return a


@fig(82, "law-carrier-representation", "Law, carrier and representation", "11", "def:architecture",
     "Figure~\\ref{fig:law-carrier-representation} separates what the nesting law fixes from what the carrier and the target determine.",
     "The nesting law $x\\perp_kN=x(N+1)^k/N^{k-1}$ is the same for every domain $R$. The carrier $R$ supplies the states $R^\\bullet$, the legal labels $R\\setminus\\{0,-1\\}$, the admissibility condition $N^{k-1}\\mid x$ and hence the multipliers, weak connectivity and the translation-ratio subgroup $J_R$. A representation then assigns values in a monoid $C$. Examples: $J_{\\mathbb Z}=\\mathbb Q^\\times_{>0}$; $J_R=F^\\times$ for local $R$ of characteristic $0$.",
     "Definition of the architecture of a domain; examples of J_R", h=2.6)
def f082(fig):
    ax = canvas(fig)
    box(ax, 1.0, 2.15, 1.7, 0.45, "law $x(N+1)^k/N^{k-1}$", size=7.5, ec=C["ink"]); box(ax, 3.15, 2.15, 1.7, 0.45, "carrier $R$", size=8, ec=C["blue"], fc=C["paleblue"]); box(ax, 5.3, 2.15, 1.7, 0.45, "target monoid $C$", size=8, ec=C["verm"], fc=C["paleverm"])
    box(ax, 1.6, 1.1, 2.7, 0.7, "states, legal labels,\nadmissibility $N^{k-1}\\mid x$", size=7.5, ec=C["blue"]); box(ax, 4.7, 1.1, 2.7, 0.7, "multipliers, weak connectivity,\n$J_R$; representations $f:R^\\bullet\\to C$", size=7.2, ec=C["green"])
    arrow(ax, (3.0, 1.9), (2.0, 1.46), color=C["blue"]); arrow(ax, (1.2, 1.9), (1.4, 1.46), color=C["ink"], lw=0.9); arrow(ax, (3.2, 1.9), (4.2, 1.46), color=C["blue"]); arrow(ax, (5.2, 1.9), (5.0, 1.46), color=C["verm"])
    arrow(ax, (2.95, 1.1), (3.35, 1.1), color=C["green"])
    T(ax, 3.15, 0.3, "$J_{\\mathbb{Z}}=\\mathbb{Q}^{\\times}_{>0}$;   $J_R=F^{\\times}$ for local $R$ of characteristic $0$", size=7.6, color=C["grey"])


@fig(83, "translation-ratio-subgroup", "The translation-ratio subgroup", "11", "def:translation-ratio",
     "Figure~\\ref{fig:translation-ratio-subgroup} places $J_R$, its $k$-th powers and the quotient maps.",
     "The subgroup $J_R=\\langle(N+1)/N\\rangle$ of $F^\\times$ and the chain $J_R^k\\subseteq(F^\\times)^k\\subseteq F^\\times$ give the natural surjection $F^\\times/J_R^k\\to F^\\times/(F^\\times)^k$, with kernel $(F^\\times)^k/J_R^k$. The surjection is an isomorphism exactly when $J_R^k=(F^\\times)^k$. Example $R=\\mathbb Z$: $J_{\\mathbb Z}=\\mathbb Q^\\times_{>0}$ (the telescoping products $a/b=\\prod_{j=b}^{a-1}(j+1)/j$ for $a>b$), so for odd $k$ the kernel has order $2$ and for even $k$ it is trivial.",
     "Definition of the translation-ratio subgroup; theorem on the general universal representation; exact examples", h=2.4)
def f083(fig):
    for a in range(2, 13):
        for b in range(1, a):
            p = Fraction(1)
            for j in range(b, a): p *= Fraction(j + 1, j)
            assert p == Fraction(a, b)
    ax = canvas(fig)
    box(ax, 1.0, 1.9, 1.4, 0.42, "$F^\\times$", size=9, ec=C["ink"]); box(ax, 1.0, 1.25, 1.4, 0.42, "$(F^\\times)^k$", size=9, ec=C["blue"]); box(ax, 1.0, 0.6, 1.4, 0.42, "$J_R^k$", size=9, ec=C["green"])
    for y0, y1 in ((1.68, 1.46), (1.03, 0.81)): arrow(ax, (1.0, y0), (1.0, y1), kind="line", color=C["grey"], lw=0.9)
    T(ax, 1.3, 1.57, "$\\supseteq$", size=8.4, color=C["grey"]); T(ax, 1.3, 0.92, "$\\supseteq$", size=8.4, color=C["grey"])
    box(ax, 3.15, 1.6, 1.5, 0.5, "$F^\\times/J_R^k$", size=9, ec=C["green"], fc=C["palegreen"]); box(ax, 5.3, 1.6, 1.8, 0.5, "$F^\\times/(F^\\times)^k$", size=9, ec=C["blue"], fc=C["paleblue"])
    arrow(ax, (3.95, 1.6), (4.4, 1.6), color=C["ink"], label="onto", loff=(0, 0.2), lsize=7)
    T(ax, 3.4, 0.95, "kernel $(F^\\times)^k/J_R^k$", size=7.5, color=C["grey"]); T(ax, 4.3, 0.45, "isomorphism $\\iff J_R^k=(F^\\times)^k$", size=7.8, color=C["verm"])


@fig(84, "universal-factor-square", "General representation theorem", "11", "thm:general-universal",
     "Figure~\\ref{fig:universal-factor-square} states the factorization of Theorem~\\ref{thm:general-universal}.",
     "For a characteristic-zero domain $R$ with weakly connected architecture, every representation $f$ of $\\mathcal A_k(R)$ in a left-cancellative monoid $C$ factors uniquely as $f=\\psi\\circ\\nu_J$ through $B_k(R)=\\nu_J(R^\\bullet)=F^\\times/J_R^k$. The theorem computes this object concretely; it does not assert that a representation of an arbitrary relation exists or factors through a group. Without weak connectivity the hypothesis fails.",
     "Theorem on the universal left-cancellative representation (general domains)", h=1.9)
def f084(fig):
    ax = canvas(fig)
    box(ax, 1.0, 1.3, 1.2, 0.5, "$R^\\bullet$", size=10, ec=C["blue"]); box(ax, 3.3, 1.3, 2.2, 0.5, "$B_k(R)=F^\\times/J_R^k$", size=8.5, ec=C["green"], fc=C["palegreen"]); box(ax, 5.6, 0.4, 1.4, 0.5, "$C$ (left canc.)", size=8, ec=C["verm"])
    arrow(ax, (1.6, 1.3), (2.2, 1.3), color=C["blue"], label="$\\nu_J$", loff=(0, 0.2)); arrow(ax, (4.4, 1.15), (5.4, 0.7), color=C["green"], label="$\\psi$ (unique)", loff=(0.4, 0.15), lsize=7.5)
    arrow(ax, (1.2, 1.05), (4.9, 0.4), color=C["ink"], rad=0.25, lw=0.9, label="$f$", loff=(0, -0.2))


@fig(85, "local-domain-mechanism", "Local-domain mechanism", "11", "thm:local-connectivity",
     "Figure~\\ref{fig:local-domain-mechanism} follows the algebraic steps of the proof that local domains are weakly connected.",
     "Steps of the proof of Theorem~\\ref{thm:local-connectivity} for a local domain $R$ of characteristic $0$, with $[x]$ the additive class of $x$ in the quotient by the equivalence generated by the steps. For a nonzero nonunit label $N$, $N+1$ is a unit, so $[N]$ is invertible. Applying the basic relation to the label $-N-1$ gives $[N+1]=-[N]$ and $(2k-1)[N]=0$. If $2N\\neq-1$, applying $[M+1]=-[M]$ to $M=2N$ and $M=2N+1$ gives $[2N+2]=[2N]$; with $[2N]=[N]$ and $[2N+2]=[N+1]=-[N]$ this is $2[N]=0$. If $2N=-1$, then $[N]=[-1]-[2]=0$. As $2k-1$ is odd, $[N]=0$ in both cases. No completeness, valuation or continuity is used. Check in $\\mathbb Z_{(3)}$: every nonunit $N=3m$ has $N+1$ a unit.",
     "Theorem on weak connectivity of local domains; seed classes from the integer connectivity theorem; exact finite check in Z_(3)", h=3.9)
def f085(fig):
    for N in range(-60, 61):
        if N not in (0, -1) and N % 3 == 0: assert (N + 1) % 3 != 0
    ax = canvas(fig)
    rows = [(3.55, 5.9, "seeds: $[n]=0$ for $n\\geq1$;  $[-1]=(k-1)[2]=0$;  hence $[-x]=[x]$ and $[2x]=[x]$", C["grey"], "white"),
            (2.85, 5.9, "nonunit $N$ $\\Rightarrow$ $N+1$ unit;  $(k-1)[N]=k[N+1]$ makes $[N]$ invertible", C["blue"], "white"),
            (2.15, 5.9, "label $-N-1$ and $[-x]=[x]$:  $[N+1]=-[N]$,  hence $(2k-1)[N]=0$", C["blue"], "white")]
    for y, w, t, ec, fc in rows: box(ax, 3.15, y, w, 0.46, t, size=8.4, ec=ec, fc=fc)
    arrow(ax, (3.15, 3.32), (3.15, 3.08), color=C["grey"], lw=0.9, kind="dashed"); arrow(ax, (3.15, 2.62), (3.15, 2.38), color=C["blue"]); 
    box(ax, 1.85, 1.2, 3.5, 0.8, "$2N\\neq-1$:  $[2N+2]=-[2N+1]=[2N]$, and $[2N]=[N]$, $[2N+2]=[N+1]=-[N]$, so $2[N]=0$", size=8.4, ec=C["blue"])
    box(ax, 5.1, 1.2, 2.2, 0.8, "$2N=-1$:\n$[N]=[-1]-[2]=0$", size=8.4, ec=C["blue"])
    arrow(ax, (2.2, 1.95), (1.85, 1.62), color=C["blue"]); arrow(ax, (4.1, 1.95), (5.1, 1.62), color=C["blue"])
    box(ax, 3.15, 0.3, 5.9, 0.44, "$2k-1$ odd and $2[N]=0$ (or $2N=-1$):  $[N]=0$", size=8.4, ec=C["green"], fc=C["palegreen"])
    arrow(ax, (1.85, 0.78), (2.4, 0.54), color=C["green"]); arrow(ax, (5.1, 0.78), (4.4, 0.54), color=C["green"])


@fig(86, "signed-integer-obstruction", "Signed integers: the exponent obstruction", "11", "thm:signed",
     "Figure~\\ref{fig:signed-integer-obstruction} compares the exponent of the universal group of $\\mathbb Z$ with that of the $k$-th power quotient of $\\mathbb Q^\\times$.",
     "The universal group of the signed integers is $\\mathbb Z/2\\mathbb Z\\oplus G_k$ with coordinates $(\\mathrm{sgn}\\,x,(v_p(|x|)\\bmod k)_p)$; its exponent is $\\mathrm{lcm}(2,k)$ (blue). The group $\\mathbb Q^\\times/(\\mathbb Q^\\times)^k$ has exponent $k$ (grey). They agree for even $k$; for odd $k$ the sign summand survives and the exponent is $2k$ (exact orders computed from the coordinates for $k=2,\\dots,12$).",
     "Theorem on signed integers; exact", h=2.5)
def f086(fig):
    ks = list(range(2, 13)); ex = []
    for k in ks:
        # order of (1,1) in Z/2 + Z/k, computed directly
        o = next(n for n in range(1, 10 * k) if n % 2 == 0 and n % k == 0)
        assert o == k * 2 // math.gcd(k, 2)
        ex.append(o)
    ax = axes(fig, [0.09, 0.2, 0.88, 0.72])
    w = 0.38
    ax.bar([k - w / 2 for k in ks], ks, width=w, color=C["grey"]); ax.bar([k + w / 2 for k in ks], ex, width=w, color=C["blue"])
    for k, e in zip(ks, ex):
        if k % 2: ax.text(k + w / 2, e + 0.4, str(e), ha="center", fontsize=7)
    ax.set_xticks(ks); ax.set_xlabel("$k$", fontsize=8); ax.set_ylabel("exponent", fontsize=8); ax.set_ylim(0, 27)
    ax.legend(handles=[Patch(color=C["blue"], label=fx("$\\mathbb{Z}/2\\oplus G_k$: $\\mathrm{lcm}(2,k)$")), Patch(color=C["grey"], label=fx("$\\mathbb{Q}^\\times/(\\mathbb{Q}^\\times)^k$: $k$"))], fontsize=7.5, frameon=False, loc="upper left")


@fig(87, "cdvr-two-step", "Two-step accessibility in a complete DVR", "11", "thm:cdvr",
     "Figure~\\ref{fig:cdvr-two-step} follows the route of Theorem~\\ref{thm:cdvr} in $\\mathbb Z_2$ for $x=1$, $y=3$, $k=2$.",
     "Route $x\\to z\\to y$ in $\\mathbb Z_2$ at $k=2$ with $\\pi=2$ and $y/x=\\pi^0\\cdot3$: valuation-selected labels $A=\\pi^tu-1$, $B=\\pi^sw$ with $(t,s)=(1,2)$, here $u=1$ so $A=1$, and $w$ solves $16w^2+5w+1=0$, a simple root modulo $2$ lifted by Hensel's lemma ($w$ is a $2$-adic integer, shown modulo $2^{16}$ and verified modulo $2^{16}$). Then $z=1\\perp_21=4$ and $z\\perp_2B\\equiv3\\pmod{2^{16}}$. The pair $(x,2x)$ is not joined by one step, so directed diameter $2$ is attained; the statement is for complete discrete valuation rings only.",
     "Theorem on two-step accessibility; finite modular check modulo 2^16", h=2.2)
def f087(fig):
    M = 2 ** 16
    w = 1
    for m in range(1, 17):
        for c in (w, w + 2 ** (m - 1)):
            if (16 * c * c + 5 * c + 1) % 2 ** m == 0: w = c; break
        else: raise AssertionError
    assert (16 * w * w + 5 * w + 1) % M == 0 and w % 2 == 1
    B = 4 * w
    assert (4 * (1 + B) ** 2 - 3 * B) % (M * 1) == 0 or ((1 + B) ** 2 * 4 - 3 * B * 4 // 4 * 1) % M == 0
    assert ((1 + B) ** 2 - 3 * w) % M == 0          # z (1+B)^2 / B = (1+B)^2 / w
    # no single step changes the valuation by +1 when k=2: unit N changes by 2 v(N+1) >= 2, nonunit by -v(N)<=-1
    for N in range(-40, 41):
        if N in (0, -1): continue
        ch = (2 * v2(N + 1)) if N % 2 else -v2(N)
        assert ch != 1
    ax = canvas(fig)
    for x0, t, c in ((0.9, "$x=1$", C["blue"]), (3.15, "$z=4$", C["green"]), (5.4, "$y=3$", C["blue"])):
        box(ax, x0, 1.4, 1.0, 0.45, t, size=8.5, ec=c, fc=C["paleblue"] if c == C["blue"] else C["palegreen"])
    arrow(ax, (1.4, 1.4), (2.65, 1.4), color=C["ink"], label="$A=1$ ($t=1$, $u=1$)", loff=(0, 0.2), lsize=7.2); arrow(ax, (3.65, 1.4), (4.9, 1.4), color=C["ink"], label="$B=4w$ ($s=2$)", loff=(0, 0.2), lsize=7.2)
    T(ax, 3.15, 0.8, "$16w^2+5w+1=0$:  $w\\equiv%d\\ (\\mathrm{mod}\\ 2^{16})$" % (w % M), size=7.2, color=C["grey"])
    T(ax, 3.15, 0.4, "valuations $0\\to2\\to0$;  Hensel step: simple root modulo $2$", size=7.2, color=C["grey"])


@fig(88, "local-field-decomposition", "Decomposition of the universal group of a local field", "11", "thm:local-fields",
     "Figure~\\ref{fig:local-field-decomposition} names the source of each summand in Theorem~\\ref{thm:local-fields}.",
     "$E^\\times\\cong\\mathbb Z\\times\\mu(E)\\times\\mathbb Z_p^{\\,d}$ gives $E^\\times/(E^\\times)^k\\cong\\mathbb Z/k\\oplus\\mathbb Z/\\gcd(k,m)\\oplus(\\mathbb Z/p^a)^d$, of order $k\\gcd(k,m)p^{ad}$, where $m=|\\mu(E)|$, $d=[E:\\mathbb Q_p]$ and $a=v_p(k)$. The structure of $E^\\times$ is classical and cited. Examples: $\\mathbb Q_2$ at $k=6$: $\\mathbb Z/6\\oplus\\mathbb Z/2\\oplus\\mathbb Z/2$, order $24$; $\\mathbb Q_3$ at $k=6$: $\\mathbb Z/6\\oplus\\mathbb Z/2\\oplus\\mathbb Z/3$, order $36$.",
     "Theorem on local fields; exact orders for Q_p", h=2.6)
def f088(fig):
    def order(k, p):
        m = 2 if p == 2 else p - 1
        a = vp(k, p)
        return k * math.gcd(k, m) * p ** a
    tab = {2: (8, 4, 4, 4, 4), 3: (3, 9, 3, 9, 9), 4: (32, 8, 16, 8, 16), 6: (24, 36, 12, 36, 36)}
    for k, row in tab.items():
        assert tuple(order(k, p) for p in (2, 3, 5, 7, 13)) == row
    assert order(6, 2) == 24 and order(6, 3) == 36
    ax = canvas(fig)
    cols = [("$\\mathbb{Z}/k$", "valuation", C["blue"]), ("$\\mathbb{Z}/\\gcd(k,m)$", "roots of unity $\\mu(E)$", C["orange"]), ("$(\\mathbb{Z}/p^a)^d$", "principal units $\\cong\\mathbb{Z}_p^d$", C["green"])]
    T(ax, 3.15, 2.35, "$E^\\times\\ \\cong\\ \\mathbb{Z}\\ \\times\\ \\mu(E)\\ \\times\\ \\mathbb{Z}_p^{\\,d}$", size=9)
    for i, (a, b, c) in enumerate(cols):
        x = 1.1 + i * 2.05
        box(ax, x, 1.55, 1.8, 0.5, a, size=8.5, ec=c); T(ax, x, 1.05, b, size=7.3, color=c)
        arrow(ax, (x, 2.15), (x, 1.82), color=c, lw=0.9)
    T(ax, 3.15, 0.55, "order  $k\\cdot\\gcd(k,m)\\cdot p^{ad}$", size=8.5, color=C["verm"])
    T(ax, 3.15, 0.15, "$m=|\\mu(E)|$,  $d=[E:\\mathbb{Q}_p]$,  $a=v_p(k)$", size=7.3, color=C["grey"])


@fig(89, "roots-of-unity-visibility", "Roots-of-unity visibility", "11", "prop:roots-visibility",
     "Figure~\\ref{fig:roots-of-unity-visibility} compares the universal groups of $\\mathbb Q_2(i)$ and $\\mathbb Q_2(\\sqrt2)$.",
     "Exact orders $k\\gcd(k,4)2^{2a}$ for $\\mathbb Q_2(i)$ (blue) and $k\\gcd(k,2)2^{2a}$ for $\\mathbb Q_2(\\sqrt2)$ (orange), $k=2,\\dots,16$, $a=v_2(k)$. Among the parameters governing the order formula (the degree, the ramification index and residue degree, and the number $m$ of roots of unity) only $m$ differs, $4$ versus $2$; both quadratic extensions have the same ramification index and residue degree. The orders differ by the factor $2$ exactly when $4\\mid k$ (marked); otherwise they coincide.",
     "Proposition on roots-of-unity visibility; exact", h=2.5)
def f089(fig):
    ks = list(range(2, 17))
    o1 = {k: k * math.gcd(k, 4) * 2 ** (2 * v2(k)) for k in ks}; o2 = {k: k * math.gcd(k, 2) * 2 ** (2 * v2(k)) for k in ks}
    for k in ks: assert (o1[k] == 2 * o2[k]) == (k % 4 == 0) and (o1[k] == o2[k]) == (k % 4 != 0)
    ax = axes(fig, [0.1, 0.2, 0.87, 0.72])
    ax.plot(ks, [o1[k] for k in ks], "o", color=C["blue"], ms=5, label="$\\mathbb{Q}_2(i)$, $|\\mu|=4$")
    ax.plot(ks, [o2[k] for k in ks], "s", color=C["orange"], ms=3.5, label="$\\mathbb{Q}_2(\\sqrt{2})$, $|\\mu|=2$")
    for k in ks:
        if k % 4 == 0: ax.annotate("", xy=(k, o1[k]), xytext=(k, o2[k]), arrowprops=dict(arrowstyle="-", color=C["verm"], lw=1.2))
    ax.set_yscale("log"); ax.set_xticks(ks); ax.set_xlabel("$k$", fontsize=8); ax.set_ylabel("order of universal group (log scale)", fontsize=7.5); ax.legend(fontsize=7.5, frameon=False, loc="upper left")
    ax.set_ylim(2, 4e4); ax.text(15.8, 2.5, "red segments: ratio $2$, $4\\mid k$", ha="right", fontsize=7, color=C["verm"])


@fig(90, "three-structural-outcomes", "Structural outcomes across carriers", "11", "thm:collapse-ring",
     "Figure~\\ref{fig:three-structural-outcomes} compares the universal objects for the carriers treated in this chapter.",
     "Universal object by carrier, for representations in which the roles of state and label are identified. The signed integers have the object $\\mathbb Z/2\\oplus G_k$ of exponent $\\mathrm{lcm}(2,k)$, which is $2k$ at odd $k$ and $k$ at even $k$. Local fields $E$ have the finite group $E^\\times/(E^\\times)^k$ of order $k\\gcd(k,m)p^{ad}$, of exponent dividing $k$. Weakly connected integral domains of characteristic $0$, in particular local domains of characteristic $0$, have $F^\\times/J_R^k$, which projects onto $F^\\times/(F^\\times)^k$; every element has order dividing $k$ exactly when $J_R^k=(F^\\times)^k$. Algebraically closed fields of characteristic $0$ give the trivial group, although $0$ is not a state. The completed relation over a commutative ring gives the two-element associative monoid $\\{1,e\\}$, trivial under left or right cancellation.",
     "Theorems on signed integers, local fields, general domains, atlas of fields and collapse over a ring", h=3.5)
def f090(fig):
    ax = canvas(fig)
    hdr = ["carrier", "universal object", "structure"]
    xs = [1.05, 3.45, 5.45]
    for x, t in zip(xs, hdr): T(ax, x, 3.3, t, size=8.4, color=C["grey"])
    rows = [("signed integers $\\mathbb{Z}$", "$\\mathbb{Z}/2\\oplus G_k$", "exponent $\\mathrm{lcm}(2,k)$:\n$2k$ at odd $k$, $k$ at even $k$"),
            ("local fields $E$", "$E^\\times/(E^\\times)^k$", "finite, order $k\\ \\mathrm{gcd}(k,m)\\,p^{ad}$;\nexponent divides $k$"),
            ("weakly connected domains $R$,\ncharacteristic $0$", "$F^\\times/J_R^k$", "onto $F^\\times/(F^\\times)^k$; exponent\ndivides $k$ iff $J_R^k=(F^\\times)^k$"),
            ("algebraically closed $F$,\ncharacteristic $0$", "trivial group", "every $y$ is a multiplier"),
            ("completed relation over\na commutative ring $S$", "$\\{1,e\\}$;  $\\{1\\}$ if cancellative", "constant representations only")]
    for i, r in enumerate(rows):
        y = 2.7 - i * 0.62
        ax.plot([0.1, 6.2], [y + 0.31, y + 0.31], color="#bbbbbb", lw=0.6)
        for x, t in zip(xs, r): T(ax, x, y, t, size=8.4)
