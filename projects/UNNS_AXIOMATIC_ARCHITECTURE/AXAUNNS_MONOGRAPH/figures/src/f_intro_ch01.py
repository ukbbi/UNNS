from figstyle import *
from sympy import factorint, divisors

# ------------------------------------------------------------------ Introduction
@fig(1, "investigation-map", "The five-part axiomatic investigation", "intro", "heading:Scope of the investigation",
     "Figure~\\ref{fig:investigation-map} shows how the five parts of the monograph start from one law and one carrier.",
     "Organization of the investigation. The nesting law, the carrier and admissibility are the inputs; each part examines one aspect of their consequences. Lines indicate the organization of the book and are not logical implications or quotient maps; the later parts are not quotients of the earlier ones.",
     "Introduction; Parts I to V; part openings", h=3.1)
def f001(fig):
    ax = canvas(fig)
    box(ax, 3.15, 2.75, 5.3, 0.55, r"nesting law $x\perp_kN=x(N+1)^k/N^{k-1}$, carrier, admissibility $N^{k-1}\mid x$", fc=C["paleblue"], ec=C["blue"], size=8.5)
    parts = [("Part I", "generative\nstructure", "Ch. 1-4", "succession, order,\nelementary laws,\npersistence", C["blue"]),
             ("Part II", "universal\nrepresentations", "Ch. 5-8", "cancellation,\ncommutativity,\nassociativity, $G_k$", C["green"]),
             ("Part III", "arithmetic carriers\nand completion", "Ch. 9-11", "Gaussian, dyadic,\nlocal; collapse\nat zero", C["orange"]),
             ("Part IV", "unbounded\ncontinuation", "Ch. 12-14", "limits, schedules,\ntranscendence", C["verm"]),
             ("Part V", "observation and\nindependence", "Ch. 15-17", "recovery, markings,\nsynthesis", C["purple"])]
    w = 1.16
    xs = [0.62 + i * 1.265 for i in range(5)]
    for x, (p, t, ch, d, col) in zip(xs, parts):
        arrow(ax, (3.15 + (x - 3.15) * 0.25, 2.47), (x, 1.97), kind="line", color=col, lw=1.2)
        box(ax, x, 1.55, w, 0.85, "", fc="white", ec=col, lw=1.3)
        T(ax, x, 1.84, p, size=8.5, weight="bold", color=col)
        T(ax, x, 1.55, t, size=8)
        T(ax, x, 1.2, ch, size=7.5, color=C["grey"])
        T(ax, x, 0.5, d, size=7.3)
        arrow(ax, (x, 1.12), (x, 0.8), kind="line", color=col, lw=0.8)
    # brackets
    ax.plot([0.04, 0.04, 3.88, 3.88], [0.05, 0.0, 0.0, 0.05], color=C["grey"], lw=0.8)
    T(ax, 1.96, -0.0 + 0.2 - 0.2, "", size=7)
    T(ax, 1.96, 0.13, "finite architecture and its representations", size=7.5, color=C["grey"], va="bottom")
    ax.plot([3.95, 3.95, 6.26, 6.26], [0.05, 0.0, 0.0, 0.05], color=C["grey"], lw=0.8)
    T(ax, 5.1, 0.13, "unbounded histories and observation", size=7.5, color=C["grey"], va="bottom")


import textwrap
@fig(2, "six-origins", "Six origins of mathematical structure", "intro", "heading:The problem of mathematical axioms",
     "Figure~\\ref{fig:six-origins} lists the six kinds of origin of structure that the monograph distinguishes, each with one established conclusion under its hypotheses.",
     "Six descriptive origins of structure around one nesting architecture, each with one established conclusion, the hypotheses under which it is proved, and its chapter. The origins classify where a result comes from; they are not six postulates, and one property can have different origins in different realizations.",
     "Introduction; Section on the origins of structure in Chapter 17; hypotheses as in the cited theorems", h=4.3)
def f002(fig):
    ax = canvas(fig)
    items = [("generative", "In the positive-integer realization no admissible step is the identity and every step strictly increases the state (Chapter 1).", C["blue"]),
             ("relational", "In the positive-integer realization the successor is the unique self-map that follows edges and preserves edges (Chapter 2).", C["sky"]),
             ("representational", "In the positive-integer realization, requiring left cancellation identifies exactly the transformations with equal multipliers (Chapter 5).", C["green"]),
             ("arithmetic", "For a weakly connected integral domain of characteristic $0$ the universal left-cancellative group is $F^\\times/J_R^k$, and it depends on the carrier (Chapter 11).", C["orange"]),
             ("recurrence-driven", "For schedules $N_{m+1}=A_m^{c_m}$ the limit is rational if $c_m=1$ eventually and transcendental if $c_m\\geq2$ infinitely often (Chapter 14).", C["verm"]),
             ("informational", "In the synchronized dyadic model an unbounded family of degrees recovers the schedule; finitely many degrees do not (Chapter 15).", C["purple"])]
    top = 4.05
    hub = box(ax, 0.62, top - 1.95, 1.05, 3.9, "nesting\narchitecture", fc=C["paleblue"], ec=C["blue"], size=8.4)
    for i, (name, concl, col) in enumerate(items):
        y = top - i * 0.7 - 0.1
        box(ax, 2.3, y, 1.4, 0.5, name, ec=col, lw=1.4, size=8.4)
        T(ax, 3.2, y, "\n".join(textwrap.wrap(concl, 52)), size=8.4, ha="left")
        arrow(ax, (1.15, y), (1.6, y), kind="line", color=col, lw=1.2)


@fig(3, "nesting-event", "Anatomy of a nesting event", "intro", "heading:Nesting and recurrence",
     "Figure~\\ref{fig:nesting-event} follows one nesting step in detail.",
     "One nesting step at $k=2$ with state $x=12$ and label $N=2$. Admissibility asks that $N^{k-1}=2$ divide $x=12$. The step removes the label $k-1=1$ time and adjoins its successor $N+1=3$ a total of $k=2$ times: $12\\perp_22=12\\cdot3^2/2=54$.",
     "Introduction; Definition of the nesting step (Chapter 1)", h=2.0)
def f003(fig):
    ax = canvas(fig)
    box(ax, 0.75, 1.15, 1.1, 0.7, "state\n$x=12=2^2\\cdot3$", fc=C["paleblue"], ec=C["blue"])
    box(ax, 0.75, 0.3, 1.1, 0.5, "label $N=2$", fc=C["paleverm"], ec=C["verm"])
    box(ax, 2.2, 1.15, 1.2, 0.7, "admissible?\n$N^{k-1}=2\\mid12$ yes", fc="white", ec=C["grey"])
    box(ax, 3.55, 1.15, 1.1, 0.7, "remove $N^{k-1}$:\n$12/2=6$", fc="white", ec=C["ink"])
    box(ax, 4.85, 1.15, 1.15, 0.7, "adjoin $(N+1)^k$:\n$6\\cdot3^2$", fc="white", ec=C["ink"])
    box(ax, 6.0, 1.15, 0.55, 0.7, "$54$", fc=C["palegreen"], ec=C["green"], size=10)
    arrow(ax, (1.3, 1.15), (1.6, 1.15)); arrow(ax, (2.8, 1.15), (3.0, 1.15)); arrow(ax, (4.1, 1.15), (4.27, 1.15)); arrow(ax, (5.43, 1.15), (5.72, 1.15))
    arrow(ax, (1.3, 0.4), (2.2, 0.8), kind="dashed", color=C["verm"])
    T(ax, 3.2, 0.4, r"$12\perp_2 2=12\cdot\frac{3^2}{2}=54=r_2(2)\cdot12,\quad r_2(2)=9/2$", size=8.5)


@fig(4, "three-questions", "Realization, reconstruction and necessity", "intro", "heading:Representation and structural necessity",
     "Figure~\\ref{fig:three-questions} separates the three questions asked of every structure, using succession as the example.",
     "Three different questions, illustrated by succession in the positive-integer realization. The dashed grey links record that an answer to one question does not by itself answer another. Realization: Chapter 2, Corollary on label-one carriers. Structural uniqueness: Chapter 2, edge-following and edge-preserving self-maps. Definability: parameter-free first-order for $k=2$; for $k\\geq3$ no state is definable and the definability of the continuation is not decided.",
     "Introduction; Chapter 2 (realization, uniqueness, definability)", h=2.6)
def f004(fig):
    ax = canvas(fig)
    cols = [("Realization", "Is a successor\nstructure present?", "yes: every state generates\n$x,\\ s_k(x),\\ s_k^2(x),\\dots$ without\nrepetition, degrees strictly\nincreasing; every $k\\geq2$", C["blue"]),
            ("Reconstruction", "Is it definable from\nthe prescribed relation?", "$k=2$: first-order, no\nparameters. $k\\geq3$: no state\nis definable; definability\nof the continuation not decided", C["green"]),
            ("Necessity", "Is it unique under\nstated conditions?", "unique self-map that follows\nedges and preserves edges,\nfor every $k\\geq2$; Peano\nconditions on the generated\ncarrier only", C["verm"])]
    xs = [1.05, 3.15, 5.25]
    for x, (h, q, a, col) in zip(xs, cols):
        box(ax, x, 2.2, 1.9, 0.38, h, fc=col, ec=col, color="white", weight="bold")
        box(ax, x, 1.7, 1.9, 0.5, q, fc="white", ec=col)
        box(ax, x, 0.8, 1.9, 1.3, a, fc="white", ec=col, size=7.5)
        arrow(ax, (x, 1.45), (x, 1.45), kind="line")
    for a, b in ((1.05, 3.15), (3.15, 5.25)):
        arrow(ax, (a + 1.0, 1.7), (b - 1.0, 1.7), kind="dashed", color=C["grey"], lw=0.9, head=6)
        arrow(ax, (b - 1.0, 1.7), (a + 1.0, 1.7), kind="dashed", color=C["grey"], lw=0.9, head=6, rad=0.0)

# ------------------------------------------------------------------ Chapter 1
def lattice_positions(ds):
    """Hasse diagram positions for the divisors of 12."""
    pos = {1: (0, 0), 2: (-0.8, 1), 3: (0.8, 1), 4: (-1.6, 2), 6: (0, 2), 12: (-0.8, 3)}
    return pos


@fig(5, "admissibility-lattice", "Admissibility on the divisibility lattice", "1", "lem:admissibility",
     "Figure~\\ref{fig:admissibility-lattice} marks the admissible labels at the state $12$ for $k=2$ and $k=3$.",
     "Admissible labels at $x=12$ on the divisibility lattice of the divisors of $12$ (an edge joins a divisor to a prime multiple of it). For $k=2$ the labels are the divisors $1,2,3,4,6,12$ ($N\\mid12$). For $k=3$ they are the $N$ with $N^2\\mid12$, namely $1$ and $2$. Below each divisor, the demand $N^{k-1}$.",
     "Lemma on admissibility, x=12, k=2,3; exact divisibility", h=2.7)
def f005(fig):
    pos = lattice_positions(None)
    edges = [(1, 2), (1, 3), (2, 4), (2, 6), (3, 6), (4, 12), (6, 12)]
    for panel, (k, x0) in enumerate(((2, 1.6), (3, 4.65))):
        ax = canvas(fig)
        T(ax, x0, 2.45, "$k=%d$:  $N^{%d}\\mid12$" % (k, k - 1), size=8.5, weight="bold")
        adm = {N for N in divisors(12) if 12 % (N ** (k - 1)) == 0}
        assert adm == ({1, 2, 3, 4, 6, 12} if k == 2 else {1, 2})
        P = {n: (x0 + 0.8 * pos[n][0] * 1.0 + 0.0, 0.25 + 0.65 * pos[n][1]) for n in pos}
        for a, b in edges:
            arrow(ax, P[a], P[b], kind="line", color=C["grey"], lw=0.8)
        for n in pos:
            on = n in adm
            node(ax, *P[n], str(n), r=0.19, fc=C["paleblue"] if on else "white", ec=C["blue"] if on else C["grey"], color=C["ink"] if on else C["grey"], lw=1.4 if on else 0.7)
            T(ax, P[n][0] + 0.33, P[n][1] - 0.02, "$%d$" % (n ** (k - 1)), size=6.5, color=C["verm"] if on else C["grey"])


@fig(6, "valuation-action", "Prime-valuation action", "1", "lem:valuation-action",
     "Figure~\\ref{fig:valuation-action} shows the step $12\\perp_22=54$ in prime-exponent coordinates.",
     "The step $12\\perp_22=54$ ($k=2$) in the exponents of the primes $2$ and $3$. A nesting step subtracts $(k-1)v_p(N)$ and adds $k\\,v_p(N+1)$ to the exponent of each prime $p$. Here $N=2$, $N+1=3$: the exponent of $2$ falls from $2$ to $2-1\\cdot1=1$ and that of $3$ rises from $1$ to $1+2\\cdot1=3$, so $(v_2,v_3)=(2,1)\\mapsto(1,3)$.",
     "Lemma on the valuation action; exact", h=2.7)
def f006(fig):
    k, x, N = 2, 12, 2
    fx, fy = factorint(x), factorint(x * (N + 1) ** k // N ** (k - 1))
    assert (fx[2], fx[3]) == (2, 1) and (fy[2], fy[3]) == (1, 3)
    ax = canvas(fig)
    for p, x0 in ((2, 1.3), (3, 4.2)):
        a, b = fx[p], fy[p]
        T(ax, x0 + 0.65, 2.45, "prime $p=%d$" % p, size=8.5)
        for j in range(4):
            ax.add_patch(Rectangle((x0, 0.35 + 0.38 * j), 0.5, 0.34, fc=(C["paleblue"] if j < a else "white"), ec=C["blue"], lw=0.7))
            ax.add_patch(Rectangle((x0 + 0.8, 0.35 + 0.38 * j), 0.5, 0.34, fc=(C["palegreen"] if j < b else "white"), ec=C["green"], lw=0.7))
        T(ax, x0 + 0.25, 0.15, "$x=12$", size=7.5); T(ax, x0 + 1.05, 0.15, "$54$", size=7.5)
        T(ax, x0 - 0.2, 0.35 + 0.38 * (a - 1) + 0.17, "$%d$" % a, size=7.5, ha="right")
        T(ax, x0 + 1.5, 0.35 + 0.38 * (b - 1) + 0.17, "$%d$" % b, size=7.5, ha="left")
    T(ax, 2.0, 2.1, r"$-(k-1)v_2(N)=-1$", size=8, color=C["verm"])
    T(ax, 4.9, 2.1, r"$+k\,v_3(N+1)=+2$", size=8, color=C["verm"])
    T(ax, 0.5, 1.0, "exponent", size=7.5, rotation=90, color=C["grey"])


@fig(7, "successor-graph", "The generated successor inside the nesting graph", "1", "thm:generated-carrier",
     "Figure~\\ref{fig:successor-graph} displays the label-one successors $1\\to4\\to16\\to64$ inside a finite part of the nesting graph at $k=2$.",
     "A finite portion of the nesting graph at $k=2$. Heavy arrows are the label-one steps $1\\to4\\to16\\to64$; thin arrows are the other admissible steps from $4$ (labels $2,4$) and from $16$ (labels $2,4,8,16$), labelled by the label. The outgoing degrees $D_2(1)=1$, $D_2(4)=3$, $D_2(16)=5$ are written at the sources. Only a finite part of the graph is drawn; the figure illustrates the successor and does not prove its uniqueness.",
     "Theorem on strict growth; corollary on label-one carriers; exact, k=2", h=3.0)
def f007(fig):
    k = 2
    def ch(x): return [(N, x * (N + 1) ** k // N ** (k - 1)) for N in divisors(x)]
    assert [y for _, y in ch(4)] == [16, 18, 25] and [y for _, y in ch(16)] == [64, 72, 100, 162, 289]
    ax = canvas(fig)
    xs = {1: 0.6, 4: 2.0, 16: 3.5, 64: 5.1}
    y0 = 2.35
    for n, x in xs.items():
        node(ax, x, y0, str(n), r=0.24, fc=C["paleblue"], ec=C["blue"], lw=1.6, size=8)
    for a, b in ((1, 4), (4, 16), (16, 64)):
        arrow(ax, (xs[a] + 0.24, y0), (xs[b] - 0.24, y0), lw=2.0, color=C["blue"], label="$N=1$", loff=(0, 0.17))
    for n, deg in ((1, 1), (4, 3), (16, 5)):
        T(ax, xs[n], y0 + 0.5, "$D_2=%d$" % deg, size=7.5, color=C["verm"])
    T(ax, xs[64], y0 + 0.5, "$D_2=7$", size=7.5, color=C["grey"])
    kids = {4: [(N, y) for N, y in ch(4) if N != 1], 16: [(N, y) for N, y in ch(16) if N != 1]}
    for src, lst in kids.items():
        m = len(lst)
        for i, (N, y) in enumerate(lst):
            x = xs[src] + (-0.45 + 0.9 * i / max(m - 1, 1)) * (0.45 if src == 4 else 0.9) * (1.2 if m > 2 else 1.4)
            yy = 0.9 if src == 4 else 0.9
            x = (xs[src] - 0.8 + 1.6 * (i / (m - 1))) if src == 4 else (3.7 + 2.3 * (i / (m - 1)))
            yy = 1.25 if src == 4 else 0.45
            node(ax, x, yy, str(y), r=0.21, size=7)
            arrow(ax, (xs[src] + (x - xs[src]) * 0.15, y0 - 0.25), (x, yy + 0.21), color=C["ink"], lw=0.7, rad=0.0, label="$N=%d$" % N, lpos=(0.55 if src == 4 else 0.32 + 0.14 * i), loff=(-0.3 if x < xs[src] else 0.3, 0.0), lsize=8.4, head=5)


@fig(8, "domain-two-step", "Partial domain of a two-step word", "1", "prop:domain",
     "Figure~\\ref{fig:domain-two-step} compares the domains of the two orderings of the labels $1$ and $2$.",
     "The words $(1,2)$ and $(2,1)$ at $k=2$ have the same multiplier $r_2(1)r_2(2)=4\\cdot\\tfrac92=18$, but different domains: $(1,2)$ is defined at every positive integer (after label $1$ the state $4x$ is even), whereas $(2,1)$ needs $2\\mid x$ in its first step. Filled markers show the sources $1,\\dots,14$ at which each word is defined. The two steps are not interchangeable on their whole domains.",
     "Proposition on the domain of a history; k=2, exact", h=1.9)
def f008(fig):
    ax = canvas(fig)
    for row, (name, y, dom) in enumerate((("$(1,2)$: least source $1$", 1.35, lambda x: True), ("$(2,1)$: least source $2$", 0.65, lambda x: x % 2 == 0))):
        T(ax, 0.1, y, name, size=8, ha="left")
        for x in range(1, 15):
            X = 2.5 + (x - 1) * 0.27
            on = dom(x)
            ax.add_patch(Circle((X, y), 0.09, fc=C["blue"] if on else "white", ec=C["blue"] if on else C["grey"], lw=0.8))
            if row == 1:
                T(ax, X, 0.35, str(x), size=6.5, color=C["grey"])
    T(ax, 6.2, 1.0, "$\\rho=18$", size=9, color=C["verm"], ha="right")
    T(ax, 2.5 + 13 * 0.27 + 0.0, 1.8, "sources $x=1,\\dots,14$", size=7.5, ha="right", color=C["grey"])
    # check exact
    k = 2
    def apply(x, w):
        for N in w:
            if x % N ** (k - 1): return None
            x = x * (N + 1) ** k // N ** (k - 1)
        return x
    for x in range(1, 15):
        assert apply(x, (1, 2)) == 18 * x
        assert (apply(x, (2, 1)) == 18 * x) == (x % 2 == 0) and (apply(x, (2, 1)) is not None) == (x % 2 == 0)


@fig(9, "four-levels", "Four levels of generative representation", "1", "def:four-levels",
     "Figure~\\ref{fig:four-levels} arranges the four levels of representation of the nesting law, with the graph beside them.",
     "The four levels of representation. The first link is a construction, not a homomorphism: the histories are the words of admissible steps of the elementary operation. The two arrows below it are the surjective homomorphisms of the monograph: a word determines its partial transformation (least source $\\delta$ and multiplier $\\rho$), and a transformation determines its multiplier. The nesting graph is the relational representation; it stands beside the algebraic chain and is not a fifth quotient.",
     "Definition 1.20 (four levels); Chapter 1", h=4.8)
def f009(fig):
    ax = canvas(fig, ylim=(-1.1, 3.7))
    lv = [("1. elementary operation", "$x\\perp_kN=x(N+1)^k/N^{k-1}$, defined if $N^{k-1}\\mid x$", 3.3),
          ("2. monoid of histories $\\mathsf{R}$", "words $N_1\\cdots N_n$ of labels; free monoid", 2.3),
          ("3. partial transformations $\\mathcal T_k$", "$\\tau_w:x\\mapsto\\rho_k(w)x$ on $\\delta_k(w)\\mathbb Z_{>0}$", 1.3),
          ("4. multiplier monoid $\\mathsf{M}_k$", "$\\rho_k(w)\\in\\mathbb Q_{>0}^\\times$", 0.3)]
    for t, d, y in lv:
        box(ax, 3.15, y, 6.0, 0.72, "", fc=C["paleblue"], ec=C["blue"])
        T(ax, 0.3, y + 0.14, t, size=8.4, ha="left", weight="bold"); T(ax, 0.3, y - 0.15, d, size=8.4, ha="left")
    for (y1, y2, lab) in ((3.3, 2.3, "construction (histories)"), (2.3, 1.3, "$w\\mapsto\\tau_w=(\\delta,\\rho)$"), (1.3, 0.3, "$\\tau\\mapsto\\rho$")):
        if y1 == 3.3: ax.plot([4.6, 4.6], [y1 - 0.36, y2 + 0.36], color=C["blue"], lw=1.2, ls="--")   # construction, not a homomorphism
        else: arrow(ax, (4.6, y1 - 0.36), (4.6, y2 + 0.36), color=C["blue"], lw=1.2)
        T(ax, 4.75, (y1 + y2) / 2, lab, size=8.4, ha="left", color=C["blue"])
    box(ax, 3.15, -0.7, 6.0, 0.72, "relational representation of level 1: the nesting graph $\\mathcal G_k$\nwith states as vertices and edges $x\\to x\\perp_kN$", fc=C["pale"], ec=C["grey"], ls="--", size=8.4)

@fig(10, "identity-contrast", "Identity without an identity step", "1", "prop:no-identity",
     "Figure~\\ref{fig:identity-contrast} contrasts the identity of the higher levels with the absence of an identity step.",
     "Left: the multipliers $r_k(N)=(N+1)^k/N^{k-1}$ of the labels $N=1,\\dots,6$ for $k=2$ and $k=3$, all larger than $1$; label one has multiplier $2^k$ ($4$ and $8$), not $1$. Right: the empty word, the identity transformation and the multiplier $1$ form the identity at levels two to four; no elementary step is an identity.",
     "Proposition on the identity at the four levels; exact multipliers", h=2.5)
def f010(fig):
    fg = fig
    ax = fg.add_axes([0.08, 0.18, 0.5, 0.74])
    ax.grid(True, lw=0.3, color="#d0d0d0"); ax.set_axisbelow(True)
    Ns = np.arange(1, 7)
    for k, col, off in ((2, C["blue"], -0.18), (3, C["verm"], 0.18)):
        r = [Fraction((N + 1) ** k, N ** (k - 1)) for N in Ns]
        assert r[0] == 2 ** k and all(x > 1 for x in r)
        ax.bar(Ns + off, [float(x) for x in r], width=0.34, color=col, label="$k=%d$" % k)
    ax.axhline(1, color=C["ink"], lw=1.0, ls="--"); ax.text(6.5, 1.25, "$1$", ha="right", fontsize=8)
    ax.set_xlabel("label $N$", fontsize=8); ax.set_ylabel("multiplier $r_k(N)$", fontsize=8)
    ax.legend(fontsize=7.5, frameon=False, loc="upper left"); ax.tick_params(labelsize=7.5)
    ax.annotate("label one: $2^k$", (1.18, 8.0), (3.3, 8.8), fontsize=8.4, arrowprops=dict(arrowstyle="->", lw=0.7))
    ax.set_ylim(0, 11)
    ax2 = canvas(fg, rect=(0.62, 0.05, 0.37, 0.9), xlim=(0, 2.3), ylim=(0, 2.3))
    box(ax2, 1.15, 1.85, 2.1, 0.45, "empty word: identity at levels 2-4", fc=C["palegreen"], ec=C["green"], size=7)
    T(ax2, 1.15, 1.35, "identity transformation, multiplier $1$", size=7.2)
    box(ax2, 1.15, 0.65, 2.1, 0.65, "every nonempty word:\nmultiplier $>1$ on $\\mathbb Z_{>0}$;\nno elementary identity step", fc="white", ec=C["verm"], size=7)


@fig(11, "degree-rhythm", "Degree rhythm along label-one trajectories", "1", "thm:rhythm",
     "Figure~\\ref{fig:degree-rhythm} plots the outgoing degree along label-one trajectories from $x=1$.",
     "Left: the outgoing degree $D_k(2^{kn})=1+n+\\lfloor n/(k-1)\\rfloor$ along the label-one trajectory from $x=1$ ($a=0$, $C=1$) for $k=2,3,4,5$. Right: the increments $\\Delta_n$, equal to $2$ when $n\\equiv k-2\\pmod{k-1}$ and $1$ otherwise; for $k=2$ every increment is $2$, and for $k\\geq3$ the pattern has minimal period $k-1$ with one doubled increment per period (Theorem on the structural rhythm law).",
     "Theorem on the rhythm law, exact; computed by counting divisors", h=2.7)
def f011(fig):
    ax1 = fig.add_axes([0.07, 0.17, 0.4, 0.75]); ax2 = fig.add_axes([0.56, 0.17, 0.41, 0.75])
    cols = [C["blue"], C["verm"], C["green"], C["purple"]]
    from sympy import divisor_count
    n = np.arange(0, 13)
    for k, col in zip((2, 3, 4, 5), cols):
        D = []
        for m in n:
            x = 2 ** (k * int(m))
            D.append(sum(1 for N in divisors(x) if x % (N ** (k - 1)) == 0))
        assert D == [1 + int(m) + int(m) // (k - 1) for m in n]
        ax1.step(n, D, where="post", color=col, label="$k=%d$" % k, lw=1.2)
        inc = np.diff(D)
        assert list(inc) == [2 if (int(m) % (k - 1)) == (k - 2) % (k - 1) else 1 for m in n[:-1]]
        ax2.plot(n[:-1] + {2: -0.24, 3: -0.08, 4: 0.08, 5: 0.24}[k], inc, "o", ms=3.2, color=col, label="$k=%d$" % k)
    for a in (ax1, ax2):
        a.grid(True, lw=0.3, color="#d0d0d0"); a.set_axisbelow(True); a.tick_params(labelsize=7.5); a.set_xlabel("$n$", fontsize=8)
    ax1.set_ylabel("$D_k(2^{kn})$", fontsize=8); ax2.set_ylabel("increment $\\Delta_n$", fontsize=8)
    ax1.legend(fontsize=7, frameon=False, loc="upper left"); ax2.set_yticks([1, 2]); ax2.set_ylim(0.6, 2.6); ax2.legend(fontsize=7, frameon=False, ncol=4, loc="upper center", columnspacing=0.8, handletextpad=0.2)


@fig(12, "degree-ties", "Degree ties and the Fermat mechanism", "1", "ex:tie-census",
     "Figure~\\ref{fig:degree-ties} shows the exact ties for $j\\leq100$ and the two mechanisms behind them.",
     "Left: at $n=3$ the state $x=4^3=64$ has the continuations $256$ (label $1$) and $1156$ (label $16$), both of degree $9$. Right: for each $j\\leq100$ the odd number $t_j=\\tau\\bigl((2^j+1)^2\\bigr)$; a tie occurs at an index $n_j$ exactly when $n_j=((j-1)t_j+3)/(2(t_j-1))$ is an integer with $j\\leq2n_j$. The five ties are $j=4,8,16$ with $t_j=3$ ($2^j+1$ prime: Fermat mechanism, $n_j=3j/4$) and $j=6,24$ with composite $2^j+1$ ($t_j=9,27$). The ties do not decide whether ties are sparse in general.",
     "Theorems 1.34-1.35 and Example 1.36 (census j<=100); exact factorizations", h=2.7)
def f012(fig):
    D = lambda x, k=2: sum(1 for N in divisors(x) if x % (N ** (k - 1)) == 0)
    assert D(256) == 9 and D(1156) == 9 and 256 == 64 * 4 and 1156 == 64 * 17 ** 2 // 16
    ax0 = canvas(fig, rect=(0.0, 0.0, 0.3, 1.0), xlim=(0, 1.9), ylim=(0, 2.7))
    box(ax0, 0.95, 2.1, 1.0, 0.4, "$x=64=4^3$", fc=C["paleblue"], ec=C["blue"])
    box(ax0, 0.5, 0.95, 0.85, 0.7, "$256$\n$D_2=9$", fc=C["palegreen"], ec=C["green"], size=8)
    box(ax0, 1.45, 0.95, 0.85, 0.7, "$1156$\n$D_2=9$", fc=C["paleverm"], ec=C["verm"], size=8)
    arrow(ax0, (0.8, 1.9), (0.55, 1.3), label="$N=1$", loff=(-0.22, 0.05), lsize=7)
    arrow(ax0, (1.1, 1.9), (1.4, 1.3), label="$N=16$", loff=(0.28, 0.05), lsize=7)
    T(ax0, 0.95, 0.3, "$D_2(x)=7$ at $64$;\nties with the successor", size=7)
    ax = fig.add_axes([0.37, 0.17, 0.61, 0.75])
    js = range(1, 101); tj = {}
    for j in js:
        t = 1
        for q, e in factorint(2 ** j + 1).items(): t *= 2 * e + 1
        tj[j] = t
    ties = []
    for j in js:
        num, den = (j - 1) * tj[j] + 3, 2 * (tj[j] - 1)
        if num % den == 0 and j <= 2 * (num // den): ties.append((j, tj[j], num // den))
    assert ties == [(4, 3, 3), (6, 9, 3), (8, 3, 6), (16, 3, 12), (24, 27, 12)]
    ax.semilogy(list(js), [tj[j] for j in js], ".", color=C["grey"], ms=3.5, label="$t_j$ (no tie)")
    for j, t, n in ties:
        ax.semilogy([j], [t], "o", color=C["blue"] if t == 3 else C["verm"], ms=6)
    ax.plot([], [], "o", color=C["blue"], label="tie, $2^j+1$ prime ($t_j=3$)"); ax.plot([], [], "o", color=C["verm"], label="tie, $2^j+1$ composite")
    ax.text(0.98, 0.04, "ties $j\\,(n_j)$: 4 (3), 6 (3), 8 (6), 16 (12), 24 (12)", transform=ax.transAxes, ha="right", fontsize=7)
    ax.set_ylim(2, 1e5)
    ax.set_xlabel("$j$", fontsize=8); ax.set_ylabel("$t_j=\\tau((2^j+1)^2)$", fontsize=8); ax.tick_params(labelsize=7.5)
    ax.grid(True, lw=0.3, color="#d0d0d0"); ax.legend(fontsize=7, frameon=False, loc="upper left")
