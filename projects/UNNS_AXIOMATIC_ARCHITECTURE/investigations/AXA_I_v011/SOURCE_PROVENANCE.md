# AXA-I v011 — Source provenance

Authorship: UNNS Research Collective.

## Frozen inputs (read only, not modified)

- AXA-I v001 to v010 of this repository. In particular v010: T67 (general universal representation), T68 (signed integers), T69 (characteristic-zero local domains; a field is one) are INHERITED, NOT_RERUN as theorems. v009 T60, T65 context for the review's table (CORRECTIONS.md item 5). v008/v007 AXA-T46 (universal group $`G_k`$ of the positive-integer architecture) and the amplification decomposition $`\rho_k(w)=A(w)Q(w)^k`$ of AXA-I v004, used in the setting.
- IAS-I v002 (the positive-integer architecture), INHERITED.

## Provenance of the results

| Result | Origin |
|---|---|
| T74 | review (Finite Nesting Closure Principle); transcendence-degree refinement and part 3 added here |
| T75 | review (decomposition of $`\mathbb Q(t)^\times/k`$, purely transcendental extension, the $`\pi`$ example); re-derived; the invariance under abstract isomorphism and injectivity proof added here |
| T76 | review (atlas of $`\mathbb R`$, $`\mathbb C`$, $`\overline{\mathbb Q}`$); one-step universality over algebraically closed fields, the real multiplier ranges, the ring versus field comparison and the blind-spot statement are new here |
| T77 | review (Liouville construction); re-derived, rigorous constants, general criterion, label list corrected (CORRECTIONS.md item 1) |
| T78 | new here (greedy dyadic product expansion, exact rational schedules) |
| T79 | review (finite words approaching $`e^k`$); single history version new here |
| T80 | new here (class formula and indistinguishability) |

## Classical results used without re-proof

- Unique factorization in polynomial rings over a field (UFD; units are the nonzero constants).
- Liouville's criterion: a real number that, for every $`n`$, has a rational $`p/q`$, $`q>1`$, with $`0<|x-p/q|<q^{-n}`$ (a Liouville number) is transcendental (Liouville, 1844).
- Transcendence of $`e`$ (Hermite).
- AM-GM inequality, the Euler product identity $`\prod(1+1/j^2)=\sinh(\pi)/\pi`$ (remark only).
- CITED, used only in a remark of T78, not in any proof: Nesterenko (1996), *Modular functions and transcendence questions*, Mat. Sb. 187(9), proves that $`\pi`$ and $`e^\pi`$ are algebraically independent over $`\mathbb Q`$ (the bibliographic data were checked against the journal listing during this release; the theorem itself was not re-proved).

No other external source was consulted. No transcendence status is asserted for any product other than those proved in T77 or cited in the T78 remark. In particular nothing is claimed about $`\prod(1+2^{-j})`$, $`\prod(1+2^{-j^2})`$ or the schedules $`N_{m+1}=A_m^c`$, $`c\ge2`$ (AXA-O45); results of Mahler's method may bear on them and were not consulted.

## Novelty

Not assessed. The constructions are elementary and of classical type (Liouville numbers, greedy product expansions); the group computations are standard facts about unique factorization. What is claimed is only the identification of these facts as statements about the nesting architectures and their universal representations. No search of the repository registers was needed for this release beyond the inherited results above; a source-level novelty audit remains open (AXA-O13). Illustrative examples are methodology, not novelty claims.
