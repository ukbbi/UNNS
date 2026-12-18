from figstyle import *
from sympy import factorint, divisors
from f_ch03 import r, nest
import math, itertools


def expansions(y, k=2):
    out = []
    for N in range(1, y + 1):
        num = y * N ** (k - 1)
        if num % (N + 1) ** k == 0:
            x = num // (N + 1) ** k
            if x >= 1 and x % N ** (k - 1) == 0 and nest(x, N, k) == y: out.append((x, N))
    return out


def word_class(w, k=2, limit=2000):
    seen = {tuple(w)}; stack = [tuple(w)]
    while stack:
        cur = stack.pop()
        nxt = []
        for i, y in enumerate(cur):
            for x, N in expansions(y, k): nxt.append(cur[:i] + (x, N) + cur[i + 1:])
        for i in range(len(cur) - 1):
            a, b = cur[i], cur[i + 1]
            if nest(a, b, k) is not None: nxt.append(cur[:i] + (nest(a, b, k),) + cur[i + 2:])
        for n in nxt:
            if n not in seen:
                seen.add(n); stack.append(n)
                if len(seen) > limit: return None
    return seen


def powerfree(n, k): return all(e < k for e in factorint(n).values())


def singleton_criterion(w, k=2):
    return all(powerfree(n, k) for n in w) and all(w[i + 1] ** (k - 1) % 1 == 0 and w[i] % (w[i + 1] ** (k - 1)) != 0 for i in range(len(w) - 1))


@fig(53, "universal-presentation", "The universal associative presentation", "7", "def:universal-monoid",
     "Figure~\\ref{fig:universal-presentation} lists defining relations of the universal associative monoid.",
     "Defining relations $e_{x\\perp_2N}=e_xe_N$ of the universal associative monoid at $k=2$ for four admissible steps: $1\\perp1=4$, $4\\perp2=18$, $4\\perp4=25$ and $6\\perp3=32$. Each relation sets the generator of a state beside the product of the generator of the earlier state and the generator of the label. The roles of state and label use the same generator family; the defining relations encode admissible steps, not ordinary multiplication of the integers.",
     "Definition of the universal associative monoid; exact k=2", h=2.0)
def f053(fig):
    steps = [(1, 1), (4, 2), (4, 4), (6, 3)]
    ax = canvas(fig)
    T(ax, 3.15, 1.8, "admissible step $y=x\\perp_2N$  (with $N\\mid x$)", size=7.8, color=C["grey"])
    for i, (x, N) in enumerate(steps):
        y = nest(x, N); X = 0.75 + i * 1.55
        node(ax, X, 1.1 + 0.0, "", r=0.0)
        box(ax, X, 1.35, 1.2, 0.4, "$%d\\perp_2%d=%d$" % (x, N, y), size=7.8, fc=C["paleblue"], ec=C["blue"])
        box(ax, X, 0.6, 1.3, 0.4, "$e_{%d}=e_{%d}\\,e_{%d}$" % (y, x, N), size=8.2, fc="white", ec=C["green"], lw=1.2)
        arrow(ax, (X, 1.15), (X, 0.8), color=C["green"], lw=1.0)
    assert [nest(x, N) for x, N in steps] == [4, 18, 25, 32]


@fig(54, "moves-graph", "Expansion and contraction moves", "7", "ex:moves",
     "Figure~\\ref{fig:moves-graph} displays the moves among the words equal to $e_4$ and $e_{32}$.",
     "Moves at $k=2$. The class of $e_4$ is $\\{e_4,e_1e_1\\}$ (an expansion of $e_4$ and the reverse contraction). The letter $e_{32}$ has exactly two expansions, $e_6e_3$ and $e_8e_1$, so $e_6e_3=e_8e_1$ in the monoid. Expansions go down, contractions up. The classes are those computed by exhaustive enumeration of moves from the displayed words; no claim is made about words not shown.",
     "Definition of moves; example of moves at k=2; exact enumeration", h=2.3)
def f054(fig):
    assert word_class((4,)) == {(4,), (1, 1)}
    cl = word_class((32,)); assert (6, 3) in cl and (8, 1) in cl and expansions(32) == [(6, 3), (8, 1)] or sorted(expansions(32)) == [(6, 3), (8, 1)]
    ax = canvas(fig)
    box(ax, 1.3, 1.9, 0.9, 0.4, "$e_4$", ec=C["blue"], fc=C["paleblue"]); box(ax, 1.3, 0.6, 0.9, 0.4, "$e_1e_1$", ec=C["blue"])
    arrow(ax, (1.15, 1.7), (1.15, 0.8), color=C["blue"], label="expansion", loff=(-0.45, 0), lsize=7); arrow(ax, (1.45, 0.8), (1.45, 1.7), kind="dashed", color=C["blue"], label="contraction", loff=(0.5, 0), lsize=7)
    box(ax, 4.4, 1.9, 0.9, 0.4, "$e_{32}$", ec=C["green"], fc=C["palegreen"]); box(ax, 3.2, 0.6, 0.9, 0.4, "$e_6e_3$", ec=C["green"]); box(ax, 5.6, 0.6, 0.9, 0.4, "$e_8e_1$", ec=C["green"])
    arrow(ax, (4.1, 1.7), (3.4, 0.8), color=C["green"]); arrow(ax, (4.7, 1.7), (5.4, 0.8), color=C["green"])
    arrow(ax, (3.75, 0.62), (5.05, 0.62), kind="double", color=C["verm"], lw=1.2); T(ax, 4.4, 0.3, "$e_6e_3=e_8e_1$ (words with different letters)", size=7.5, color=C["verm"])


@fig(55, "singleton-test", "Singleton criteria", "7", "thm:singleton-classes",
     "Figure~\\ref{fig:singleton-test} applies the two singleton conditions to four words.",
     "The singleton criterion at $k=2$: a word is the only member of its class exactly when every letter is squarefree (first column) and no letter divides its predecessor (adjacent pairs). Checked: $e_2e_3$ passes both and is a singleton; $e_6e_3$ fails the second condition ($3\\mid6$, contraction to $e_{32}$); $e_4$ fails the first condition ($4=2^2$, expansion $e_1e_1$); $e_3e_6$ passes. The classes were also computed by exhaustive moves for each word.",
     "Theorem on singleton classes; exact k=2", h=2.1)
def f055(fig):
    ws = [(2, 3), (6, 3), (4,), (3, 6)]
    ax = canvas(fig)
    T(ax, 0.1, 1.85, "word", size=7.5, ha="left", color=C["grey"]); T(ax, 1.5, 1.85, "letters squarefree?", size=7.5, color=C["grey"]); T(ax, 3.3, 1.85, "no $n_{i+1}\\mid n_i$?", size=7.5, color=C["grey"]); T(ax, 5.2, 1.85, "class", size=7.5, color=C["grey"])
    for i, w in enumerate(ws):
        y = 1.5 - i * 0.4
        a = all(powerfree(n, 2) for n in w); b = all(w[j] % w[j + 1] != 0 for j in range(len(w) - 1))
        cl = word_class(w); single = len(cl) == 1
        assert single == (a and b)
        T(ax, 0.1, y, "$" + "".join("e_{%d}" % n for n in w) + "$", size=8, ha="left")
        T(ax, 1.5, y, "$\\checkmark$" if a else "$\\times$", size=9, color=C["green"] if a else C["verm"])
        T(ax, 3.3, y, "$\\checkmark$" if b else "$\\times$", size=9, color=C["green"] if b else C["verm"])
        T(ax, 5.2, y, "singleton" if single else "%d words" % len(cl), size=7.8, color=C["green"] if single else C["verm"])


@fig(56, "letter-one", "The asymmetric role of the letter one", "7", "cor:letter-one",
     "Figure~\\ref{fig:letter-one} compares $e_5e_1$ with $e_1e_5$.",
     "At $k=2$ the word $e_5e_1$ admits the contraction $5\\perp_21=20$, so $e_5e_1=e_{20}$. The word $e_1e_5$ admits no contraction ($5\\nmid1$) and is a singleton. The contraction is legal in one direction only; it is the admissibility of the label $1$ at every state, not a commutative multiplication of the numbers $1$ and $5$.",
     "Corollary on the letter one; example of singleton words; exact k=2", h=1.7)
def f056(fig):
    assert nest(5, 1) == 20 and nest(1, 5) is None and len(word_class((1, 5))) == 1 and (20,) in word_class((5, 1))
    ax = canvas(fig)
    box(ax, 1.0, 0.9, 0.9, 0.4, "$e_5e_1$", ec=C["blue"], fc=C["paleblue"]); box(ax, 3.1, 0.9, 0.9, 0.4, "$e_{20}$", ec=C["green"], fc=C["palegreen"])
    arrow(ax, (1.45, 0.9), (2.65, 0.9), color=C["blue"], label="$5\\perp_21=20$", loff=(0, 0.17), lsize=7.5)
    box(ax, 5.3, 0.9, 0.9, 0.4, "$e_1e_5$", ec=C["verm"], fc=C["paleverm"]); T(ax, 5.3, 0.45, "no move: $5\\nmid1$\n(singleton)", size=7.2, color=C["verm"])


@fig(57, "free-prime-submonoid", "Free submonoid of prime letters", "7", "thm:free-submonoids",
     "Figure~\\ref{fig:free-prime-submonoid} draws the words in two of the free generators.",
     "The elements $a_p=e_2e_p$ ($p$ odd prime) freely generate a submonoid. Drawn: the words of length at most three in $a_3$ and $a_5$, a binary tree whose vertices are pairwise distinct elements (checked at $k=2,3$ by the singleton criterion); the generators $a_7,a_{11},\\dots$ extend the tree to countably many branches.",
     "Theorem on free submonoids and non-commutativity; exact k=2, 3", h=2.5)
def f057(fig):
    for k in (2, 3):
        for L in range(1, 4):
            for ws in itertools.product((3, 5), repeat=L):
                w = tuple(x for p in ws for x in (2, p))
                assert all(powerfree(n, k) for n in w) and all(w[i] % (w[i + 1] ** (k - 1)) != 0 for i in range(len(w) - 1))
    ax = canvas(fig)
    pos = {(): (3.15, 2.3)}
    for L in range(1, 4):
        for ws in itertools.product((3, 5), repeat=L):
            idx = int("".join("0" if p == 3 else "1" for p in ws), 2)
            x = 3.15 + ((idx + 0.5) / 2 ** L - 0.5) * 6.0
            y = 2.3 - 0.62 * L
            pos[ws] = (x, y)
            par = pos[ws[:-1]]
            arrow(ax, (par[0], par[1] - 0.1), (x, y + 0.12), color=C["blue"] if ws[-1] == 3 else C["verm"], lw=0.8, head=4, kind="line")
    for ws, (x, y) in pos.items():
        if ws == (): node(ax, x, y, "$\\varepsilon$", r=0.12, size=7)
        elif len(ws) < 3:
            node(ax, x, y, "", r=0.07, fc=C["paleblue"], ec=C["blue"])
        else:
            node(ax, x, y, "", r=0.07, fc=C["paleblue"], ec=C["blue"])
            T(ax, x, y - 0.22, "$" + "".join("a_{%d}" % p for p in ws) + "$", size=6.2)
    T(ax, 1.0, 2.3, "$a_3$", size=8, color=C["blue"]); T(ax, 5.35, 2.3, "$a_5$", size=8, color=C["verm"])
    T(ax, 3.15, 0.0, "", size=1)
    T(ax, 6.2, 2.3, "$\\cdots$ $a_7,a_{11},\\ldots$", size=7.5, ha="right", color=C["grey"])


@fig(58, "left-cancellation-failure", "Left cancellation failure without a zero", "7", "thm:no-cancellation-no-zero",
     "Figure~\\ref{fig:left-cancellation-failure} exhibits the left cancellation failure at $p=2$, $q=3$, $k=2$.",
     "At $k=2$ with $p=2$, $q=3$ and $x=(pq)^{k-1}=6$: the two histories $6\\perp2\\perp3=27\\perp3=144$ and $6\\perp3\\perp2=32\\perp2=144$ end at the same state, so $e_6(e_2e_3)=e_{144}=e_6(e_3e_2)$, while the right factors $e_2e_3$ and $e_3e_2$ are different elements (both are singleton classes). The monoid has no left or right zero, so the failure is not caused by an absorbing element.",
     "Theorem on failure of left cancellation and absence of a zero; exact k=2", h=2.2)
def f058(fig):
    assert nest(nest(6, 2), 3) == 144 == nest(nest(6, 3), 2) and nest(6, 2) == 27 and nest(6, 3) == 32
    assert len(word_class((2, 3))) == 1 and len(word_class((3, 2))) == 1
    ax = canvas(fig)
    box(ax, 0.6, 1.2, 0.75, 0.4, "$e_6$", ec=C["blue"], fc=C["paleblue"])
    box(ax, 2.45, 1.8, 1.0, 0.4, "$e_6\\,e_2e_3$", ec=C["blue"]); box(ax, 2.45, 0.6, 1.0, 0.4, "$e_6\\,e_3e_2$", ec=C["verm"])
    box(ax, 4.6, 1.2, 1.1, 0.4, "$e_{144}$", ec=C["green"], fc=C["palegreen"])
    arrow(ax, (0.95, 1.35), (1.9, 1.75), color=C["blue"]); arrow(ax, (0.95, 1.05), (1.9, 0.65), color=C["verm"])
    arrow(ax, (3.0, 1.75), (4.05, 1.35), color=C["blue"], label="$6\\to27\\to144$", loff=(0.35, 0.22), lsize=7); arrow(ax, (3.0, 0.65), (4.05, 1.05), color=C["verm"], label="$6\\to32\\to144$", loff=(0.35, -0.22), lsize=7)
    T(ax, 5.65, 1.2, "equal", size=7.5, color=C["green"])
    T(ax, 3.15, 0.1, "$e_2e_3\\neq e_3e_2$ (distinct singleton classes), yet $e_6(e_2e_3)=e_6(e_3e_2)$", size=7.5, color=C["grey"])


@fig(59, "strict-hierarchy", "Strict universal hierarchy of one-sorted representations", "7", "thm:strict-hierarchy",
     "Figure~\\ref{fig:strict-hierarchy} places the three one-sorted universal objects in a chain with the relation behind each reduction.",
     "The chain $\\mathcal U_k\\twoheadrightarrow\\mathcal U_k^{\\mathrm{ab}}\\twoheadrightarrow G_k$ at $k=2$, with $p=2$, $q=3$. The first reduction forgets the order: $e_2e_3\\neq e_3e_2$ in $\\mathcal U_k$ but they are equal in $\\mathcal U_k^{\\mathrm{ab}}$. The second forgets multiplication of letters: $e_2e_3\\neq e_6$ in $\\mathcal U_k^{\\mathrm{ab}}$ but both map to $\\epsilon_2+\\epsilon_3$ in $G_k$. This chain concerns representations of the operation on the positive integers and is distinct from the chain of the monoid of partial transformations.",
     "Theorem on the strict hierarchy; example p=2, q=3", h=2.2)
def f059(fig):
    ax = canvas(fig)
    for x, t, col in ((1.0, "$\\mathcal{U}_k$", C["blue"]), (3.15, "$\\mathcal{U}_k^{\\mathrm{ab}}$", C["green"]), (5.3, "$G_k$", C["verm"])):
        box(ax, x, 1.4, 1.3, 0.55, t, size=10.5, ec=col, lw=1.5)
    arrow(ax, (1.65, 1.4), (2.5, 1.4), color=C["ink"]); arrow(ax, (3.8, 1.4), (4.65, 1.4), color=C["ink"])
    T(ax, 2.07, 1.65, "order", size=7.2, color=C["grey"]); T(ax, 4.22, 1.65, "products", size=7.2, color=C["grey"])
    T(ax, 1.0, 0.8, "$e_2e_3\\neq e_3e_2$", size=7.8, color=C["blue"]); T(ax, 3.15, 0.8, "$e_2e_3=e_3e_2$\n$e_2e_3\\neq e_6$", size=7.8, color=C["green"]); T(ax, 5.3, 0.8, "$e_2e_3,\\ e_6\\mapsto\\epsilon_2+\\epsilon_3$", size=7.8, color=C["verm"])
