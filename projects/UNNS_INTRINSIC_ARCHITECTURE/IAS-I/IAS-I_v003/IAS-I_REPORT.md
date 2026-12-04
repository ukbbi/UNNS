# IAS-I v003 — Relational Definability and Arithmetic Reconstruction

UNNS Research Collective. 29 November 2026.

## Question

[v002] showed that the bare reachability order of $G_k$ has no non-identity automorphism: every integer is determined by its relations. v003 asks the next question, **from structural rigidity to formal expressibility**: which of the determined objects can a first-order formula over the order alone describe?

## Principal results

**1. The coincidence theorem** (T1). In $G_2$ the step with the largest label, $x\to(x+1)^2$, and a step with an intermediate label, $x\to xr_N$ ($1<N<x$), never lead to a common state. This proves the statement recorded as Conjecture C in v002, for all $x$, by an elementary argument.

**2. Arithmetic maps are visible in the bare order** (T2, T3). Each of
$$x\mapsto4x,\qquad x\mapsto(x+1)^2,\qquad x\mapsto2x+1$$
is defined by a first-order formula that speaks only of which states cover which. No integer, multiplication or label appears in the formulas. The condition under which v002 obtained the first map is now removed.

**3. Every integer has a formula** (C9.5). For $G_2$ and each $n$ there is a formula $\varphi_n(x)$, computable from $n$, which holds of $n$ alone. Consequently the order is the prime model of its first-order theory and embeds in exactly one way into every model of that theory (C9.6).

**4. Residues and squares** (C2.1, T4, C4.1). The perfect squares, every residue class modulo every power of 2, each set $\{v_2(x)=j\}$ and the primes in each dyadic class are first-order definable.

**5. The covering relation cannot give multiplication** (T7). In the cover graph, a definable injective function moves each state only a bounded distance, up to finitely many exceptions. Hence multiplication is not definable from covers for any $k\ge2$, and for $k=2$ neither is addition.

**6. A sharp difference inside the family** (T6). For $k\ge3$ every finite neighbourhood occurs again around infinitely many states, and no state at all is definable from the covering relation, although the order is rigid.

## What the results say together

| Level | $G_2$ | $G_k$, $k\ge3$ |
|---|---|---|
| structural identity: no symmetry (v002) | yes | yes |
| every integer definable from covers | **yes** (C9.5) | **no** (T6) |
| some arithmetic maps definable from covers | $4x$, $(x+1)^2$, $2x+1$ (T2, T3) | open |
| multiplication definable from covers | **no** (T7) | **no** (T7) |
| multiplication definable from the order | open | open |

Three notions that coincide in an informal reading are now separated by theorems for these laws: that an object **is determined** by a structure, that it **can be described** by a formula, and that the **operations** among objects can be described. For $G_2$ identity is expressible element by element, while the covering relation provably carries no multiplication. Whatever recovers multiplication, if anything does, must use reachability between states that no bounded number of steps joins. The remaining question is thereby concentrated in the one feature that distinguishes $\prec$ from $\lessdot$: unbounded history.

## Track A — definability

| ID | Research question | Outcome | Reference |
|---|---|---|---|
| D01 | pointwise definability for $G_2$ | **proved** | C9.5, C9.6 |
| D02 | extension to $k\ge3$ | **impossible from covers**; open for the order | T6 |
| D03 | prove or refute Conjecture C | **proved** | T1 |
| D04 | characterisations of $x\mapsto2^kx$ | $k=2$ proved; $k\ge3$ reduced to $C_k$ at states with three or more labels | T2, P9 |
| D05 | uniform definability of prime valuations | $v_2(x)=j$ for each fixed $j$; a uniform formula and odd primes open | T4, C4.1 |
| D06 | recovery of divisibility | divisibility by each $2^j$; the relation open | C4.1 |
| D07 | recovery of multiplication and successor | open for the order; impossible from covers for multiplication; exact equivalences | T7, P8 |
| D08 | interpretability and decidability | prime model; undecidability would follow from D07 | C9.6, P8 |

The target $(\mathbb Z_{>0};\prec)$ equivalent in first-order terms to $(\mathbb Z_{>0};+,\cdot)$ remains a research target. P8 shows that it is reached as soon as any one of multiplication, addition, or successor together with divisibility is defined.

## Track B — controls

Rigidity alone is not special to UNNS. The controls separate what is general from what belongs to the nesting family.

| System | Rigid | Elements definable | Multiplication definable | Source of the behaviour |
|---|---|---|---|---|
| $(\mathbb Z_{>0},<)$, additive successor | yes | all | no | identity through linear position (B1) |
| divisibility order | no: permutations of primes | no prime | no | independent coordinates (B2) |
| finitely many multiplicative rules | no | not the primes the rules omit | no | unused primes can be exchanged (B3) |
| the rule of $G_2$ over $\mathbb Z$, $\mathbb Z[i]$, $\mathbb F_2[t]$ | no | not the moved states | — | units and ring automorphisms (B4) |
| $G_k$, $k\ge3$ | yes | none from covers | not from covers | identity only through unbounded neighbourhoods (B5 = T6) |
| $G_2$ | yes | all, from covers | not from covers; open for the order | coupled prime coordinates, new labels at every prime |

In the table, "—" marks a question not examined. The entries for $G_k$ refer to the stated relation.

**A general principle** (G0). A connected, locally finite, rigid directed graph with one definable vertex has every vertex definable. Nothing in this principle is arithmetical; the additive successor satisfies it as $G_2$ does. What $G_2$ adds is that non-trivial arithmetic maps are definable in the bare order (T2, T3), and that its identity is not given by a linear arrangement.

**The same locality governs both sides.** The argument of T7 applies to any locally finite relational system, the successor included: finite local data can name elements but cannot express an operation that moves them arbitrarily far.

## How the arguments run

| Step | Content | Reference |
|---|---|---|
| A | a common cover of the two steps forces a quadratic equation whose smaller root is at most $N+2$ | T1, steps 0–2 |
| B | the ranges $b\ge s-1$ and the two smallest offsets $j=0,1$ fall to inequalities and parity | T1, steps 3–5 |
| C | for the rest, the common factors of the root give a parametrisation with two linear-looking equations, and every sign of the single free quantity $\nu$ is impossible | T1, steps 6–8 |
| D | "shares a cover with every other cover" then picks $4x$; "shares only with $4x$" picks $(x+1)^2$ | T2 |
| E | $(2x+2)^2=4(x+1)^2$ turns the two maps into $2x+1$ | T3 |
| F | the same three maps read residues two binary digits at a time | T4 |
| G | finite neighbourhoods separate states, and a finite neighbourhood can be written as a formula | G0, C9.5 |
| H | local formulas cannot express a function of unbounded displacement | T7 |

## Relation to established theory

Gaifman's locality theorem, the composition theorem for disjoint unions, J. Robinson's definability of arithmetic from successor and divisibility, pointwise definable and prime models, and the decidability and definable sets of the successor order are classical. The use of locality in T6 and T7 is a standard method. The statements specific to this investigation are T1–T4, C9.5 for $G_2$, T6, T7(ii)–(iii) for the cover graphs, and P9. No priority review has been made.

## Dependencies

T1 is self-contained. T2–T4 add the atom theorem of v001. C9.5 and C9.6 rest on the connectivity and rigidity theorems of v002; T7 and P8 on the addition theorem of v001. These inputs are themselves PENDING.

## Verification

Seventeen finite checks (`run_all.py`) verify the algebraic steps of T1 as polynomial identities, search the original equation of T1 and its reduced form, test the formulas of T2–T4 by evaluating them from covering data alone, and test the constructions used in T6, P9, B3 and B4. A larger search for the statements $C_3$, $C_4$, $C_5$ is recorded in `outputs/TOPLABEL.txt`. The theorems rest on the written proofs. All results are **PENDING** review.
