# Supplement B — review record

**Subject.** Marking non-identifiability: one admissible history, continuum-many normalized limits. Unnumbered.
**Source in the packet.** Section 3, Supplement B. Related frozen items: AXA-T77, T78 (v011); AXA-T81, T85, T86, T89 and AXA-O49 (v012); v011 CORRECTIONS item 3; v012 CORRECTIONS item 3.

## Decision

**ACCEPTED WITH SCOPE.** The proof is correct. The scope below must travel with the statement: it concerns the unrestricted marked-history model of AXA-T86, and it resolves only the non-identifiability branch of AXA-O49. It is unnumbered until the Collective records acceptance.

## 1. The model, as fixed by the register

AXA-T86 states that every sequence of positive integers $`N_1,N_2,\dots`$ occurs as the **active** steps of one admissible history, interleaved with **padding** steps, with $`x_m=P_mA_mQ_m^{\,k}`$, where $`P_m`$ is the product of the multipliers of all padding steps so far. Its Examples paragraph says that padding labels need not be $`1`$, and its Reading paragraph says that the marking is "information supplied by the construction". The supplement's "unrestricted marked-history model" is exactly this reading: a marking is any partition of the steps of a fixed admissible history into active and padding steps; the identity $`x=PAQ^k`$ is then a tautology of the multipliers $`r_N=N(1+1/N)^k`$.

## 2. Statement as reviewed

For every $`k\ge2`$ there is one admissible positive-integer history $`H_k`$ from $`1`$ with the following property. Let $`N_j=2^{2^{j-1}}`$ be the $`j`$-th non-neutral step of $`H_k`$, and for $`S\subseteq\{1,2,\dots\}`$ mark exactly the steps $`N_j`$ with $`j\in S`$ as active and every other step as padding. Then the normalized state at every prefix is $`Q_S^{\,k}`$ with partial products of
```math
L_S=\prod_{j\in S}\bigl(1+2^{-2^{j-1}}\bigr),
```
the map $`S\mapsto L_S`$ is injective, $`L_S`$ is rational iff $`S`$ is finite or cofinite, and $`L_S`$ is transcendental otherwise. Hence the set of limits $`\{L_S^{\,k}\}`$ has the cardinality of the continuum, its rational members form a countably infinite set, and all other members are transcendental.

## 3. Step-by-step check

| Step | Claim | Verdict |
|---|---|---|
| 1 | The history $`H_k`$ exists: squaring schedule with label-1 preparation (T77 and T78 (3)) | correct; rebuilt explicitly for $`k=2,3,4`$, six active steps, every step admissible (check C1) |
| 2 | Marking does not change the history, so every intervening block stays admissible | correct (trivial) |
| 3 | Marked normalized state at every physical prefix equals the $`k`$-th power of the active product | correct; verified exactly on all 64 subsets of six steps, all prefixes, $`k=2,3,4`$ (check C2: 8,960 prefix identities) |
| 4 | $`L_{\text{all}}=2`$ | correct: $`\prod_{i\le J}(1+2^{-2^{i-1}})=2(1-2^{-2^J})`$ exactly (C3, $`J\le12`$), and the classical identity |
| 5 | Even indices: selected exponents $`2\cdot4^{m-1}`$ and $`\Theta_m=3\cdot4^m/(4^m-1)\to3`$; $`L_S`$ transcendental by T81 | correct (C6, exact for $`m\le40`$). T81 applies: the selected exponents are strictly increasing and $`\limsup\Theta_m=3>1`$ |
| 6 | Finite $`S`$: finite product, rational. Cofinite $`S`$: $`L_S=2/\prod_{j\notin S}(1+2^{-2^{j-1}})`$, rational | correct |
| 7 | $`S`$ infinite and not cofinite has infinitely many gaps (consecutive selected indices $`i_m<i_{m+1}`$ with $`i_{m+1}\ge i_m+2`$) | correct: infinitely many non-members, each lying in a finite gap between members |
| 8 | At a gap, $`a_{m+1}=2^{i_{m+1}-1}\ge4\cdot2^{i_m-1}`$ and $`s_m\le2^{i_m}-1`$, so $`\Theta_m>2`$; T81 gives transcendence; $`k`$-th powers inherit it | correct (C7, 2,806 gaps in 300 random subsets, exact) |
| 9 | Injectivity: at the first difference $`j`$, with $`u=2^{-2^{j-1}}`$, the product of all later factors is at most $`1/(1-u^2)`$, and $`(1+u)(1-u^2)>1`$ because $`1-u-u^2>0`$ for $`0<u\le1/2`$ | correct (C5 exact for $`j\le14`$; analytic for all $`j`$) |
| 10 | Cardinality: $`2^{\aleph_0}`$ subsets, countably many finite or cofinite | correct |

Check C4 confirms steps 9 and 10 independently: for all $`2^{10}`$ prefix patterns the exact intervals that bound $`L_S`$ are pairwise disjoint and ordered like the binary order of the indicator word (first difference decides, index 1 most significant).

## 4. Findings

1. **Finite and empty $`S`$.** AXA-T86 is stated for infinite active sequences. For finite $`S`$ (including the empty set, normalized limit $`1`$) the normalized sequence is eventually constant and the statement relies on the stated convention "eventually constant normalization". The claim that the rational values form a countably infinite set does not depend on it: the cofinite subsets alone give countably many distinct rational values, and the finite subsets add only countably many more. The manuscript should state this convention once.
2. **Range of values.** The values $`L_S`$ lie in $`[1,2]`$; $`L_\varnothing=1`$ is outside the range $`x>1`$ of T78. This is consistent with the convention above and should be mentioned, not hidden.
3. **Dependence on $`k`$.** The history $`H_k`$ depends on $`k`$ through the number of label-1 preparation steps; the statement is "for every $`k\ge2`$ there is a history", as written.
4. **Wording in the packet.** "Identical states, edges, labels and physical times allow both limit types under unrestricted marking" is correct. The marked quantity at a prefix is the normalized state; the raw state is the same for all markings.
5. **No hidden use of T89.** T89 recovers a synchronized active schedule from the family of degrees; the supplement shows that the active schedule itself is not determined by the raw history in the unrestricted model. The two statements do not conflict.

## 5. Scope (required with the statement)

- The result is about the **unrestricted** model. It proves that the marking, and with it the normalization $`P_m`$, cannot be recovered from the unmarked history **even when the full labelled trajectory is known**.
- In the **restricted** model, in which active labels exceed $`1`$ and padding consists exclusively of label-1 steps, the marking is determined by the labelled history. The supplement does not assert otherwise.
- It does **not** rule out a separately specified canonical normalization or canonical padding policy, and it does not touch AXA-O48 (axioms of limits and completeness).
- Effect on AXA-O49: the non-identifiability branch is resolved for the unrestricted model; the choice of a distinguished convention (the other branch) remains open. After acceptance the state of AXA-O49 would be "narrowed", not "resolved".
- Transcendence rests on the registered Ridout-based threshold AXA-T81 (cited input, not re-proved here).

## 6. Effect on the registers if the Collective accepts it

| Register | Entry | Proposed update after acceptance |
|---|---|---|
| Open problems | O49 | state "narrowed": non-identifiability in the unrestricted model shown (Supplement B); canonical convention open |
| Crosswalk | none | two new rows only after acceptance, with fresh identifiers |
| Chapter 15 | identifiability section | one proposition with the scope of Section 5 |

These updates are **not** made in this version.

## 7. Verification performed and skipped

| Item | Result |
|---|---|
| Line-by-line check against T77, T78, T81, T85, T86, T89, O49 | done; no error |
| C1 to C7, exact rational and integer arithmetic (`scripts/review_supplement_b.py`, `stage3/evidence/supplement_b_checks.json`) | all pass |
| Transcendence of the limits | rests on T81 and Ridout's theorem; **not re-derived or computed** |
| Behaviour of infinite histories | not computable; only finite prefixes and exact bounds were checked |
| Independent mathematical referee outside the Collective | not performed here |
