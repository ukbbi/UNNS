from figstyle import *
from sympy import factorint, divisors
from f_ch03 import r, nest
import math, itertools


def eta(n, k, primes=(2, 3, 5, 7)):
    f = factorint(n)
    return tuple(f.get(p, 0) % k for p in primes)


@fig(60, "weak-connectivity-path", "Weak connectivity without directed return", "8", "thm:connectivity",
     "Figure~\\ref{fig:weak-connectivity-path} shows a finite path joining the states $2$ and $5$ in the undirected nesting graph.",
     "A finite path joining the states $2$ and $5$ at $k=2$ in the underlying undirected graph: $2\\to8$ (label $1$), $8\\to36$ (label $2$) and $5\\to36$ (label $5$). The third edge is traversed against its direction. The path illustrates the weak connectivity of the nesting graph, which holds for every $k\\geq2$ by an inherited theorem; the figure does not prove it, and weak connectivity is not directed connectivity: the arrows only increase the state and there is no directed cycle.",
     "Theorem on weak connectivity (inherited); exact k=2", h=1.9)
def f060(fig):
    assert nest(2, 1) == 8 and nest(8, 2) == 36 and nest(5, 5) == 36
    ax = canvas(fig)
    X = {2: 0.9, 8: 2.6, 36: 4.3, 5: 5.7}
    for n, x in X.items():
        node(ax, x, 1.0, str(n), r=0.27, fc=C["paleblue"] if n in (2, 5) else "white", ec=C["blue"] if n in (2, 5) else C["ink"], lw=1.5 if n in (2, 5) else 0.9, size=8)
    arrow(ax, (1.17, 1.0), (2.33, 1.0), color=C["blue"], label="$N=1$", loff=(0, 0.2)); arrow(ax, (2.87, 1.0), (4.03, 1.0), color=C["blue"], label="$N=2$", loff=(0, 0.2))
    arrow(ax, (5.43, 1.0), (4.57, 1.0), color=C["verm"], label="$N=5$", loff=(0, 0.2))
    T(ax, 3.15, 0.35, "undirected path $2\\ -\\ 8\\ -\\ 36\\ -\\ 5$; edge directions are those of the nesting steps", size=7.5, color=C["grey"])


@fig(61, "prime-power-classes", "Prime-power class coordinates", "8", "prop:reduction-mod-kth-powers",
     "Figure~\\ref{fig:prime-power-classes} reads off the classes of $12$ and $243$ in $G_2$.",
     "Prime-exponent vectors and their classes modulo $k=2$ for the states $12=2^2\\cdot3$ and $243=3^5$: the exponents $(2,1)$ and $(0,5)$ reduce to the same class $(0,1)=\\epsilon_3$ in $G_2=\\bigoplus_p\\mathbb Z/2\\mathbb Z$. The class group is the direct sum over all primes of copies of $\\mathbb Z/k\\mathbb Z$; only the primes $2,3,5$ are drawn.",
     "Definition of G_k and eta_k; proposition on reduction modulo k-th powers; exact k=2", h=2.1)
def f061(fig):
    ps = (2, 3, 5)
    assert eta(12, 2) == (0, 1, 0, 0) == eta(243, 2)
    ax = canvas(fig)
    T(ax, 0.4, 1.8, "state", size=7.5, color=C["grey"], ha="left")
    for j, p in enumerate(ps): T(ax, 1.75 + 1.0 * j, 1.8, "$p=%d$" % p, size=7.5, color=C["grey"])
    T(ax, 5.0, 1.8, "class in $G_2$", size=7.5, color=C["grey"])
    for i, n in enumerate((12, 243)):
        y = 1.3 - i * 0.65
        f = factorint(n)
        T(ax, 0.4, y, "$%d$" % n, size=9, ha="left")
        for j, p in enumerate(ps):
            e = f.get(p, 0)
            box(ax, 1.75 + 1.0 * j, y, 0.6, 0.34, "$%d\\to%d$" % (e, e % 2), size=7.5, fc=C["paleblue"] if e % 2 else "white", ec=C["blue"])
        T(ax, 5.0, y, "$\\epsilon_3$", size=9, color=C["verm"])
    T(ax, 3.15, 0.1, "$G_k=\\bigoplus_p\\mathbb{Z}/k\\mathbb{Z}$:  $\\eta_k(n)=(v_p(n)\\bmod k)_p$", size=7.8, color=C["grey"])


@fig(62, "left-cancellative-universality", "Universality of the left-cancellative representation", "8", "thm:left-cancellative-universal",
     "Figure~\\ref{fig:left-cancellative-universality} gives the factorization of representations through $G_k$.",
     "Every representation $f$ of the nesting operation in a left-cancellative monoid $C$ factors as $f=\\psi\\circ\\eta_k$ through the class map $\\eta_k:\\mathbb Z_{>0}\\to G_k$, with a unique homomorphism $\\psi$. Hypotheses: $k\\geq2$, $C$ left cancellative, $f(x\\perp_kN)=f(x)f(N)$ whenever $N^{k-1}\\mid x$. Then $f(1)=1_C$, the values commute and $f(n)^k=1_C$.",
     "Theorem on the universal left-cancellative representation", h=1.9)
def f062(fig):
    ax = canvas(fig)
    box(ax, 1.0, 1.35, 1.3, 0.55, "$\\mathbb{Z}_{>0}$", size=10, ec=C["blue"]); box(ax, 3.4, 0.4, 1.3, 0.55, "$G_k$", size=10, ec=C["green"]); box(ax, 5.4, 1.35, 1.6, 0.55, "$C$ left cancellative", size=8, ec=C["verm"])
    arrow(ax, (1.65, 1.35), (4.6, 1.35), color=C["ink"], label="$f$ (representation of $\\perp_k$)", loff=(0, 0.17))
    arrow(ax, (1.3, 1.05), (2.85, 0.5), color=C["blue"], label="$\\eta_k$", loff=(-0.25, -0.05)); arrow(ax, (3.95, 0.5), (5.2, 1.05), color=C["green"], label="$\\psi$ (unique)", loff=(0.5, -0.1))
    T(ax, 3.3, 1.0, "$f=\\psi\\circ\\eta_k$", size=8.2)


@fig(63, "torsion-free-obstruction", "Torsion-free obstruction", "8", "thm:torsion-free-obstruction",
     "Figure~\\ref{fig:torsion-free-obstruction} contrasts the universal group with a torsion-free target.",
     "Each prime class $\\epsilon_p$ has order $k$ in $G_k$, so $G_k$ is far from trivial. A representation into a left-cancellative monoid without nontrivial elements of order dividing $k$ sends every class to the identity: it is constant with value $1_C$. The nontrivial universal group therefore needs targets with torsion.",
     "Theorem on the torsion-free obstruction", h=2.0)
def f063(fig):
    ax = canvas(fig)
    box(ax, 1.2, 1.4, 2.0, 0.7, "$G_k=\\bigoplus_p\\mathbb{Z}/k\\mathbb{Z}$\n$k\\,\\epsilon_p=0,\\ \\epsilon_p\\neq0$", size=8, ec=C["green"], fc=C["palegreen"])
    box(ax, 5.0, 1.4, 2.0, 0.7, "torsion-free $C$\n(no $c\\neq1$, $c^k=1$)", size=8, ec=C["verm"], fc=C["paleverm"])
    arrow(ax, (2.2, 1.4), (4.0, 1.4), color=C["ink"], label="$\\psi$: any homomorphism", loff=(0, 0.2), lsize=7.5)
    T(ax, 3.1, 0.75, "$\\psi(\\epsilon_p)^k=1\\ \\Rightarrow\\ \\psi(\\epsilon_p)=1$ for every prime $p$", size=8, color=C["verm"])
    T(ax, 3.1, 0.3, "so $f=\\psi\\circ\\eta_k$ is constant $1_C$", size=8, color=C["verm"])


@fig(64, "raw-versus-class", "Increasing states, returning classes", "8", "ex:recurrence",
     "Figure~\\ref{fig:raw-versus-class} follows the path $12\\to54\\to243$ in raw states and in classes.",
     "At $k=2$ repeating the label $2$ twice from $x=12$: $12\\to54\\to243$. Top: the raw states increase strictly. Bottom: their classes in $G_2$, given by the parities of the exponents of $2$ and $3$: $\\eta_2(12)=\\epsilon_3$, $\\eta_2(54)=\\epsilon_2+\\epsilon_3$, $\\eta_2(243)=\\epsilon_3$. The class returns after two steps although the state never returns.",
     "Theorem on recurrence of classes; example of recurrence at k=2; exact", h=2.3)
def f064(fig):
    st = [12, nest(12, 2), None]; st[2] = nest(st[1], 2); assert st == [12, 54, 243]
    cl = [eta(n, 2) for n in st]; assert cl[0] == cl[2] == (0, 1, 0, 0) and cl[1] == (1, 1, 0, 0)
    ax = canvas(fig)
    T(ax, 0.1, 1.75, "raw", size=8, ha="left", color=C["blue"]); T(ax, 0.1, 0.7, "class", size=8, ha="left", color=C["verm"])
    for i, (n, c) in enumerate(zip(st, cl)):
        x = 1.6 + i * 2.0
        box(ax, x, 1.75, 0.9, 0.42, "$%d$" % n, ec=C["blue"], fc=C["paleblue"])
        label = {(0, 1, 0, 0): "$\\epsilon_3$", (1, 1, 0, 0): "$\\epsilon_2+\\epsilon_3$"}[c]
        box(ax, x, 0.7, 1.1, 0.42, label, ec=C["verm"], fc=C["paleverm"] if i != 1 else "white")
        if i < 2:
            arrow(ax, (x + 0.45, 1.75), (x + 1.55, 1.75), color=C["blue"], label="$N=2$", loff=(0, 0.17)); arrow(ax, (x + 0.55, 0.7), (x + 1.45, 0.7), color=C["verm"])
    arrow(ax, (1.6, 0.4), (5.6, 0.4), color=C["verm"], rad=-0.25, kind="dashed", lw=0.8) if False else None
    T(ax, 3.6, 1.15, "$\\eta_2$", size=8, color=C["grey"])
    ax.annotate("", xy=(5.6, 0.45), xytext=(1.6, 0.45), arrowprops=dict(arrowstyle="-", color=C["verm"], lw=0.0))


@fig(65, "recurrence-quotient-not-word", "Recurrence in a quotient, not in a free word", "8", "thm:recurrence",
     "Figure~\\ref{fig:recurrence-quotient-not-word} contrasts the powers of $e_pe_q$ with their classes in $G_k$.",
     "At $k=3$ with $p=2$, $q=3$: the words $(e_pe_q)^m$ are pairwise different elements of the universal associative monoid for $m=0,1,2,\\dots$ (top), while their images $m(\\epsilon_p+\\epsilon_q)$ in $G_3$ run through three values and recur with period $3$ (bottom). The recurrence belongs to the quotient and not to the free word.",
     "Theorem on recurrence of classes; theorem on free submonoids; exact k=3", h=2.3)
def f065(fig):
    k = 3
    ax = canvas(fig)
    T(ax, 0.1, 1.8, "words", size=8, ha="left", color=C["blue"]); T(ax, 0.1, 0.75, "classes", size=8, ha="left", color=C["verm"])
    for m in range(7):
        x = 1.2 + m * 0.78
        box(ax, x, 1.8, 0.7, 0.4, "$(e_2e_3)^{%d}$" % m if m > 1 else ["$\\varepsilon$", "$e_2e_3$"][m], size=6.6, ec=C["blue"], fc=C["paleblue"])
        c = (m % k, m % k)
        T(ax, x, 0.9, "$%d\\,(\\epsilon_2{+}\\epsilon_3)$" % (m % k) if m % k else "$0$", size=6.2)
        node(ax, x, 0.55, "", r=0.09, fc=[C["green"], C["orange"], C["purple"]][m % k], ec="white")
        if m < 6: arrow(ax, (x + 0.35, 1.8), (x + 0.49, 1.8), color=C["blue"], lw=0.7, head=4)
    T(ax, 3.5, 0.15, "all words different  vs  classes repeat with period $k=3$", size=7.5, color=C["grey"])


@fig(66, "two-sorted-architecture", "Two-sorted versus one-sorted architecture", "8", "thm:two-sorted",
     "Figure~\\ref{fig:two-sorted-architecture} separates the evaluations of states and of labels in a two-sorted representation.",
     "A two-sorted representation evaluates states by $f$ and labels by $h$ with $f(x\\perp_kN)=f(x)h(N)$. For a group $C$ it is exactly a pair $(u,g)$: $f(x)=u\\,g(x)$ and $h(N)=g(r_k(N))$ with $g:\\mathbb Q^\\times_{>0}\\to C$ a homomorphism and $u=f(1)$. A word is admissible at a source prepared by the product of the divisibility demands of all its occurrences; each label being admissible at the source separately is not sufficient (at $k=2$ the labels of the word $(2,2)$ are each admissible at the source $2$, but $2\\perp_22=9$ is odd, so the second step is not). Example $k=2$: $x\\perp_22=9x/2$ gives $f(9x/2)=f(x)h(2)$, i.e. $g(9/2)=h(2)$.",
     "Definition of two-sorted representation; theorem on two-sorted representations in groups; exact k=2 example", h=2.6)
def f066(fig):
    ax = canvas(fig)
    box(ax, 1.0, 1.5, 1.2, 0.5, "state $x$\n$f(x)$", size=8, ec=C["blue"], fc=C["paleblue"]); box(ax, 1.0, 0.55, 1.2, 0.5, "label $N$\n$h(N)$", size=8, ec=C["verm"], fc=C["paleverm"])
    box(ax, 3.4, 1.0, 1.6, 0.6, "$f(x\\perp_kN)=f(x)\\,h(N)$\nwhen $N^{k-1}\\mid x$", size=7.5, ec=C["ink"])
    arrow(ax, (1.6, 1.45), (2.6, 1.15), color=C["blue"]); arrow(ax, (1.6, 0.6), (2.6, 0.9), color=C["verm"])
    box(ax, 5.55, 1.0, 1.5, 0.9, "group target:\n$f(x)=u\\,g(x)$\n$h(N)=g(r_k(N))$\n$u=f(1)$", size=7.3, ec=C["green"], fc=C["palegreen"])
    arrow(ax, (4.2, 1.0), (4.8, 1.0), color=C["green"])
    assert 2 % 2 == 0 and (2 * 9) % 2 == 0 and (Fraction(9, 2) * 2).denominator == 1  # 2 perp 2 = 9 (odd)
    assert 9 % 2 == 1
    T(ax, 3.15, 0.1, "a word needs a source prepared by the product of the demands of all its occurrences", size=8.4, color=C["grey"])


@fig(67, "restoring-torsion", "Restoring role identification forces torsion", "8", "thm:restoring",
     "Figure~\\ref{fig:restoring-torsion} lists the universal two-sorted objects and the effect of identifying the two roles.",
     "Universal two-sorted objects for group targets (corollary on universal objects): the free product $\\mathbb Z*\\mathbb Q^\\times_{>0}$ for arbitrary groups, $\\mathbb Z\\oplus\\mathbb Q^\\times_{>0}$ for abelian groups, and $\\mathbb Q^\\times_{>0}$ itself under the normalization $f(1)=1$. Imposing the identification $h=f$ of the two roles gives $f(1)=1$, $f(n)^k=1$ and $f=\\psi\\circ\\eta_k$ through $G_k$: torsion is forced. These are statements about group targets; for monoid targets the one-sorted theorem of the preceding figures applies instead.",
     "Corollary on universal objects; theorem on restoring the identification", h=2.3)
def f067(fig):
    ax = canvas(fig)
    items = [(3.15, 2.0, "$\\mathbb{Z}*\\mathbb{Q}^\\times_{>0}$  (arbitrary groups)", C["blue"]), (3.15, 1.35, "$\\mathbb{Z}\\oplus\\mathbb{Q}^\\times_{>0}$  (abelian groups)", C["green"]), (3.15, 0.7, "$\\mathbb{Q}^\\times_{>0}$  (with $f(1)=1$)", C["orange"])]
    for x, y, t, col in items: box(ax, 1.65, y, 2.9, 0.42, t, size=8, ec=col)
    arrow(ax, (1.65, 1.78), (1.65, 1.56), color=C["grey"], lw=0.8, kind="dashed"); arrow(ax, (1.65, 1.13), (1.65, 0.91), color=C["grey"], lw=0.8, kind="dashed")
    box(ax, 5.2, 1.35, 1.7, 0.7, "impose $h=f$:\n$f(1)=1$,  $f^k=1$", size=7.5, ec=C["ink"])
    box(ax, 5.2, 0.35, 1.7, 0.45, "$G_k$ (torsion)", size=8.5, ec=C["verm"], fc=C["paleverm"])
    arrow(ax, (3.15, 1.35), (4.35, 1.35), color=C["ink"]); arrow(ax, (5.2, 1.0), (5.2, 0.6), color=C["verm"])
