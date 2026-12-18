from figstyle import *
import math
import textwrap
from fractions import Fraction
import sympy as sp
from f_ch03 import r


@fig(129, "origins-of-mathematical-laws", "Where mathematical laws originate", "17", "sec:17-1",
     "Figure~\\ref{fig:origins-of-mathematical-laws} arranges the established mechanisms around the nesting law.",
     "The six origins of structure of Section~\\ref{sec:17-1} arranged around the nesting law $x\\perp_kN=x(N+1)^k/N^{k-1}$ with its admissibility relation and its carrier. Generative: admissibility, degree and strict growth in the integer realization. Relational: structural uniqueness of the successor. Representational: universal quotients for imposed requirements. Arithmetic: carrier-dependent groups of classes. Recurrence-driven: limits determined by continuation rules. Informational: what observations retain. The lines organize the results by origin; they are not implications, and a property can have a different origin in a different realization.",
     "Section 17.1; chapter references only (organization of results, no data)", h=4.3)
def f129(fig):
    ax = canvas(fig)
    cx, cy = 3.15, 2.15
    box(ax, cx, cy, 1.3, 1.3, "nesting law,\nadmissibility\nand carrier", size=8.4, ec=C["ink"], fc="white", lw=1.5)
    spec = [("generative", "admissibility; degree and strict growth in the integer realization (Ch. 1)", 1.1, 3.65, C["blue"]),
            ("relational", "structural uniqueness of the successor (Ch. 2)", 1.1, 2.15, C["sky"]),
            ("representational", "universal quotients for imposed requirements (Ch. 5--8)", 1.1, 0.65, C["green"]),
            ("arithmetic", "carrier-dependent groups of classes (Ch. 9--11)", 5.2, 3.65, C["orange"]),
            ("recurrence-driven", "limits determined by continuation rules (Ch. 12--14, 16)", 5.2, 2.15, C["verm"]),
            ("informational", "what observations retain (Ch. 15, 16)", 5.2, 0.65, C["purple"])]
    for name, t, x, y, col in spec:
        box(ax, x, y, 2.1, 1.05, name + ":\n" + t, size=8.4, ec=col, lw=1.4)
        sx = cx - 0.65 if x < cx else cx + 0.65
        ex = x + 1.05 if x < cx else x - 1.05
        arrow(ax, (sx, cy + (y - cy) * 0.35), (ex, y), kind="line", color=col, lw=1.1)


@fig(130, "hierarchy-of-necessity", "The hierarchy of mathematical necessity", "17", "sec:17-3",
     "Figure~\\ref{fig:hierarchy-of-necessity} compares four established results by what they are consequences of.",
     "Four established results compared by their inputs and status. Successor: in the positive-integer realization, a consequence of the law together with two stated conditions (following edges and preserving edges). Cancellation: a requirement imposed on a representation; in the positive-integer realization the universal left-cancellative quotient identifies exactly the transformations with equal multipliers. Power-class group: for representations in which the roles of state and label are identified, over a weakly connected integral domain of characteristic $0$, the universal group is $F^\\times/J_R^k$, whose elements have order dividing $k$ exactly when $J_R^k=(F^\\times)^k$ (for the positive integers it is $G_k$). Limit complexity: a consequence of a continuation rule and a marking.",
     "Section 17.3; theorems on the successor, the universal cancellative quotient, the general universal group and the limit field", h=4.3)
def f130(fig):
    ax = canvas(fig)
    xs = [0.8, 2.45, 4.1, 5.6]
    for x, t in zip(xs, ["result", "given inputs", "what follows", "status"]): T(ax, x, 4.05, t, size=8.4, color=C["grey"])
    rows = [("successor", "law; follows edges;\npreserves edges\n(positive integers)", "the successor\nis unique", "consequence", C["green"]),
            ("cancellation", "left cancellation\nrequired of the\nrepresentation", "quotient identifying\nexactly equal\nmultipliers", "requirement imposed", C["orange"]),
            ("power-class group", "weakly connected\ndomain of char. $0$;\nidentified roles of\nstate and label;\nleft cancellation", "$F^\\times/J_R^k$;\nexponent divides $k$\niff $J_R^k=(F^\\times)^k$;\n$G_k$ for $\\mathbb{Z}_{>0}$", "consequence of the carrier", C["green"]),
            ("limit complexity", "continuation rule;\nmarking", "transcendence set\nby rule and marking", "consequence of the rule", C["purple"])]
    ys = [3.55, 2.8, 1.55, 0.4]
    for y, (a, b, c, st, col) in zip(ys, rows):
        hh = 1.6 if y == 1.5 else 0.7
        box(ax, xs[0], y, 1.3, hh, a, size=8.4, ec=C["ink"]); box(ax, xs[1], y, 1.5, hh, b, size=8.4, ec=C["grey"]); box(ax, xs[2], y, 1.6, hh, c, size=8.4, ec=col, lw=1.3)
        T(ax, xs[3], y, "\n".join(textwrap.wrap(st, 12)), size=8.4, color=col)
        arrow(ax, (xs[0] + 0.7, y), (xs[1] - 0.77, y), color=C["ink"], head=5, lw=0.8); arrow(ax, (xs[1] + 0.78, y), (xs[2] - 0.82, y), color=C["ink"], head=5, lw=0.8)


@fig(131, "retained-and-forgotten", "What is retained and what is forgotten", "17", "sec:17-7",
     "Figure~\\ref{fig:retained-and-forgotten} follows three paths along which information is forgotten or recovered.",
     "Three information paths. A: an ordered word determines its partial transformation (least source, multiplier) and hence its multiplier, which forgets the domain and the order of the labels. B: the universal one-sorted monoid, its abelianization and, in the positive-integer realization, the further left-cancellative quotient $G_k$. C: for a synchronized dyadic schedule, a labelled raw trajectory with a specified marking has two parallel outputs, the active schedule with its normalized limit (when the product converges), and the synchronized exponent trace $(s_m)$. The trace gives one degree's class $s_m\\bmod k$; an unbounded family of degree traces recovers $(s_m)$ and the schedule $(a_m)$ of the synchronized dyadic schedule; the statement is not made for arbitrary marked schedules. No arrow leaves the normalized limit: the scalar limit does not determine the trace (the schedules with exponents $1,2,4,8,\\dots$ and $2,1,4,8,\\dots$ have the same product limit $2$ and different traces at degree $3$). By convention, in the restricted label-one model the marking is determined by the labelled trajectory; in the unrestricted model it is not.",
     "Sections 17.7 and 15; theorems on history classes, finite blindness and complete families; exact schedule counterexample asserted in the script", h=6.4)
def f131(fig):
    # the counterexample: same product limit, different degree-3 trace
    # counterexample: active exponents (1,2,4,8,...) and (2,1,4,8,...); factors 1+2^(-a_j)
    a1 = [2 ** j for j in range(0, 12)]; a2 = [2, 1] + [2 ** j for j in range(2, 12)]
    s1 = [sum(a1[:m + 1]) for m in range(len(a1))]; s2 = [sum(a2[:m + 1]) for m in range(len(a2))]
    assert s1[0] % 3 != s2[0] % 3 and s1[1] == s2[1] and s1[2:] == s2[2:]
    Q1 = Q2 = Fraction(1)
    for e in a1: Q1 *= 1 + Fraction(1, 2 ** e)
    for e in a2: Q2 *= 1 + Fraction(1, 2 ** e)
    assert Q1 == Q2 == 2 * (1 - Fraction(1, 2 ** (2 ** 12)))      # exact partial product; limit 2
    ax = canvas(fig, ylim=(-0.65, 5.75))
    # A
    T(ax, 0.1, 5.35, "A", size=10, ha="left", color=C["blue"]); T(ax, 0.1, 4.5, "B", size=10, ha="left", color=C["green"]); T(ax, 0.1, 3.7, "C", size=10, ha="left", color=C["purple"])
    A = [(1.15, 1.5, "ordered word"), (3.2, 2.0, "partial transformation\n(least source, multiplier)"), (5.4, 1.4, "multiplier")]
    for x, w, t in A: box(ax, x, 5.3, w, 0.6, t, size=8.4, ec=C["blue"])
    arrow(ax, (1.9, 5.3), (2.2, 5.3), color=C["blue"]); arrow(ax, (4.2, 5.3), (4.7, 5.3), color=C["blue"])
    B = [(1.25, 1.8, "universal one-sorted\nmonoid"), (3.4, 1.5, "abelianization"), (5.35, 1.5, "$G_k$\n(positive integers)")]
    for x, w, t in B: box(ax, x, 4.5, w, 0.6, t, size=8.4, ec=C["green"])
    arrow(ax, (2.15, 4.5), (2.65, 4.5), color=C["green"]); arrow(ax, (4.15, 4.5), (4.6, 4.5), color=C["green"])
    # C
    box(ax, 1.05, 2.35, 1.7, 1.0, "labelled raw\ntrajectory with a\nspecified marking", size=8.4, ec=C["purple"], lw=1.3)
    box(ax, 3.2, 3.35, 1.6, 0.5, "active schedule", size=8.4, ec=C["purple"]); box(ax, 5.35, 3.35, 1.5, 0.6, "normalized limit\n(when convergent)", size=8.4, ec=C["purple"])
    box(ax, 3.2, 2.1, 1.7, 0.85, "synchronized dyadic\nschedule: exponent\ntrace $(s_m)$", size=8.4, ec=C["purple"])
    box(ax, 5.35, 2.65, 1.5, 0.5, "one degree:\n$s_m\\bmod k$", size=8.4, ec=C["purple"]); box(ax, 5.35, 1.75, 1.5, 0.6, "unbounded family\nof degree traces", size=8.4, ec=C["purple"])
    box(ax, 5.35, 0.8, 1.5, 0.6, "recovery of $(s_m)$\nand $(a_m)$", size=8.4, ec=C["green"], fc=C["palegreen"])
    arrow(ax, (1.9, 2.7), (2.4, 3.3), color=C["purple"]); arrow(ax, (1.9, 2.2), (2.4, 2.15), color=C["purple"])
    arrow(ax, (4.0, 3.35), (4.6, 3.35), color=C["purple"])
    arrow(ax, (4.0, 2.2), (4.6, 2.6), color=C["purple"]); arrow(ax, (4.0, 2.0), (4.6, 1.8), color=C["purple"])
    arrow(ax, (5.35, 1.45), (5.35, 1.12), color=C["green"])
    T(ax, 3.15, -0.15, "arrows: proved determination; no arrow leaves the normalized limit\n(it does not determine the trace). Convention: in the restricted label-one model\nthe labelled trajectory determines the marking; in the unrestricted model it does not.", size=8.4, color=C["grey"])


@fig(132, "integrated-architecture", "The integrated axiomatic architecture", "17", "sec:17-10",
     "Figure~\\ref{fig:integrated-architecture} summarizes the architecture established in the monograph.",
     "The established architecture. Top: the UNNS Substrate, its nesting law and admissibility, with the carrier as an ingredient. Middle: four branches of established results with their chapters. Bottom: what is retained and recovered, with the normalized limit and the degree observations as parallel outputs of a history. The lines show the organization of the investigation; they are not deductions. At the bottom, separately and without lines to the rest: the two directions of further development, intrinsic continuation and intrinsic normalization.",
     "Section 17.10; chapter references only (organization of results, no data)", h=5.9)
def f132(fig):
    ax = canvas(fig, ylim=(-0.6, 5.3))
    box(ax, 3.15, 4.8, 5.9, 0.85, "UNNS Substrate: nesting law and admissibility\ncarrier as an ingredient: integers, Gaussian, dyadic, local and general domains", size=8.4, ec=C["ink"], lw=1.6, fc=C["paleblue"])
    br = [(0.85, "generative and\nrelational\ndetermination\n(Ch. 1--2)", C["blue"]), (2.4, "universal\nrepresentations\nof required\nproperties\n(Ch. 3--8)", C["green"]), (3.95, "carrier-dependent\nstructure\n(Ch. 9--12)", C["orange"]), (5.5, "continuation\nand limits\n(Ch. 12--14, 16)", C["verm"])]
    for x, t, col in br:
        box(ax, x, 3.1, 1.4, 1.5, t, size=8.4, ec=col, lw=1.4)
        arrow(ax, (3.15 + (x - 3.15) * 0.45, 4.37), (x, 3.85), kind="line", color=col, lw=1.1)
    box(ax, 3.15, 1.45, 5.9, 1.2, "", size=8.4, ec=C["purple"], lw=1.4)
    T(ax, 3.15, 1.85, "information retained and recovered (Ch. 15, 16): outputs of one history", size=8.4, color=C["purple"])
    box(ax, 1.65, 1.2, 2.5, 0.55, "normalized limit", size=8.4, ec=C["purple"]); box(ax, 4.65, 1.2, 2.5, 0.55, "degree observations\nand traces", size=8.4, ec=C["purple"])
    for x, t, col in br: arrow(ax, (x, 2.35), (x, 2.05), kind="line", color=col, lw=1.1)
    box(ax, 1.6, 0.3, 2.9, 0.55, "further development:\nintrinsic continuation", size=8.4, ec=C["grey"], ls="--"); box(ax, 4.7, 0.3, 2.9, 0.55, "further development:\nintrinsic normalization", size=8.4, ec=C["grey"], ls="--")
    T(ax, 3.15, -0.3, "Solid lines organize the results by kind; they are not deductions. Dashed boxes: further development.", size=8.4, color=C["grey"])
