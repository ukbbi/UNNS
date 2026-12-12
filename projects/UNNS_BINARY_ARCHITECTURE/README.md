# UNNS_BINARY_ARCHITECTURE

**Binary Information, Generative Organization and Structural Reconstruction in the UNNS Substrate**

The UNNS Substrate is the subject of this investigation. Binary representation
and binary (2-adic) completion are used to examine it. The question is which
structural laws of the Substrate can be read, transformed or reconstructed through
elementary binary information. Every finite object can be encoded in bits, and that
fact carries no structural content by itself. The aim is structure-preserving
statements: theorems in which binary transformations recover generation, identity,
history or geometry.

## Releases

| Release | Title | Status |
|---|---|---|
| [BIA-I v001](investigations/BIA_I_v001/) | Binary nesting laws and the 2-adic completion of the nesting relation | Frozen baseline (verifier 8/8 PASS); corrections in v002 CORRECTIONS.md |
| [BIA-I v002](investigations/BIA_I_v002/) | Local-field nesting, ramification and universal accessibility | Frozen (verifier 8/8 PASS); corrections in v003 CORRECTIONS.md |
| [BIA-I v003](investigations/BIA_I_v003/) | Finite refinement, ramification visibility and structural distinguishability | Frozen (verifier 9/9 PASS); corrections in v004 CORRECTIONS.md |
| [BIA-I v004](investigations/BIA_I_v004/) | Binary ancestry, odd-core dynamics and generative growth | Frozen (verifier 9/9 PASS); verification record corrected in v005 CORRECTIONS.md |
| [BIA-I v005](investigations/BIA_I_v005/) | Binary ancestry entropy and the existence of generative growth rates | Frozen (verifier 8/8 PASS); clarification in v006 CORRECTIONS.md |
| [BIA-I v006](investigations/BIA_I_v006/) | Binary ancestry pressure and the generative information spectrum | Frozen (verifier 9/9 PASS); BIA-46 restated in v007 CORRECTIONS.md |
| [BIA-I v007](investigations/BIA_I_v007/) | Binary ancestry defects and endpoint information laws | Frozen (verifier 10/10 PASS); BIA-57(b) wording corrected in v008 CORRECTIONS.md |
| [BIA-I v008](investigations/BIA_I_v008/) | Binary generative information and exact endpoint asymptotics | Frozen (verifier 12/12 PASS); remainders and pressure upper form superseded in v009 CORRECTIONS.md |
| [BIA-I v009](investigations/BIA_I_v009/) | Coupled prime resources and the higher-order information spectrum | Frozen (verifier 10/10 PASS); BIA-O17 resolved in v010 CORRECTIONS.md |
| [BIA-I v010](investigations/BIA_I_v010/) | Binary resource entropy and information composition | Frozen (verifier 12/12 PASS); corrected in v011 CORRECTIONS.md |
| [BIA-I v011](investigations/BIA_I_v011/) | Binary automata, computational boundaries and information accessibility | Locally validated research release (verifier 11/11 PASS) |

Principal results of BIA-I v001:

- The binary parity of a label fixes the direction in which an edge transports
  trailing zeros: $`v(y) - v(s) = 2v(N+1) - v(N)`$.
- The closure of the nesting relation in $`\mathbb{Z}_{2}^{2}`$ is $`\{(mN, m(N+1)^{2}) : m, N \text{ in } \mathbb{Z}_{2}\}`$.
  It has an explicit valuation criterion and Haar measure exactly 25/72.
- The completion carries a label inversion $`N \leftrightarrow 1/N`$ and a collapse vertex 0. The
  archimedean finite-ancestry law does not survive completion.
- Binary weight and generative complexity separate in both directions.

Principal results of BIA-I v002:

- Over any non-archimedean local field of characteristic 0, the completed relation
  has measure $`(q^{2}+1)/(2(q+1)^{2})`$ when the residue size $`q`$ is odd.
- In residue characteristic 2 the measure is an explicit function of $`q`$ and the
  ramification index $`e`$ of 2, increasing in $`e`$: 25/72 for $`\mathbb{Z}_{2}`$, 205/576 for $`\mathbb{Z}_{2}[i]`$ and
  $`\mathbb{Z}_{2}[\sqrt{2}]`$, with limit 5/14 for $`q = 2`$. The source of binary exceptionalism is the
  coincidence of the critical labels $`+1`$ and -1 modulo $`\pi`$.
- Without the collapse vertex, every ordered pair of nonzero states is joined by a
  route of at most two steps, and some pairs need two.

Principal results of BIA-I v003:

- The residue image of the completed relation modulo $`\pi^{n}`$ has an exact count
  $`A_{n}(q, e)`$. Rings with equal $`(q, e)`$ are counting-equivalent at every depth.
  Ramification first becomes visible at depth $`4e1 + 1`$.
- In every local field, (x, y) belongs to the completed relation exactly when
  $`y(y - 4x)`$ is a square.
- Counting-equivalent rings can still be told apart relationally. Over the common
  coordinates $`\mathbb{Z}_{2}^{2}`$ the relation has measure 4/9 for $`\mathbb{Z}_{2}[i]`$ and 3/8 for $`\mathbb{Z}_{2}[\sqrt{2}]`$.

Principal results of BIA-I v004:

- Backward nesting splits exactly into binary depth and odd core. Even roots
  consume depth, odd roots recover it, and the odd-core moves are independent of
  depth.
- The number of backward histories of $`2^{k}`$ grows at least like $`2.08^{k}`$
  (computer-assisted proof), so $`H(2^{k})/2^{k} \to \infty`$. The v001 hypothesis
  $`H(2^{k}) \sim C\cdot 2^{k}`$ is false.
- The growth exponent lies in $`[2.08, 2.9221]`$; whether it exists, and its value,
  are open. Exact counts reach $`k = 72`$.

Principal results of BIA-I v005:

- Histories scale and concatenate, so the largest ancestry layers of powers of two
  are supermultiplicative. Hence the growth exponent $`\lambda = \lim H(2^{k})^{1/k}`$ exists
  and $`H(2^{k}) = \lambda^{k+o(k)}`$.
- $`2.11 \le \lambda \le 2.9221`$: the binary ancestry entropy rate $`\log_{2} \lambda`$ lies between 1.0772
  and 1.547 bits per binary digit.
- Exact ancestry-length distributions through $`k = 64`$ concentrate near depth $`k/3`$.

Principal results of BIA-I v006:

- The depth-weighted ancestry pressure $`\Psi (\theta )`$ exists for every $`\theta`$, is convex, and
  equals $`h_{\mathrm{BIA}}`$ at $`\theta = 0`$. It is the Legendre transform of a rational-depth entropy
  spectrum $`s(\alpha )`$, and $`h_{\mathrm{BIA}} = \sup_{\alpha} s(\alpha )`$.
- Depth concentrates exponentially on the subdifferential of $`\Psi`$ at every weighting.
  Uniformly chosen histories of $`2^{k}`$ have depth between 0.0103k and 0.4336k with
  probability tending to 1.
- Whether the maximal-entropy depth is unique (observed near 0.328 at $`k = 64`$)
  remains open.

Principal results of BIA-I v007:

- A history of $`2^{k}`$ of length $`\ell`$ has a defect budget $`r = k - 2\ell`$. At most $`3r`$ of its
  steps differ from $`d = 2`$, with equality only for arrangements of the cycle
  $`(4, 4, 3)`$.
- Exact counts: $`A_{2\ell +1,\ell} = 1 + C(\ell -1, 3)`$. For each fixed $`r, A_{2\ell +r,\ell}`$ is a
  polynomial of degree $`3r`$ with Fuss–Catalan leading coefficient.
- Near maximal depth $`s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + O(\eta )`$ and
  $`\Psi (\theta ) = \theta /2 + \Theta (2^{-\theta /6})`$.
- Each history of x has an exactly computable index in $`[0, F(x))`$; a history of
  $`2^{64}`$ is recorded in 56 bits.

Principal results of BIA-I v008:

- All FC(r) ballot words of the steps 4 and 3 are realised, and a weight on the
  prime 3 matches them from above. Together these give the endpoint law to second
  order: $`s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + (6 \log_{2} e - 16)\eta + O(\eta^{1.9316})`$.
- Pressure: $`\Psi (\theta ) = \theta /2 + \tfrac12 \log_{2} (1 + \kappa 2^{-\theta /6}) + O((4/5)^{\theta})`$ with $`\kappa^{3} = 27/4`$, so
  $`2^{\theta /6}(\Psi (\theta ) - \theta /2) \to 6/(2^{8/3} \ln 2) = 1.363261`$.
- At fixed defect, no history has $`3r - 3 < J < 3r`$. The information there is
  asymptotically all arrangement.
- Depth and first step reveal a vanishing fraction of ancestry information (5.30 of
  55.10 bits at $`2^{64}`$). Label content still carries 42% at $`2^{40}`$.

Principal results of BIA-I v009:

- A prime-5 weight $`\beta = (144/125)^{1/3}(32/27)^{2/9}`$, coupled to the prime-3 weight,
  places labels 5 and 6 at the common efficiency $`2^{-8/9}`$, that of the 5-adic cycle
  {6, 6, 5}. Every other label lies below.
- The saturated histories have exact exponent $`M(\eta )`$ for $`3/7 < \alpha < 1/2`$. Hence
  $`s(1/2 - \eta ) = 6\eta \log_{2} (1/\eta ) + (6 \log_{2} e - 16)\eta - (48/\ln 2)\eta^{2} + O(\eta^{8/3})`$.
- Pressure: $`\Psi (\theta ) = \theta /2 + 1.363261 \cdot 2^{-\theta /6} - 1.717602 \cdot 2^{-\theta /3} + O(2^{-4\theta /9})`$.
  The lower bound is the saturated pressure $`2^{2P-\theta} = 1 + \kappa 2^{-P/3}`$; the upper bound
  is a generating-function bound.
- The $`(p+1, p+1, p)`$ cycles give an efficiency ladder $`2^{-1/3}, 2^{-8/9}, 2^{-10/9}`$
  for $`p = 3`$, 5, 7. Whether label content carries a vanishing share of full ancestry
  information remains open.

Principal results of BIA-I v010:

- The labels 2, 3, 4, 5, 6 conserve the three prime coordinates, and every history that
  uses them has multiplicities $`(\ell -3r+5b, r-4b, 2r-4b, b, 2b)`$ with one free parameter $`b`$.
- Reserving blocks of size $`O(k^{2/3})`$ at both ends makes almost every arrangement
  admissible, so the growth rate is exactly the five-label multinomial entropy. This gives
  new lower bounds on $`s`$ below the saturated range, e.g. $`s(2/5) \ge 0.7196`$.
- The best density of labels 5 is $`\xi^{*} = 32\eta^{8/3}(1 + 70\eta/3 + \ldots)`$.
- $`s(1/2 - \eta ) = M(\eta ) + (96/\ln 2)\eta^{8/3} + O(\eta^{2.8441})`$. This resolves v009 BIA-O17.
- $`\Psi (\theta ) = \theta /2 + 1.363261 \cdot 2^{-\theta /6} - 1.717602 \cdot 2^{-\theta /3} + 1.001816 \cdot 2^{-4\theta /9} +`$
  $`O(2^{-0.474\theta})`$.
- The content share of any fixed set of labels vanishes, but the share of the tail labels
  stays near 0.105 for $`k \le 40`$, so the vanishing of the full content share is not
  supported by the data. Each nesting step is a finite-state transducer on binary digits
  with $`t^{2} + d - 2`$ states.

Principal results of BIA-I v011:

- The carry automaton of $`b\cdot y = a\cdot x`$ for coprime $`a, b`$ has exactly $`a + b - 1`$ live states, all reachable
  and pairwise distinct. A nesting step $`d`$ has $`d^{2} + d - 2`$ live states; its residual machine has
  $`t^{2} + d - 2`$ (for example 1,120 for $`d = 33`$). Every state is reached in exactly $`n`$ steps for all
  $`n \ge \lceil \log_{2} (ab)\rceil`$, and the exact depth equals the first-reach depth.
- One label and any finite set of labels are finite-state, but the unrestricted nesting relation is not
  regular, already for powers of two. A deterministic automaton correct on words of length at most
  $`2J + 1`$ needs at least $`J`$ states.
- The multiplicities of all labels up to $`k^{1+o(1)}`$ carry a vanishing share of the history entropy
  (explicit bound, slow rate $`O(k \log \log k / \log k)`$). The label multiset has entropy at most
  $`B_{k} + O(k \log \log k / \log k)`$, where $`B_{k}`$ is the expected log-budget of labels above $`k`$. BIA-O15
  therefore reduces to $`B_{k} = o(k)`$, which is open (data: $`B_{k}/k`$ between 0.03 and 0.047 for $`k \le 40`$).
- The first $`j`$ steps of a history from $`2^{k}`$ compose to a shift and a multiplication by the odd part $`m_{j}`$
  of the state, a machine with $`m_{j}`$ states, and $`m_{j}^{2} \le 2^{k - a_j}`$.
- Corrections to v010: the BIA-74 equality is an inequality, the BIA-80(c) second root equals 2 at $`d = 2`$,
  and the completeness of the ten-label list follows from Lehmer's theorem.

## Prospective directions

These are directions, not a commitment to eight successive releases. The
mathematics decides which are developed.

| Direction | Objective | Principal foundations |
|---|---|---|
| BIA-I | Binary nesting laws, symbolic transformations, binary completion | Mathematical Foundations, Induced Structures |
| BIA-II | Binary ancestry, mergers and information complexity | Generative Information Geometry, Common Refinement |
| BIA-III | Intrinsic digit reconstruction and arithmetic accessibility | Intrinsic Architecture, Complex Architecture, Arithmetic Dynamics |
| BIA-IV | Binary occurrence geometry and topological obstructions | Higher-Dimensional Geometry, Generative Geometry |
| BIA-V | Carry dynamics and autonomous information evolution | FIELD-I, Complex Architecture, Intrinsic–Selected Hierarchy |
| BIA-VI | Binary completion, scale and analytic structure | Analytic Structures, UNNS Scale |
| BIA-VII | Generative binary constraint spaces and complexity reduction | Structural Complexity Reduction, Common Refinement |
| BIA-VIII | Cross-domain structural correspondence | Regime Synthesis, Complex Echoes, Yang–Mills structural–spectral research |

A standing control is FIELD-I T60: in the eventual regime at most one prime carries
infinitely often, and that prime need not be 2. Binary organisation is investigated,
not presupposed. Each 2-adic result is to be tested against its p-adic analogue.

## Working conventions

- Research releases live under investigations/ as `BIA_<direction>_v<NNN>`. Each has
  REGISTER.md, README.md, RELEASE_NOTES.md, SOURCE_PROVENANCE.md, a generator, an
  independent verifier, results and MANIFEST.json. Accepted releases are frozen and
  corrected only through later releases.
- The UNNS repository is a read-only citable reference at the pinned commit listed
  in SOURCES.md.
- Authorship: UNNS Research Collective.
