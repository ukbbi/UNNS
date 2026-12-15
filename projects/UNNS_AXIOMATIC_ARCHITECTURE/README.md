# UNNS_AXIOMATIC_ARCHITECTURE

**The structural origin of mathematical axioms in the UNNS Substrate**

The UNNS Substrate is the subject of this investigation. Mathematical axioms are examined as structural properties of its nesting architecture. The programme does not only reproduce mathematical systems inside the Substrate. It asks what makes their axiomatic properties necessary, which structural mechanisms sustain them, and what happens when those mechanisms are disturbed.

Principal question: under what conditions do axiomatic mathematical properties become necessary consequences of the intrinsic organization of a nesting architecture?

The primitive object is a directed graph $`\mathcal G=(V,E)`$ with the relational language $`\{=,E\}`$, with no distinguished numerical constants, arithmetic operations, numerical order or successor symbol. Peano arithmetic is the inherited starting point of the investigation, not its destination.

The ambition is stated in three levels:

1. The Substrate contains arithmetic.
2. The Substrate intrinsically reconstructs arithmetic.
3. Independently specified nesting principles necessitate an arithmetic structure.

The first two are established in earlier investigations. The third is the principal foundational challenge here, and beyond it lies a classification of the axiomatic regimes of the Substrate.

## Releases

| Release | Title | Status |
|---|---|---|
| [AXA-I v001](investigations/AXA_I_v001/) | Minimal relational foundations | Frozen baseline (verifier 11/11 PASS); refinements in v002 CORRECTIONS.md |
| [AXA-I v002](investigations/AXA_I_v002/) | Structural neighbourhood expansion and intrinsic succession | Locally validated research release (verifier 17/17 PASS) |
| [AXA-I v003](investigations/AXA_I_v003/) | Structural nature of the elementary algebraic axioms | Locally validated research release (verifier 18/18 PASS) |
| [AXA-I v004](investigations/AXA_I_v004/) | Comparative axiomatic regimes of positive-integer nesting | Locally validated research release (verifier 27/27 PASS); refinements of v003 in CORRECTIONS.md |
| [AXA-I v005](investigations/AXA_I_v005/) | Axiomatic abstraction, stability and structural decomposition | Locally validated research release (verifier 20/20 PASS); qualifications of v004 in CORRECTIONS.md |
| [AXA-I v006](investigations/AXA_I_v006/) | Axiomatic congruences and structural independence | Locally validated research release (verifier 9/9 PASS); provenance corrections to v005 in CORRECTIONS.md |
| [AXA-I v007](investigations/AXA_I_v007/) | Axiomatic compatibility and emergent recurrence | Locally validated research release (verifier 12/12 PASS); AXA-O28 resolved, universal cancellative representation of the binary operation |
| [AXA-I v008](investigations/AXA_I_v008/) | Axiomatic necessity and recurrence formation | Locally validated research release (verifier 17/17 PASS); universal monoid of the binary operation, corrections to v007 T49, Gaussian comparison |
| [AXA-I v009](investigations/AXA_I_v009/) | Universal representation under arithmetic completion | Locally validated research release (verifier 12/12 PASS); dyadic architecture, collapse at zero, correction of the v008 T59 reading |
| [AXA-I v010](investigations/AXA_I_v010/) | General representation theory of binary nesting | Locally validated research release (verifier 14/14 PASS); translation-ratio theorem, signed-integer countermodel, local domains and local fields, collapse in full generality |
| [AXA-I v011](investigations/AXA_I_v011/) | Transcendental architecture and generative completeness | Locally validated research release (verifier 21/21 PASS); purely transcendental extensions, dyadic Liouville emergence, every real as a normalized limit, invisibility of limits to the universal representation |
| [AXA-I v012](investigations/AXA_I_v012/) | Transcendence thresholds, arbitrary schedules and recoverable information | Locally validated research release (verifier 20/20 PASS); Ridout-based transcendence threshold, exact rational-to-transcendental dichotomy of multiplicative continuation rules, arbitrary integer schedules, finite versus complete degree families |

Principal results of AXA-I v001:

- Strictly increasing outgoing degree along a continuation forces a non-repeating orbit, hence a copy of the natural numbers $`(\mathbb N,S,0)`$.
- In quadratic nesting, $`D(x)=\tau(x)`$ and $`D(4x)-D(x)=2\tau(m)`$ ($`m`$ the odd part of $`x`$); on $`\{4^{n}\}`$, $`D(4^{n})=2n+1`$.
- Degree growth does not select the successor: $`64`$ has continuations $`256`$ and $`1156`$ of equal degree $`9`$.
- Degree growth persists in every nesting degree $`k\ge 2`$, while intrinsic accessibility of an arithmetic origin does not.

Principal results of AXA-I v002:

- Transport of outgoing neighbourhoods (preservation, local injectivity, strict extension, finiteness) replaces numerical degree comparison and forces a non-recurrent orbit; each condition is independent of the others.
- In quadratic nesting the continuation $`x\mapsto 4x`$ is the only map with $`E(x,f(x))`$ that preserves edges, and it has a uniform first-order definition in $`\{=,E\}`$.
- Along label-1 trajectories in degree-$`k`$ nesting the degree increments have minimal period $`k-1`$ and determine $`k`$.
- Degree ties on the carrier are classified by the exponent pattern of $`2^{j}+1`$; for $`n\le 50`$ they occur only at $`n=3,6,12`$.

Principal results of AXA-I v003:

- No elementary step is an identity ($`r_N\ge4`$); associativity holds for routes, multipliers and the action but fails for $`\perp`$ as a binary operation, with an exact ratio.
- Commutativity separates into numerical, admissibility, generative and dynamical levels; commuting label pairs at $`x`$ number $`\prod_p\binom{e_p+2}{2}`$.
- Pairs $`(N,M)`$ with infinite iteration form exactly four Vieta chains from $`(1,1),(1,2),(2,3),(4,5)`$.
- Cancellation holds for single steps and multipliers but not as determination of routes by content; successor induction holds only on the generated carrier.

Principal results of AXA-I v004:

- Persistent two-label generation changes regime with the nesting degree: four infinite Vieta chains at $`k=2`$, exactly five integral pairs at $`k=3`$, exactly three for every $`k\ge4`$.
- Integral pairs are the integer solutions of $`N^2+M^2+2N+2M+1=K\,NM`$ with $`K\in\{3,4,6,7\}`$ conserved along the chains; growth ratios $`(K+\sqrt{K^2-4})/2`$.
- The set of degrees at which a word has integral multiplier is an initial segment given by a valuation formula; exact iteration law for arbitrary words in every degree.

Principal results of AXA-I v005:

- Routes act by partial maps with an explicit composition law; cancellation fails on both sides at the level of maps, and the multiplier monoid is exactly the universal left-, right- and two-sided cancellative quotient (equalization by one prefix or suffix label).
- Explicit uniform degree thresholds $`K_\ell`$ beyond which the words with integral multiplier are the finite stable set; exactly twelve stable triples, of which 2, 4, 5 are indecomposable at degrees 2, 3, $`\ge4`$.

Principal results of AXA-I v006:

- The universal commutative quotient of the partial-action monoid is described exactly: over each multiplier its classes are the connected components of a finite fibre graph (decidable). It is strictly finer than the multiplier monoid, with witnesses for every degree $`k=2,\dots,6`$ and a pair separated in the domain spectra for every $`k\ge2`$.
- The congruence forced by commutativity is strictly contained in the one forced by cancellation; the commutative quotient is not cancellative.
- The composition law of v005 T36 is ANS-T47 in other coordinates (provenance correction).

Principal results of AXA-I v007:

- Commutativity and cancellation force different identifications in every degree $`k\ge2`$: for $`k>h(A_0)`$ and $`1<Q_0<2`$ a fibre is a product fibre, and the pair $`(4,14,15)`$, $`(5,7,24)`$ is a complete fibre for all $`k`$ (AXA-O28 resolved).
- Every representation of the binary nesting operation into a cancellative monoid is commutative, multiplicative and of exponent $`k`$, and factors uniquely through $`x\mapsto(v_p(x)\bmod k)_p\in\bigoplus_p\mathbb Z/k\mathbb Z`$; torsion-free targets give only the trivial representation; with independent label and state maps the universal group is torsion-free ($`\mathbb Q^\times_{>0}`$).
- Structural classes recur with period dividing $`k`$ although the integer states never return.

Principal results of AXA-I v008:

- The universal associative monoid $`U_k`$ of the binary nesting operation is non-commutative and not left cancellative for every $`k\ge2`$, has no zero and contains free submonoids of countably infinite rank; $`U_k\twoheadrightarrow U_k^{\mathrm{ab}}\twoheadrightarrow G_k`$ is strict. The torsion and recurrence of v007 come from imposing cancellation, not from the operation.
- Corrections: left cancellation suffices in v007 T46; the v007 two-sorted theorem is replaced (universal objects $`\mathbb Q^\times_{>0}`$, $`\mathbb Z\oplus\mathbb Q^\times_{>0}`$, $`\mathbb Z*\mathbb Q^\times_{>0}`$). Every multiplier fibre in every degree is a finite union of product fibres; rigidity holds for $`1<Q_0\le2`$.
- Gaussian architecture D is connected; its universal cancellative representation is $`K^\times/(K^\times)^k`$, $`K=\mathbb Q(i)`$, with unit sector $`\mathbb Z/\gcd(4,k)`$; the integer sector embeds iff $`8\nmid k`$. The dyadic comparison remains open.

Principal results of AXA-I v009:

- The nonzero dyadic architecture is weakly connected for every $`k\ge2`$ (two independent proofs; the quadratic case is BIA-14). Its universal left-cancellative representation is $`\mathbb Q_2^\times/(\mathbb Q_2^\times)^k\cong\mathbb Z/k\oplus\mathbb Z/\gcd(2,k)\oplus\mathbb Z/2^{v_2(k)}`$, a finite group, with no continuity assumption; AXA-O36 is resolved.
- The integer group maps onto it, never injectively (explicit kernel criterion). Admitting the zero state and the singular labels makes every left-cancellative representation trivial.
- Correction: $`G_k\cong G_k^{\mathrm G}`$ iff $`8\nmid k`$; the v008 T59 sentence claiming abstract isomorphism for all $`k`$ is withdrawn. New open problems: general principle (O38), other completions (O39), associative and partial-action structure of the completed architectures (O40).

Principal results of AXA-I v010:

- General theorem: the universal left-cancellative representation of binary nesting over a characteristic-zero domain $`R`$ is the image of $`R\setminus\{0\}`$ in $`F^\times/J_R^k`$, with $`J_R`$ generated by the ratios $`(N+1)/N`$; a group when $`F^\times/J_R`$ is torsion. The standard group $`F^\times/(F^\times)^k`$ arises iff $`J_R^k=(F^\times)^k`$.
- Signed integers give a connected, associative, cancellative architecture with universal group $`\mathbb Z/2\oplus G_k`$ (exponent $`2k`$ for odd $`k`$). Every characteristic-zero local domain has $`J_R=F^\times`$ and universal group $`F^\times/(F^\times)^k`$; for local fields the exact group is $`\mathbb Z/k\oplus\mathbb Z/\gcd(k,m)\oplus(\mathbb Z/p^a)^d`$. Complete discrete valuation rings have directed diameter exactly 2.
- $`\mathbb Q_2(i)`$ and $`\mathbb Q_2(\sqrt2)`$ are separated by the universal group exactly when $`4\mid k`$. The full labelled relation of any commutative ring has universal associative monoid $`\{1,e\}`$, trivial under either cancellation law.
- Two claims of the independent reviews were corrected (image monoid a group only under a torsion hypothesis; the signed-integer countermodel only for odd $`k`$). New open problems: O41 to O44.

Principal results of AXA-I v011:

- Purely transcendental extensions keep every existing power class and add one independent $`\mathbb Z/k`$ per irreducible polynomial; the universal group depends only on the abstract field, so it cannot see which number was adjoined and cannot separate $`\overline{\mathbb Q}`$ from $`\mathbb C`$. Algebraically closed fields are one-step universal; $`\mathbb R`$ has directed diameter 1 (odd $`k`$) or 2 (even $`k`$).
- A single admissible dyadic history with active labels $`2,2^4,2^{25},2^{180},\dots`$ has a transcendental normalized limit (Liouville criterion). But every real $`x>1`$ is the normalized limit of some admissible dyadic history, and the squaring and product recurrences give the rational limits 2 and 3, so the limit's nature is a property of the schedule. Euler's number arises the same way.
- The universal representation of a dyadic history sees only $`s_m \bmod k`$: a rational and a transcendental limit can have identical representations.
- Corrected: the first active labels listed in the proposal (the stated recursion gives $`2,2^4,2^{25},2^{180}`$); the normalization is a convention. New open problems: O45 to O49.

Principal results of AXA-I v012:

- If $`\limsup a_{m+1}/s_m>1`$ the normalized limit of a dyadic history is transcendental (Ridout's theorem), and the constant 1 is sharp. For the continuation rules $`N_{m+1}=A_m^{c_m}`$ the limit is rational exactly when $`c_m=1`$ eventually and transcendental otherwise: $`c=1`$ gives 3, every $`c\ge2`$ a transcendental number. The slow rule $`N_{j+1}=bN_j`$ is also transcendental (modular invariant), so growth speed alone does not decide.
- Every sequence of positive-integer labels is the active part of one admissible history (divisibility is always reachable), with normalized state exactly $`Q_m^k`$ relative to the padding.
- No finite family of degrees separates rational from transcendental limits; all degrees together recover the dyadic schedule; two consecutive labelled degrees encode the field operations (an encoding statement, not intrinsic detection).
- Corrected: v011 correction item 5 (the Gaussian preservation criterion is v008 T59(c)); qualifications to v011 T75, T78, T80. Open: O45 (partly resolved), O46, O48, O49, O50.

## Repository notes

- Each release is a self-contained folder under `investigations/`. Its `MANIFEST.json` lists the SHA-256 hash of every other file in the release; `RUN_AXA.bat` regenerates the results and runs the verifier (Python 3).
- Mathematics in the Markdown files uses GitHub's native math syntax (inline and display), so formulas render on the page.
- Formatting repairs made for GitHub rendering, markup only, with no change to any statement, proof or number: v003 REGISTER.md (T19 formula; one inline span under T23), v005 REGISTER.md (T38 row), v008 REGISTER.md (T53 proof), v010 REGISTER.md (T68 and T71, one inline span each). The affected `MANIFEST.json` hashes were updated accordingly.


## Reference

Reference repository: ukbbi/UNNS at commit 3a56310c76259ad6238a6b7dc52d05c22c772d57 (read-only), https://github.com/ukbbi/UNNS/tree/3a56310c76259ad6238a6b7dc52d05c22c772d57/projects
