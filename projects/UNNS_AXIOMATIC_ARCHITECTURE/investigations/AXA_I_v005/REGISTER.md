# AXA-I v005 — Theorem and evidence register

**Axiomatic abstraction, stability and structural decomposition**

Authorship: UNNS Research Collective. Numbering continues from v004 (AXA-T25 to AXA-T29, AXA-O19 to AXA-O24). v001 to v004 are frozen and unchanged; qualifications of v004 are in CORRECTIONS.md.

## Governing question

Which distinctions of a generative architecture must be preserved, identified or discarded for a mathematical axiom to hold, and how does recurrence (the nesting degree $`k`$) affect those distinctions?

v005 gives two answers for the positive-integer family of degree $`k\ge2`$.

1. **Abstraction (T36 to T38).** The partial action of routes on states is not cancellative on either side, so cancellation is not a property of the generative layer. It appears exactly after the identification "same multiplier", and this identification is forced: it is the universal left-, right- and two-sided cancellative quotient.
2. **Stability (T30 to T35).** For each word length the set of words whose multiplier is integral at *every* degree is finite, a uniform degree threshold exists beyond which integrality is automatically stable, and the stable triples can be classified completely and decomposed by degree.

## Conventions and status flags

Degree-$`k`$ nesting, $`k\ge2`$: $`x\perp_kN=x\,r_N`$, $`r_N=(N+1)^k/N^{k-1}`$, admissible iff $`N^{k-1}\mid x`$. A route is a word $`w=(N_1,\dots,N_\ell)`$ applied left to right. Notation of v004: $`\rho_k(w)=\prod r_{N_i}`$; $`D_w`$ the least positive state at which $`w`$ is admissible (the domain is exactly the set of multiples of $`D_w`$, v004 T28); $`F_w:x\mapsto\rho_k(w)\,x`$ the partial map of $`w`$; $`\mathsf A_k=\{F_w\}`$ with composition of partial maps. Write $`H\cdot F`$ for "apply $`F`$ first, then $`H`$", so $`F_{uv}=F_v\cdot F_u`$ for the concatenation $`uv`$.

Content and ratio: $`A(w)=\prod N_i`$, $`Q(w)=\prod(1+1/N_i)=b/d`$ in lowest terms, so $`\rho_k=A\,Q^k`$. $`\rho_k\in\mathbb Z`$ iff $`d^k\mid A`$ (v004 T29), hence the set of degrees with integral multiplier is $`\{k:\ k\le k_{\max}(w)\}`$ with $`k_{\max}=\min_{p\mid d}\lfloor v_p(A)/v_p(d)\rfloor`$ if $`d>1`$ (**fragile** word) and all $`k`$ if $`d=1`$ (**stable** word). $`\rho_k`$ depends on the multiset of labels only. The degree-1 value of $`\rho_1=A\,Q`$ is an arithmetic extension of the formula, not a structural property of the $`k\ge2`$ graph (CORRECTIONS.md).

Status flags: **PROVED** (proof given here, with finite checks as evidence), **INHERITED** (from frozen releases, not re-audited), **NOT_RERUN**, **FINITE_CHECK** (computation over a stated range), **COMPUTED_EXACT** (exact enumeration by two independent programs), **OPEN**. Provenance classes: INHERITED, DIRECT COROLLARY, ALTERNATIVE PROOF, NEW REFINEMENT, NEW CANDIDATE RESULT, OPEN.

Inherited, not re-audited: IAS-I v001 T3 and T5 (SOURCE_PROVENANCE.md). No theorem below depends on them. Illustrative examples are methodology, not novelty claims; identifiers are provisional (AXA-O13).

| ID | Result | Status | Provenance |
|---|---|---|---|
| AXA-T36 | $`\mathsf A_k`$ is a monoid with explicit composition law; left and right cancellation both fail for every $`k\ge2`$ | PROVED | NEW REFINEMENT of v003 T17/T23 |
| AXA-T37 | The map $`F_w\mapsto\rho_k(w)`$ is the universal left-, right- and two-sided cancellative quotient | PROVED | NEW CANDIDATE RESULT |
| AXA-T38 | Equal multipliers $`\iff`$ a single prefix label equalizes $`\iff`$ a single suffix label equalizes | PROVED | DIRECT COROLLARY of T37 |
| AXA-T30 | Uniform degree thresholds $`K_\ell`$ for integrality | PROVED | NEW CANDIDATE RESULT (two proofs) |
| AXA-T31 | Finite stable population per length | PROVED | DIRECT COROLLARY of T30 |
| AXA-T32 | Permanent stabilization for $`k>K_\ell`$ | PROVED | DIRECT COROLLARY of T30 |
| AXA-T33 | The twelve stable triples | PROVED; COMPUTED_EXACT | NEW REFINEMENT of v004 data |
| AXA-T34 | Stabilization of the internal decomposition of stable triples (2, 4, 5) | PROVED from T33 and v004 T26 | NEW REFINEMENT |
| AXA-T35 | Lower bound $`T_\ell\ge\ell`$; $`5\le T_3\le23`$ | PROVED; FINITE_CHECK for $`T_3\ge5`$ | NEW REFINEMENT |
| AXA-O25 to O27, T_3 | open problems | OPEN | |

---

## Primary block: abstraction

### AXA-T36 — The partial-action monoid and the failure of cancellation

**Statement.**

1. Every $`F_w`$ is determined by the pair $`(D_w,\rho_w)`$, and
```math
(D_2,\rho_2)\cdot(D_1,\rho_1)=\Bigl(\operatorname{lcm}\bigl(D_1,\ \operatorname{den}(\rho_1/D_2)\bigr),\ \rho_2\rho_1\Bigr).
```
   So $`\mathsf A_k`$ is a monoid (identity $`(1,1)`$, the empty route), and $`\rho:\mathsf A_k\to\mathbb Q_{>0}^\times`$ is a monoid homomorphism onto the multiplier monoid $`\mathsf M_k`$.
2. For every $`k\ge2`$ the words $`u=(1,2)`$ and $`v=(2,1)`$ satisfy $`\rho_k(u)=\rho_k(v)=2\cdot3^k`$, $`D_u=1`$, $`D_v=2^{k-1}`$, so $`F_u\ne F_v`$, and
```math
F_u\cdot F_{(1)}=F_v\cdot F_{(1)}\quad(\text{common domain: all states}),\qquad F_{(4)}\cdot F_u=F_{(4)}\cdot F_v\quad(\text{common domain: multiples of }2^{2k-3}).
```
   Hence $`\mathsf A_k`$ is neither right cancellative (prepend label $`1`$) nor left cancellative (append label $`4`$).

**Proof.** (1) $`F_w`$ is defined at $`x`$ iff $`D_w\mid x`$ and then equals $`\rho x`$ (v004 T28). Compose: $`x`$ is admissible for "$`F_1`$ then $`F_2`$" iff $`D_1\mid x`$ and $`D_2\mid\rho_1x`$. The second condition is $`(\rho_1/D_2)\,x\in\mathbb Z`$, i.e. $`\operatorname{den}(\rho_1/D_2)\mid x`$. Both conditions together are $`\operatorname{lcm}(D_1,\operatorname{den}(\rho_1/D_2))\mid x`$.

(2) $`r_1=2^k`$, $`r_2=3^k/2^{k-1}`$: $`\rho(u)=\rho(v)=2\cdot3^k`$. $`D_u=1`$ since label 1 is always admissible and $`2^{k-1}\mid2^k x`$. $`D_v=2^{k-1}`$ (first label $`2`$). Prepend $`1`$: $`2^kx`$ is a multiple of $`2^{k-1}`$, so $`(1)v`$ is admissible everywhere, and $`(1)u`$ too: both have key $`(1,\,2^{k}\cdot2\cdot3^k)`$. Append $`4`$: for $`u`$ the domain is $`\operatorname{lcm}(1,\operatorname{den}(2\cdot3^k/4^{k-1}))=2^{2k-3}`$; for $`v`$ it is $`\operatorname{lcm}(2^{k-1},2^{2k-3})=2^{2k-3}`$ since $`2k-3\ge k-1`$. Equal domains and equal multipliers. ∎

**Remark (convention).** With the opposite composition order the two failures swap sides; both fail in either convention.

**Evidence.** Composition law against direct concatenation, 6,000 random word pairs ($`k=2..5`$), 0 mismatches; domain is exactly the multiples of $`D`$ (extensional test); cancellation witnesses for $`k=2,\dots,12`$ (results/cancellation_failures.csv). Independent verifier V1, V2.

### AXA-T37 — The universal cancellative quotient

**Statement.** Let $`\pi=\rho:\mathsf A_k\to\mathsf M_k`$. (a) $`\mathsf M_k`$ is a submonoid of the torsion-free abelian group $`\mathbb Q_{>0}^\times`$, hence left, right and two-sided cancellative. (b) If $`\rho(F_u)=\rho(F_v)`$ then there are labels $`N`$ and $`N'`$ with $`F_u\cdot F_{(N)}=F_v\cdot F_{(N)}`$ and $`F_{(N')}\cdot F_u=F_{(N')}\cdot F_v`$. (c) Consequently every monoid homomorphism $`\varphi:\mathsf A_k\to G`$ into a left cancellative, or right cancellative, monoid $`G`$ factors uniquely through $`\pi`$: $`\mathsf M_k`$ is the universal left-, right- and two-sided cancellative quotient of $`\mathsf A_k`$, and the kernel congruence is "equal multiplier".

**Proof.** (a) Clear. (b) Put $`L=\operatorname{lcm}(D_u,D_v)`$ and $`\rho=\rho(u)=\rho(v)`$. If $`L=1`$ then $`F_u=F_v`$ and any label works. Otherwise:

*Prefix.* Take $`N=L-1\ge1`$. Its domain is the multiples of $`N^{k-1}`$ and its outputs are $`x\,L^k/N^{k-1}`$, multiples of $`L^k`$ (as $`\gcd(N,L)=1`$ and $`N^{k-1}\mid x`$), hence multiples of $`L`$, hence of $`D_u`$ and $`D_v`$. So both composites are defined exactly on the multiples of $`N^{k-1}`$ and send $`x`$ to $`\rho\,r_N\,x`$.

*Suffix.* $`\rho D_u`$ and $`\rho D_v`$ are integers (they are values of $`F_u,F_v`$ at states), so $`\operatorname{den}\rho\mid\gcd(D_u,D_v)\mid L`$ and $`N'=\rho L`$ is a positive integer. $`F_{(N')}`$ applied after $`F_u`$ is defined iff $`D_u\mid x`$ and $`N'^{\,k-1}\mid\rho x=N'x/L`$. The second condition says $`x=L\,N'^{\,k-2}m`$, which already implies $`L\mid x`$, hence $`D_u\mid x`$ and $`D_v\mid x`$. So both composites are defined exactly on the multiples of $`L\,N'^{\,k-2}`$, with the same value.

(c) Let $`\pi(F_u)=\pi(F_v)`$ and take $`N`$ as in (b). Then $`\varphi(F_u)\varphi(F_N)=\varphi(F_v)\varphi(F_N)`$, and right cancellation in $`G`$ gives $`\varphi(F_u)=\varphi(F_v)`$; likewise with $`N'`$ and left cancellation. So $`\ker\pi\subseteq\ker\varphi`$ and $`\varphi`$ factors through $`\pi`$ (surjective). ∎

**Reading.** Cancellation, as an axiom, does not hold of the generative layer (T36) but it is exactly what survives when routes are identified by multiplier. Nothing weaker and nothing stronger is forced. The identification discards the domain $`D_w`$ (the "admissibility memory") and, further, the route and its length (v003 T23, v004 T29).

**Evidence.** 3,762 equal-multiplier pairs ($`k=2,3,4`$; permutations and content collisions such as $`(1,63)/(3,3,7)`$ and $`(4,450)/(32,81)`$ at $`k=2`$), 2,317 of which have different maps; the prefix and suffix labels of the proof equalize all 2,317, 0 failures (results/equalization_examples.csv). Control: 2,920 unequal-multiplier pairs, none equalized by any context of length $`\le2`$ over labels $`\le9`$. Verifier V3a, V3b.

### AXA-T38 — Equalization criterion

**Statement.** For routes $`u,v`$ in degree $`k`$ the following are equivalent: (i) $`\rho_k(u)=\rho_k(v)`$; (ii) $`F_u\cdot F_H=F_v\cdot F_H`$ for some route $`H`$; (iii) $`F_J\cdot F_u=F_J\cdot F_v`$ for some route $`J`$. Moreover one label suffices: $`H=(L-1)`$, $`J=(\rho L)`$ with $`L=\operatorname{lcm}(D_u,D_v)`$ whenever $`L>1`$.

**Proof.** (i) ⇒ (ii),(iii) by T37(b). (ii) ⇒ (i): the composite has a nonempty domain on which both sides multiply by $`\rho(H)\rho(u)`$ and $`\rho(H)\rho(v)`$; cancel in $`\mathbb Q^\times_{>0}`$. (iii) ⇒ (i) likewise. ∎ (Direct corollary of T36 and T37.)

---

## Secondary block: stability

### AXA-T30 — Uniform degree thresholds

**Statement.** Let $`w`$ have length $`\ell\ge1`$. Put
```math
C_\ell=\prod_{j=0}^{\ell-1}\bigl(2^\ell-2^j\bigr)^{2^{\ell-1-j}},\qquad
K^{A}_\ell=\ell\,2^\ell-1,\qquad K^{B}_\ell=2^\ell-1+\lfloor\log_2C_\ell\rfloor,\qquad K_\ell=\min(K^A_\ell,K^B_\ell).
```
If $`w`$ is fragile then $`k_{\max}(w)\le K_\ell`$. Equivalently, for $`k>K_\ell`$ no fragile word of length $`\ell`$ has integral multiplier at degree $`k`$. If $`w`$ is stable then $`A(w)\le C_\ell`$.

| $`\ell`$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $`K^A_\ell`$ | 1 | 7 | 23 | 63 | 159 | 383 | 895 | 2047 |
| $`K^B_\ell`$ | 1 | 7 | 25 | 71 | 181 | 436 | 1010 | 2288 |
| $`K_\ell`$ | 1 | 7 | 23 | 63 | 159 | 383 | 895 | 2047 |

(results/bounds.csv; $`\lfloor\log_2C_\ell\rfloor`$ computed as the bit length minus one of the exact integer.)

**Proof.** Sort $`N_1\le\dots\le N_\ell`$. Let $`d`$ be the denominator of $`Q`$ (fragile: $`d\ge2`$).

*Proof A (through $`B_j=\prod_{i\le j}(N_i+1)`$).* Put $`B_0=1`$, $`m=\ell-j+1`$ and let $`T_j=\prod_{i\ge j}(1+1/N_i)`$. Then $`T_j=Q\,A_{j-1}/B_{j-1}=bA_{j-1}/(dB_{j-1})>1`$, so $`T_j-1\ge1/(dB_{j-1})`$. Also $`T_j\le(1+1/N_j)^m`$ and $`(1+t)^m-1\le(2^m-1)t`$ for $`0\le t\le1`$. Therefore $`N_j\le(2^m-1)\,d\,B_{j-1}`$, whence $`B_j\le2^m d\,B_{j-1}^2`$. Solving the recursion, $`B_\ell\le2^{(\ell-1)2^\ell+1}d^{\,2^\ell-1}\le d^{\,\ell2^\ell}`$ (use $`d\ge2`$). Since $`d^k\mid A<B_\ell`$ for $`k\le k_{\max}`$, $`k<\ell2^\ell`$.

*Proof B (through $`A_j=\prod_{i\le j}N_i`$).* Let $`R=\prod_{i\le j}(1+1/N_i)=B_j/A_j\le2^j`$ and $`T=\prod_{i>j}(1+1/N_i)`$. Then $`Q-R=(bA_j-dB_j)/(dA_j)>0`$, so $`Q-R\ge1/(dA_j)`$. Also $`Q-R=R(T-1)\le2^j\,(2^{\ell-j}-1)/N_{j+1}`$. Hence $`N_{j+1}\le(2^\ell-2^j)\,d\,A_j`$ and $`A_{j+1}\le(2^\ell-2^j)\,d\,A_j^2`$. Solving, $`A\le C_\ell\,d^{\,2^\ell-1}`$. For a stable word ($`d=1`$) this is $`A\le C_\ell`$. For a fragile word, $`d^k\le A`$ gives $`d^{\,k-2^\ell+1}\le C_\ell`$, so $`k\le2^\ell-1+\log_2C_\ell`$. ∎

**Remark.** The bounds are far from sharp: $`T_2=3`$ against $`K_2=7`$ and $`5\le T_3\le23`$ (T35). The point of T30 is existence and explicitness of a uniform threshold, not its value.

**Evidence.** Both tables recomputed in integer arithmetic by two programs; the prefix inequalities of both proofs checked on 8,510 words (generator) and 6,000 random words (verifier), 0 violations; $`k_{\max}\le K_\ell`$ on all tested fragile words; the threshold law checked at 4,860 (word, degree) pairs, 0 mismatches. Verifier V4a to V4d.

### AXA-T31 — The stable population is finite

**Statement.** For every $`\ell`$ the set $`S_\ell`$ of stable words of length $`\ell`$ (as multisets) is finite, with $`A(w)\le C_\ell`$ and every label $`\le C_\ell`$. 

**Proof.** The stable case of Proof B. ∎

**Data (COMPUTED_EXACT, two programs).** $`|S_\ell|=1,3,12,83,1323`$ for $`\ell=1..5`$; largest labels $`1,3,15,255,65535`$, attained by $`(1)`$, $`(1,3)`$, $`(2,4,15)`$, $`(2,4,16,255)`$ and $`(2,4,16,256,65535)`$. Table: results/stable_populations.csv.

### AXA-T32 — Permanent stabilization

**Statement.** For $`k>K_\ell`$ the set $`\mathcal P_{k,\ell}`$ of length-$`\ell`$ words with integral multiplier at degree $`k`$ equals $`S_\ell`$, and is constant in $`k`$. (For $`\ell=2`$ the theorem guarantees $`k\ge8`$; the actual stabilization degree is $`k\ge4`$ by v004 T26. The theorem is a uniform guarantee, not the sharp value.)

**Proof.** Words integral at degree $`k`$ are those with $`k\le k_{\max}`$; by T30 a fragile word has $`k_{\max}\le K_\ell`$. ∎

### AXA-T33 — The twelve stable triples

**Statement.** Up to permutation there are exactly twelve stable triples. Grouped by $`q=\prod(1+1/N)`$:

| $`q`$ | triples |
|---:|---|
| 8 | $`(1,1,1)`$ |
| 6 | $`(1,1,2)`$ |
| 5 | $`(1,1,4)`$ |
| 4 | $`(1,2,3)`$ |
| 3 | $`(1,3,8)`$, $`(1,4,5)`$, $`(2,2,3)`$ |
| 2 | $`(2,4,15)`$, $`(2,5,9)`$, $`(2,6,7)`$, $`(3,3,8)`$, $`(3,4,5)`$ |

**Proof.** Let $`a\le b\le c`$ with $`q`$ an integer, $`q\ge2`$. From $`(1+1/a)^3\ge q\ge2`$ we get $`a\le3`$. Write $`P=(1+1/a)(1+1/b)`$; then $`q>P`$ and $`q\le P(1+1/b)`$. Case $`a=1`$: $`q\ge3`$ since $`q>2`$, so $`2(1+1/b)^2\ge3`$, $`b\le4`$. Case $`a=2`$: $`\tfrac32(1+1/b)^2\ge2`$, $`b\le6`$. Case $`a=3`$: $`\tfrac43(1+1/b)^2\ge2`$, $`b\le4`$, and $`b\ge a`$. This leaves $`4+5+2=11`$ initial pairs $`(a,b)`$. For each pair and each integer $`q`$ with $`P<q\le P(1+1/b)`$ the last label is forced: $`c=P/(q-P)`$; keep it if it is an integer $`\ge b`$. The finite list is the table. ∎

**Evidence.** Eleven-pair derivation (results/stable_triples.csv), independent recursive enumeration, and a brute-force scan of all triples with labels $`<400`$ (generator) and $`<150`$ (verifier) all give the same twelve. Verifier V5c to V5e.

### AXA-T34 — Stabilization of the internal decomposition

**Statement.** Call a word *indecomposable at degree $`k`$* if no proper subword (subset of positions, length $`\ge1`$) has an integral multiplier at degree $`k`$. Among the twelve stable triples the indecomposable ones are:

| degree $`k`$ | count | triples |
|---:|---:|---|
| 2 | 2 | $`(2,4,15)`$, $`(2,6,7)`$ |
| 3 | 4 | the above and $`(2,5,9)`$, $`(3,4,5)`$ |
| $`k\ge4`$ | 5 | all four and $`(3,3,8)`$ |

**Proof.** At degree $`k\ge2`$ a singleton is integral iff its label is 1, so the six triples containing a $`1`$, namely $`(1,1,1),(1,1,2),(1,1,4),(1,2,3),(1,3,8),(1,4,5)`$, are never indecomposable. $`(2,2,3)`$ contains the persistent pair $`(2,3)`$. The remaining five triples have the pairs $`(2,4),(2,15),(4,15)`$; $`(2,6),(2,7),(6,7)`$; $`(2,5),(2,9),(5,9)`$; $`(3,4),(3,5),(4,5)`$; $`(3,3),(3,8)`$. By v004 T26 the integral pairs are the four Vieta chains at $`k=2`$, the five pairs $`(1,1),(1,2),(2,3),(3,8),(8,27)`$ at $`k=3`$ and the three pairs $`(1,1),(1,2),(2,3)`$ at $`k\ge4`$. Among the pairs above, exactly $`(2,9),(5,9),(4,5)`$ are integral at $`k=2`$ and none at $`k\ge3`$, and $`(3,8)`$ is integral at $`k=2,3`$ and not at $`k\ge4`$; no other pair listed is integral at any degree $`\ge2`$. So $`(2,5,9)`$ and $`(3,4,5)`$ become indecomposable at $`k=3`$ and $`(3,3,8)`$ at $`k=4`$. ∎

**Evidence.** All position subsets of all twelve triples for $`k=2..12`$ (results/triple_subwords.csv); verifier V6a, V6b.

**Reading.** Persistent generation is not only a statement about pairs. At $`k\ge4`$ five of the twelve stable triples are irreducible three-label generators, and the other seven contain a label $`1`$ or the pair $`(2,3)`$.

### AXA-T35 — Lower bounds for thresholds

**Statement.** Let $`T_\ell=\max\{k_{\max}(w):\ w\ \text{fragile},\ |w|=\ell\}`$ (finite by T30). Then $`T_\ell\ge\ell`$, witnessed by $`w_\ell=(1,\dots,1,2^\ell)`$, and $`T_1=1`$, $`T_2=3`$, $`5\le T_3\le23`$.

**Proof.** For $`w_\ell`$: $`Q=2^{\ell-1}(1+2^{-\ell})=(2^\ell+1)/2`$, $`d=2`$, $`A=2^\ell`$, so $`k_{\max}=\ell`$. $`T_1=1`$: for $`N>1`$, $`N^{k-1}\nmid(N+1)^k`$ unless $`k=1`$. $`T_2=3`$: by v004 T26 the pairs integral at $`k=3`$ are five and at $`k\ge4`$ only the three stable pairs are integral. So every fragile pair has $`k_{\max}\le3`$, and $`(3,8)`$ attains 3. For $`\ell=3`$, $`(3,11,32)`$ has $`A=1056=2^5\cdot33`$, $`Q=3/2`$, so $`k_{\max}=5`$. ∎

**Evidence (FINITE_CHECK).** Over all triples with labels $`\le400`$ the largest finite threshold is 5, attained exactly by $`(3,11,32)`$ and $`(4,8,15)`$. This is not a proof that $`T_3=5`$.

---

## Information-loss table (exact counts, methodology)

Distinctions kept at each level of abstraction, for routes over labels $`1..8`$ of length $`\le4`$ and labels $`1..12`$ of length $`\le3`$ (results/information_loss.csv):

| $`k`$ | labels | length | routes | contents | maps $`(D,\rho)`$ | multipliers |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 8 | 4 | 4,681 | 495 | 1,777 | 490 |
| 2 | 12 | 3 | 1,885 | 455 | 1,141 | 453 |
| 3 | 8 | 4 | 4,681 | 495 | 1,877 | 494 |
| 3 | 12 | 3 | 1,885 | 455 | 1,170 | 455 |

Routes are always more numerous than maps and maps more numerous than multipliers. Contents are at least as numerous as multipliers; the difference counts content collisions (equal multiplier, different multiset): 5 and 2 at $`k=2`$, 1 and 0 at $`k=3`$ in the four ranges above. Maps outnumber contents here because order matters to a map ($`D_w`$ depends on the order) and not to a content.

## Open problems

- **AXA-O25** (universal commutative quotient). Is the universal commutative quotient of $`\mathsf A_k`$ equal to $`\mathsf M_k`$? Exploratory data (results/summary.json, key `O25_exploratory`; EXPLORATORY, not a theorem): among 3,444 pairs of distinct contents with equal multiplier ($`k=2,3`$, labels $`\le40`$ resp. $`\le30`$, length $`\le4`$), 3,229 have orderings with a common domain invariant $`D`$ (so are identified by one permutation each), but 215 have none, e.g. $`k=2`$: $`(3,3,8)`$ vs $`(1,1,1,2)`$, $`(14,27)`$ vs $`(4,6,7)`$. For these the identification, if it holds, must come from transitivity through other relations; the question is open.
- **AXA-O26.** Associative quotients of the partial binary operation $`\mathsf B`$ (v003).
- **AXA-O27.** Cross-architecture comparison of the abstraction chain routes → maps → multipliers (Gaussian and dyadic atlases, AXA-O21 and AXA-O22) — high priority, not required for this release.
- **Sharp thresholds.** Determine $`T_3`$ (and $`T_\ell`$ for $`\ell\ge3`$); T30 gives only $`5\le T_3\le23`$.
- **AXA-O13** (theorem identifiers, source-level provenance) remains open.
