# AXA-I v012 — Source provenance

Authorship: UNNS Research Collective.

## Frozen inputs (read only, not modified)

- AXA-I v001 to v011 of this repository. In particular v011: T74 to T80 (T77(1) realization of every dyadic schedule by an admissible history, T78 greedy dyadic product expansion and exact schedules, T80 class formula $`[x_m]=(s_m\bmod k)e_2`$) are INHERITED, NOT_RERUN as theorems. v010 T67 to T69, AXA-T46 (universal group $`G_k`$), v008 T59 and v009 T60 (Gaussian comparison, CORRECTIONS.md item 1) are inherited as stated there.
- IAS-I v002 (the positive-integer architecture), INHERITED.

## Provenance of the results

| Result | Origin |
|---|---|
| Lemma 0 | tail inequality of v011 T77, re-proved for eventually strictly increasing schedules here |
| T81 | both reviews (restricted-denominator criterion via Ridout's theorem); re-derived; sharpness remark and the relaxed hypothesis new here |
| T82 | review A (growth coordinate and approximation exponent); corollaries (b), (c) new here |
| T83 | both reviews (constant-ratio transition); the exact dichotomy for variable $`c_m`$ and the rational formula for eventually-$`1`$ rules new here |
| T84 | review B (consecutive dyadic amplification via the modular $`j`$-invariant); extension to all $`b\ge2`$ and the coefficientwise check new here |
| T85 | both reviews (divisibility preparation); one-pass proof with explicit exponents here |
| T86 | both reviews (arbitrary schedule embedding, normalized state $`P_mA_mQ_m^k`$) |
| T87 | review B (two-degree reconstruction); scope statement new here |
| T88 | both reviews (finite-degree indistinguishability); explicit construction for a family and its verification new here |
| T89 | both reviews (complete-degree recovery); least separating degree table new here |

## Classical results used without re-proof

- **Ridout (1957)**, D. Ridout, *Rational approximations to algebraic numbers*, Mathematika 4 (1957), 125–131: for a real algebraic number $`\alpha`$, a finite set $`S`$ of primes and $`\varepsilon>0`$, only finitely many rationals $`p/q`$ with $`q`$ composed of primes of $`S`$ satisfy $`\lvert\alpha-p/q\rvert<q^{-1-\varepsilon}`$. Bibliographic data and the statement in this form were checked against independent sources during this release; the theorem was not re-proved.
- **Barré-Sirieix, Diaz, Gramain, Philibert (1996)**, *Une preuve de la conjecture de Mahler–Manin*, Invent. Math. 124 (1996), 1–9: for complex $`q`$ with $`0<\lvert q\rvert<1`$, at least one of $`q`$ and $`J(q)`$ is transcendental. Bibliographic data and the statement were checked against independent surveys; not re-proved.
- The classical modular identity $`j(\tau)=(t+256)^3/t^2`$, $`t=(\eta(\tau)/\eta(2\tau))^{24}`$, the product formula $`\eta(\tau)=q^{1/24}\prod(1-q^n)`$ and $`\eta(2\tau)/\eta(\tau)=q^{1/24}\prod(1+q^n)`$; $`j=q^{-1}+744+196884q+\cdots`$.
- Liouville's criterion and the transcendence of $`e`$ (as in v011).
- CITED, used only in the examples after T86 (not in any proof): the Euler product $`\prod(1+1/j^2)=\sinh(\pi)/\pi`$ and Nesterenko (1996), Mat. Sb. 187(9), algebraic independence of $`\pi`$ and $`e^\pi`$ (bibliographic data as in v011).
- Elementary: unique factorization in $`\mathbb Z`$; convexity of $`e^u`$.

No other external source was consulted. No transcendence status is asserted for any product other than those proved in T81, T83, T84 or cited in the T86 examples. In particular nothing is claimed about $`\prod(1+2^{-j^2})`$, $`\prod(1+2^{-(dj+e)})`$ with $`e\ne0`$, or any other schedule not covered by T81, T83 or T84 (AXA-O45).

## Material referred to but not supplied

One review refers to a group-completion theorem for AXA-O41 ("the invertibility-preservation proof supplied after v010", "general universal image group theorem") that was not part of the material supplied for this release; it is not registered (CORRECTIONS.md item 9).

## Novelty

Not assessed. The criteria used are classical (Liouville, Ridout, Mahler–Manin); the constructions are elementary. What is claimed is only the identification of these facts as statements about continuation rules of nesting histories, the exact dichotomy of T83, and the scope statements of T87, T88, T89. A source-level novelty audit remains open (AXA-O13). Illustrative examples are methodology, not novelty claims.
