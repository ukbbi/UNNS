# BIA-I v011 — Theorem and evidence register

**Binary automata, computational boundaries and information accessibility**

Setting as in v005 to v010. A history of $`2^{k}`$ of length $`\ell`$ is a sequence of steps $`x \leftarrow x(d-1)/d^{2}`$
$`(d \ge 2, d^{2} \mid x)`$; its labels are $`d_{1}`$, …, $`d_\ell`$. The state after $`j`$ steps is $`x_{j} = 2^{a_j} m_{j}`$ with $`m_{j}`$ odd.
$`F(2^{k})`$ is the number of histories, $`W`$ the history, $`M`$ its label multiset, $`H(\cdot )`$ Shannon entropy under
the uniform law on the $`F(2^{k})`$ histories. A history may stop at any state (not only at 1).

Notation for automata (all words are read least significant digit first over the alphabet $`\{0,1\}^{2}`$ of
digit pairs, the shorter number padded with zeros):

- For coprime integers $`a, b \ge 1`$ the **carry automaton $`C(a,b)`$** of the relation $`b\cdot y = a\cdot x`$ has the
  residual $`R_{n} = (aX_{n} - bY_{n})/2^{n}`$ after $`n`$ digit pairs ($`X_{n}, Y_{n}`$ the numbers formed so far). A pair (x, y)
  with digit pairs $`(x_{i}, y_{i})`$ moves $`R`$ to $`(R + a\cdot x_{i} - b\cdot y_{i})/2`$ when this is an integer, otherwise to a dead
  state. The start state is $`R = 0`$, and the accepting state is $`R = 0`$.
- The **nesting relation of a label** $`d`$ is $`b\cdot y = a\cdot x`$ with $`(a, b) = (d-1, d^{2})`$.
- For $`d = 2^{e} t`$ with $`t`$ odd, the **residual machine** of the step reads $`x' = x/2^{2e}`$ and writes
  $`y = A\cdot x'/Q`$ with $`(A, Q) = (d-1, t^{2})`$. Since $`Q`$ is odd, each output digit is determined by the input digit
  and the state, so it is a deterministic Mealy machine. This is the machine of v010 BIA-80.
- The depth bound: $`\lceil \log_{2} N\rceil`$ for an integer $`N`$ means the least $`n`$ with $`2^{n} \ge N`$.

Numbering continues from v010 (BIA-73 to BIA-80). v001 to v010 are frozen.

All nine proposals of the UNNS Research Collective review of v010 are adopted. The review states that its
arguments "require collective proof review". This release supplies full proofs and independent checks,
with the following changes to the statements:

- BIA-81 is proved for **every pair of coprime integers (a, b)**, hence also for the complete nesting
  relation including its 2-adic shift. The new count is $`d^{2} + d - 2`$ live states for every $`d \ge 2`$, where
  the review's count $`t^{2} + d - 2`$ refers to the residual machine only.
- BIA-82: the exact reachability depth equals the first-reach depth, because the layers increase.
- BIA-83: a one-case suffix argument replaces the two-case argument.
- BIA-86 and BIA-87 are stated with explicit, non-asymptotic bounds.
- BIA-88 receives a conditional theorem and data. BIA-89 receives a proved composition law and a proved
  invariant $`m_{j}^{2} \le 2^{k - a_j}`$.

Corrections to v010 are in CORRECTIONS.md.

---

## BIA-81 — Universal exact state theorem for carry automata

**Status: PROVED** (review proof supplied; extended to all coprime (a, b)).

Let $`a, b \ge 1`$ be coprime and $`C(a,b)`$ as above.

(i) After $`n`$ digit pairs the state $`R`$ satisfies $`-b < R < a`$.

(ii) Every integer $`R`$ with $`-b < R < a`$ is reached from 0 by a word of every length $`n`$ with $`2^{n} \ge ab`$.

(iii) Consequently $`C(a,b)`$ has exactly $`a + b - 1`$ live states. Its minimal complete DFA has $`a + b`$ states
(BIA-83).

**Proof.** (i) The numbers $`X, Y`$ formed by $`n`$ digit pairs satisfy $`0 \le X, Y \le 2^{n} - 1`$, hence
$`-b(2^{n} - 1)/2^{n} \le R = (aX - bY)/2^{n} \le a(2^{n} - 1)/2^{n}`$.

(ii) Fix $`n`$ with $`L = 2^{n} \ge ab`$ and an integer $`R`$ with $`-b < R < a`$. A word with numbers $`X, Y`$ in $`[0, L)`$ and
$`aX - bY = R\cdot L`$ is read without reaching the dead state: for every $`i \le n, aX_{i} - bY_{i} \equiv aX - bY \equiv 0`$
$`\pmod{2^{i}}`$, because $`X_{i}, Y_{i}`$ are the residues of $`X, Y`$ modulo $`2^{i}`$. Its final state is $`R`$ by the definition of
the residual. So it suffices to find $`X`$ in $`[0, L)`$ with
$`aX \equiv R\cdot L \pmod{b}`$  and  $`0 \le aX - R\cdot L < bL`$,
because then $`Y = (aX - R\cdot L)/b`$ is an integer in $`[0, L)`$. The second condition says
$`X/L`$ lies in $`[R/a, (R+b)/a) \cap [0, 1)`$. Since $`-b < R < a`$ this interval has length
$`L\cdot \min ((a-R)/a, b/a) \ge L/a`$ if $`R \ge 0`$, and $`L\cdot \min (1, (R+b)/a) \ge L/a`$ if $`R < 0`$ (numerators are integers $`\ge 1`$).
So the interval for $`X`$ has length at least $`L/a \ge b`$. A half-open interval of length at least $`b`$ contains an
integer in every residue class modulo $`b`$. Because $`\gcd (a, b) = 1`$ the congruence fixes one residue class of $`X`$.

(iii) follows from (i) and (ii). ∎

**Corollaries.**

1. *Nesting step, complete relation.* For $`(a, b) = (d-1, d^{2})`$ the carry automaton has $`d^{2} + d - 2`$ live
   states and $`d^{2} + d - 1`$ states with the dead state, for every $`d \ge 2`$ and whatever the parity of $`d`$.
2. *Residual machine.* For $`d = 2^{e} t`$ the machine on $`x'`$ has exactly $`t^{2} + d - 2`$ states (the integers in
   $`(-t^{2}, d-1)`$). In particular
   - $`S(2^{e}) = 2^{e} - 1`$;
   - $`S(d) = d^{2} + d - 2`$ for odd $`d`$;
   - $`S(33) = 1{,}120`$ and $`S(65) = 4{,}288`$.

   This proves the equality that v010 BIA-80(b) observed for $`2 \le d \le 60`$, for all $`d \ge 2`$.
3. The two counts differ for even $`d`$. The residual machine does not count the $`2e`$ delay digits: for $`d = 2`$ the
   relation $`x = 4y`$ needs 4 live states, the residual machine 1.

**Evidence** (results/state_counts.csv, rows $`d = 2..60`$, 64, 65; check V1). Table-filling and Moore
minimisation agree with the formulas for all 359 coprime pairs $`1 \le a, b \le 24`$, with even and odd $`b`$.

| $`d`$ | $`t`$ | residual machine $`t^{2} + d - 2`$ | relation $`d^{2} + d - 2`$ |
|---|---|---|---|
| 2 | 1 | 1 | 4 |
| 3 | 3 | 10 | 10 |
| 4 | 1 | 3 | 18 |
| 5 | 5 | 28 | 28 |
| 6 | 3 | 13 | 40 |
| 16 | 1 | 15 | 270 |
| 33 | 33 | 1120 | 1120 |
| 64 | 1 | 63 | 4158 |
| 65 | 65 | 4288 | 4288 |

## BIA-82 — Reachability depth

**Status: PROVED** (bound and monotonicity); exact values are data.

For coprime $`a, b`$ let $`S_{n}`$ be the set of residuals reached by words of length exactly $`n`$, and
full $`= \{R : -b < R < a\}`$.

(i) $`S_{n} \subseteq S_{n+1}`$. (ii) $`S_{n} = \text{ full }`$ for every $`n \ge \lceil \log_{2} (ab)\rceil`$. (iii) Define the depth
ecc(a, b) = max over $`R`$ of the least $`n`$ with $`R`$ in $`S_{n}`$. Then $`S_{n} = \text{ full }`$ if and only if $`n \ge ecc`$, and

```math
\lceil \log_{2} (a + b - 1)\rceil \le \mathrm{ecc}(a, b) \le \lceil \log_{2} (ab)\rceil .
```

**Proof.** (i) Prepending the digit pair (0,0) to a word fixes the state 0 and leaves all later states
unchanged. (ii) is BIA-81 (ii). (iii) By (i) the layers increase, so $`S_{n}`$ is the set of residuals first reached at a depth at
most $`n`$, which gives the equivalence and the upper bound by (ii). For the lower bound let $`b`$ be odd (the residual machine): the digits of $`y`$ are
determined by the digits of x and the state, so the words reaching $`S_{n}`$ are determined by the $`2^{n}`$ possible inputs, and $`\vert S_{n} \vert \le 2^{n}`$. For
$`n = ecc`$ the layer is full, so $`2^{n} \ge a + b - 1`$. ∎

(The lower bound is claimed only for odd $`b`$.)

**Evidence** (results/reach_depth.csv; check V2). For every label $`d = 2..150`$ (149 checks, reproducing the
review's checks) and the residual machine, the layers from $`\lceil \log_{2} ((d-1)t^{2})\rceil`$ on are full, the layers
increase, and the least $`n`$ with all later layers full equals the first-reach depth. The same holds for the
carry automata of all 127 coprime pairs $`(a, b)`$ with $`a, b \le 14`$ (checked with the 4-letter alphabet, i.e. for
even $`b`$ as well). For $`d = 2..200`$ the bound $`\lceil \log_{2} ((d-1)t^{2})\rceil`$ is attained for 54 labels and is
strict for 145; the largest slack is 7, at $`d = 152`$ (bound 16, exact depth 9, states 511).

| $`d`$ | states | $`\lceil \log_{2} (A+Q-1)\rceil`$ | exact depth | $`\lceil \log_{2} (AQ)\rceil`$ |
|---|---|---|---|---|
| 3 | 10 | 4 | 5 | 5 |
| 5 | 28 | 5 | 7 | 7 |
| 7 | 54 | 6 | 7 | 9 |
| 33 | 1120 | 11 | 16 | 16 |
| 50 | 673 | 10 | 14 | 15 |
| 152 | 511 | 9 | 9 | 16 |

The exact depth is not a function of the number of states alone; its closed form is open (BIA-O21).

## BIA-83 — Minimality

**Status: PROVED.**

For coprime $`a, b`$, no two live states of $`C(a,b)`$ are equivalent, and the dead state is equivalent to no live
state. Hence $`C(a,b)`$ is minimal: its minimal complete DFA has $`a + b`$ states and its minimal partial DFA (no
dead state) has $`a + b - 1`$.

**Proof.** From the state $`R`$, the suffix of digit pairs with numbers $`(U, V)`$ and length $`m`$ is accepted
iff $`R + aU = bV`$: the state after the suffix is $`(R + aU - bV)/2^{m}`$ when all intermediate values are even, and the
word is accepted iff this equals 0. Every live $`R`$ is productive: since $`\gcd (a, b) = 1`$ choose $`U \ge 0`$ with
$`aU \equiv -R \pmod{b}`$ and $`R + aU \ge 0`$ (add multiples of b), put $`V = (R + aU)/b \ge 0`$ and take $`m`$ with $`2^{m} > \max (U, V)`$;
then the suffix is accepted. For $`R \ne R'`$, the suffix accepted from $`R`$ is rejected from $`R'`$, because
$`R' + aU - bV = R' - R \ne 0`$. Productive states differ from the dead state. ∎

This is the Myhill–Nerode argument. It covers both conventions: the residual machine ($`Q`$ odd, outputs
determined by the input) has $`t^{2} + d - 2`$ states, and no smaller deterministic machine computes the
same step with the same input convention. Delay digits and termination handling are separate conventions
that change the state count (Corollary 3 of BIA-81).

**Evidence** (check V3). Table-filling minimisation, an algorithm independent of the proof, gives
$`t^{2} + d - 1`$ classes (with the dead state) for the residual machine, $`d = 2..14`$, and $`d^{2} + d - 1`$ classes for the
relation, $`d \in \{2, 3, 4, 5, 6, 8\}`$.

## BIA-84 — Nonregularity of unrestricted binary nesting

**Status: PROVED.**

Let $`N = \{(x, y) : y \ge 1 \text{ and } y d^{2} = (d-1) x \text{ for some integer } d \ge 2\}`$, the set of elementary backward steps,
and $`\langle x, y\rangle`$ the least-significant-digit-first word of digit pairs (padded). Then the language
$`\{\langle x, y\rangle : (x, y) \text{ in } N\}`$ is not regular. It remains non-regular when x is restricted to powers of two.

**Proof.** Put $`p_{i} = (0,1)^{i}`$ and $`q_{j} = (0,0)^{j} (1,0)`$ (pairs written (x-digit, y-digit)). Then $`p_{i} q_{j}`$ is the word of
$`x = 2^{i+j}, y = 2^{i} - 1`$. If $`y d^{2} = (d-1) x`$ then, since $`\gcd (d, d-1) = 1`$, $`d^{2}`$ divides x, so $`d = 2^{e}`$ with
$`1 \le e \le (i+j)/2`$. Comparing the 2-adic valuations of $`2^{2e}(2^{i} - 1)`$ and $`(2^{e} - 1) 2^{i+j}`$
(the factors $`2^{i} - 1`$ and $`2^{e} - 1`$ are odd for $`i, e \ge 1`$) gives $`2e = i + j`$, and then $`2^{i} - 1 = 2^{e} - 1`$ gives
$`i = e = j`$. Conversely $`i = j`$ gives $`d = 2^{i}`$. So $`p_{i} q_{j}`$ is accepted iff $`i = j`$. The right congruence classes of
$`p_{1}, p_{2}`$, … are pairwise different ($`q_{i}`$ separates $`p_{i}`$ from $`p_{i'}, i \ne i'`$), so there are infinitely many
classes, and by Myhill–Nerode the language is not regular. Trailing padding (0,0) does not change the pair. ∎

By contrast, **every finite union of elementary relations is regular** (a finite union of carry automata, BIA-81;
the product automaton recognises the union). The resulting automata are small and already minimal:

| $`N`$ (labels $`d = 2..N`$) | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 20 | 30 | 40 |
|---|---|---|---|---|---|---|---|---|---|---|
| states of the union automaton | 5 | 16 | 37 | 66 | 118 | 256 | 502 | 4122 | 15974 | 32322 |

(results/union_automata.csv; the sum of the $`d^{2} + d - 2`$ of the single labels, plus one dead state, is 22,881 at $`N = 40`$, so
the union automaton has 1.41 times that many states there.)

Summary of the architecture: one label is finite-state; any fixed finite collection of labels is
finite-state; the unrestricted relation, and already its restriction to powers of two, is not. The theorem concerns
the synchronised least-significant-digit-first representation. It does not exclude other encodings, more
powerful automata, or algorithms that decide admissibility.

**Evidence** (check V4). The words $`p_{i} q_{j}`$ decode to $`(2^{i+j}, 2^{i} - 1)`$ and are admissible exactly for
$`i = j`$, for all $`1 \le i, j \le 64`$ (results/nonregular_words.csv shows $`i, j \le 12`$).

## BIA-85 — Finite-resolution lower bound

**Status: PROVED.**

A deterministic automaton that decides correctly the membership of every digit-pair word of length at most
$`2J + 1`$ in the nesting language has at least $`J`$ states.

**Proof.** For $`1 \le i \le J`$ the words $`p_{i} q_{i}`$ (length $`2i + 1 \le 2J + 1`$) are accepted and the words $`p_{i'} q_{i}`$
($`i' \ne i, i' \le J`$, length $`i' + i + 1 \le 2J + 1`$) are rejected (BIA-84). If $`p_{i}`$ and $`p_{i'}`$ led to the same state, the
automaton would give the same answer on $`p_{i} q_{i}`$ and $`p_{i'} q_{i}`$. So the prefixes $`p_{1}`$, …, $`p_{J}`$ reach $`J`$ different states. ∎

This is a lower bound, not claimed to be sharp. The union data above show that the labels up to $`N`$ alone
already require tens of thousands of states at $`N = 40`$.

**Evidence** (check V4): pairwise separation of $`p_{1}..p_{40}`$ by words of length at most 81.

## BIA-86 — Growing-alphabet content suppression

**Status: PROVED** (explicit bound; asymptotic order $`O(k \log \log k / \log k)`$ for the cutoff $`m = k`$).

For a history of $`2^{k}`$ let $`C_{m}`$ be the vector of the multiplicities of the labels 2, …, $`m`$, and put
$`s = \lfloor \sqrt{k}\rfloor`$ and $`J = \lfloor k / \log_{2} (s+1)\rfloor`$. Then for every $`m \ge s`$

```math
H(C_{m}) \le (s - 1) \log_{2} (\lfloor k/2\rfloor + 1) + \log_{2} \binom{m - s + J}{J}.
```

If $`m(k) \le k^{1+o(1)}`$, then $`H(C_{m(k)}) = o(k)`$. Since $`H(W)`$ grows linearly in $`k`$ (v005),
$`H(C_{m(k)})/H(W) \to 0`$. For $`m = k`$: $`H(C_{k}) = O(k \log \log k / \log k)`$.

**Proof.** The magnitude cost of a step is $`c(d) = \log_{2} (d^{2}/(d-1)) \ge 2`$, and for a history of $`2^{k}`$ the product
of the $`d_{i}^{2}/(d_{i} - 1)`$ equals $`2^{k}/x_{\mathrm{final}}`$, so the costs add to at most $`k`$. Hence $`\ell \le k/2`$, and because
$`d^{2}/(d-1) > d`$, also $`\sum \log_{2} d_{i} < k`$.
*Small labels.* Each multiplicity of a label 2..s is at most $`\ell \le k/2`$, so these multiplicities take at most
$`(\lfloor k/2\rfloor + 1)^{s-1}`$ values.
*Large labels.* A label $`d > s`$ costs $`\log_{2} d \ge \log_{2} (s+1)`$ of the budget $`\sum \log_{2} d_{i} < k`$, so the labels
$`s < d \le m`$ occur at most $`J`$ times in total. The number of multiplicity vectors on $`m - s`$ labels with sum at most $`J`$ is
$`\binom{m - s + J}{J}`$. The entropy of $`C_{m}`$ is at most the logarithm of the number of values of the pair. Using
$`\log_{2} \binom{n}{J} \le J \log_{2} (e n / J)`$ with $`n = m - s + J`$: for $`m \le k^{1+\varepsilon_k}, J \approx 2k / \log_{2} k`$ and
$`n/J \le k^{\varepsilon_k} \log_{2} k`$, so the bound is $`O(k (\varepsilon_{k} \log_{2} k + \log \log k)/\log k) = o(k)`$ if $`\varepsilon_{k} \log_{2} k = o(\log k)`$. ∎

The method stops exactly at $`m = k^{c}, c > 1`$: then the bound is of order $`k`$, and nothing is claimed beyond $`k^{1+o(1)}`$.

**Evidence** (results/growing_alphabet.csv, results/alphabet_bound_asymptotic.csv; checks V7, V8).
The decay is slow. The explicit bound divided by $`k`$ is 1.036 at $`k = 10^{3}`$, 0.503 at $`10^{6}`$, 0.291 at $`10^{12}`$ and
0.142 at $`10^{30}`$ (compare $`\log_{2} \log_{2} k / \log_{2} k = 0.067`$ at $`10^{30}`$). For $`k \le 40`$ the bound exceeds $`H(W)`$ and is
only a consistency check; the measured values are:

| $`k`$ | $`H(W)`$ | $`H(C_{k})`$ | explicit bound on $`H(C_{k})`$ | $`H(L_{k})`$ | $`H(C_{k})/H(W)`$ | $`H(L_{k})/H(W)`$ | $`B_{k}/k`$ |
|---|---|---|---|---|---|---|---|
| 8 | 4.087 | 3.455 | 11.174 | 0.323 | 0.8452 | 0.0790 | 0.0294 |
| 16 | 9.264 | 6.239 | 23.690 | 0.634 | 0.6734 | 0.0684 | 0.0328 |
| 24 | 15.639 | 8.832 | 35.942 | 1.091 | 0.5648 | 0.0698 | 0.0439 |
| 32 | 22.821 | 10.977 | 48.215 | 1.107 | 0.4810 | 0.0485 | 0.0430 |
| 40 | 30.487 | 12.883 | 60.773 | 1.306 | 0.4226 | 0.0428 | 0.0472 |

Reading for v010 BIA-79: the positive-constant scenario for the tail share $`H(M\mid C)/H(W)`$ (labels $`\ge 7`$) cannot come from
labels up to $`k^{1+o(1)}`$. At $`k = 40`$ nearly all of $`H(M)`$ lies in labels up to $`k`$ (H(C_k)/H(W) = 0.4226,
$`H(M)/H(W) = 0.4242`$) while labels above $`k`$ carry only $`H(L_{k})/H(W) = 0.0428`$, a quantity that decreases for $`k \ge 20`$.
The slow decay of the first quantity is what the data of v010 could not distinguish from a constant.

## BIA-87 — Large-label magnitude-budget entropy bound

**Status: PROVED.**

Let $`L_{k}`$ be the multiset of the labels $`d > k`$ of a history of $`2^{k}`$, and
$`B_{k} = E[\sum_{d_i > k} \log_{2} d_{i}]`$ (uniform law on histories). Then, with $`u = 1 + 1/\log_{2} k`$ and
$`Z = \sum_{d > k} d^{-u}`$,

```math
H(L_{k}) \le \log_{2} (J_{k} + 1) + u\cdot B_{k} + E[n_{k}]\cdot \log_{2} Z,
```

where $`n_{k}`$ is the number of labels $`d > k`$ in the history and $`J_{k} = \lfloor k/\log_{2} (k+1)\rfloor \ge n_{k}`$. Consequently

```math
H(M_{k}) \le H(C_{k}) + H(L_{k}) \le B_{k} + O(k \log \log k / \log k),
```

and so $`**B_{k} = o(k)`$ implies $`H(M_{k})/H(W_{k}) \to 0`$.**

**Proof.** Every label $`d > k`$ costs $`\log_{2} d \ge \log_{2} (k+1)`$ of the budget $`\sum \log_{2} d_{i} < k`$, so $`n_{k} \le J_{k}`$. Let $`q`$ be the
following sub-probability on pairs ($`n`$, sorted list of $`n`$ labels larger than k), $`0 \le n \le J_{k}`$:
$`q = (J_{k} + 1)^{-1} \prod_{i} d_{i}^{-u}/Z`$. Its total mass is at most 1, because a sorted list is one of the ordered
tuples, and the ordered tuples of length $`n`$ carry the mass $`1/(J_{k} + 1)`$ under the product measure. By Gibbs' inequality
$`H(L_{k}) \le E[-\log_{2} q] = \log_{2} (J_{k} + 1) + u E[\sum \log_{2} d_{i}] + E[n_{k}] \log_{2} Z`$.
Orders of magnitude: $`Z \le \int_{k}^\infty x^{-u} dx = k^{1-u}/(u - 1) = (\log_{2} k)/2`$, because $`k^{1-u} = 2^{-1}`$; so
$`E[n_{k}] \log_{2} Z \le (k/\log_{2} (k+1)) \log_{2} \log_{2} k`$, and $`u B_{k} = B_{k} + B_{k}/\log_{2} k \le B_{k} + k/\log_{2} k`$. Finally
$`H(M_{k}) \le H(C_{k}, L_{k}) \le H(C_{k}) + H(L_{k})`$, and BIA-86 with $`m = k`$ bounds $`H(C_{k})`$. ∎

**Evidence** (results/growing_alphabet.csv; check V8). The inequality $`H(L_{k}) \le \log_{2} (J_{k}+1) + u B_{k} + E[n_{k}] \log_{2} Z`$
holds in every row $`k = 4..40`$ (at $`k = 40`$: $`H(L_{k}) = 1.306`$ and the bound is 5.683; $`B_{k}/k = 0.0472`$), as does $`H(M) \le H(C_{k}) + H(L_{k})`$.

## BIA-88 — Concentration of large-label resource consumption

**Status: OPEN** (conditional theorem; data).

By BIA-87, BIA-O15 reduces to the question whether $`B_{k} = o(k)`$.

*Conditional theorem.* Suppose that there are $`C`$ and $`\delta > 0`$ such that for all $`k`$ and all $`K \ge 2`$ the expected number
$`N_{K}`$ of labels larger than $`K`$ in a history of $`2^{k}`$ satisfies $`E[N_{K}] \le C k K^{-\delta}`$. Then
$`B_{k} \le C' k^{1-\delta} \log k = o(k)`$ and $`H(M_{k})/H(W_{k}) \to 0`$.

*Proof.* Split $`d_{i} > k`$ into dyadic ranges $`2^{j} k < d \le 2^{j+1}k`$. $`B_{k} \le \sum_{j \ge 0} (j + 1 + \log_{2} k)\cdot C k (2^{j} k)^{-\delta}`$
$`= O(k^{1-\delta} \log k)`$. ∎

The hypothesis is not proved. The natural route bounds the probability of a first step $`d`$ by $`F(x')/F(x)`$ for the
resulting state $`x'`$, and so needs upper and lower bounds for $`F`$ that match up to a factor below $`2^{o(k)}`$; the known
bounds of the entropy rate (BIA-O8: $`\lambda`$ between 2.11 and 2.9221) differ by an exponential factor in $`k`$.

**Evidence** (results/large_label_budget.csv, results/tail_density.csv, results/label_density.csv; check V9).
Share of the budget $`\sum \log_{2} (d^{2}/(d-1))`$ (which adds to $`k - \log_{2} x_{\mathrm{final}}`$) used by large labels:

| $`k`$ | labels $`> 6`$ | labels $`> 10`$ | labels $`> 20`$ | labels $`> 40`$ | labels $`> k`$ |
|---|---|---|---|---|---|
| 8 | 0.1005 | 0.0301 | 0.0000 | 0.0000 | 0.0301 |
| 16 | 0.1808 | 0.1029 | 0.0330 | 0.0194 | 0.0330 |
| 24 | 0.2754 | 0.1497 | 0.0494 | 0.0317 | 0.0441 |
| 32 | 0.3271 | 0.1807 | 0.0647 | 0.0416 | 0.0432 |
| 40 | 0.3620 | 0.1998 | 0.0755 | 0.0474 | 0.0474 |

The share of labels $`> 6`$ rises with $`k`$ (it is not asymptotically small for a fixed cutoff, as expected: it is the
density of labels 7, 8, … in the typical history). The share of labels $`> k`$ does not decay between $`k = 8`$
and 40: it fluctuates between 0.030 and 0.047. This does not decide $`B_{k} = o(k)`$: the label
densities are strongly non-monotone (at $`k = 40`$: $`d = 16`$ has density 0.0264 per unit of $`k, d = 32`$ only 0.0006, $`d = 64 0.0069`$),
so the cutoff $`k = 40`$ gives no simple extrapolation. The expected number of
labels above $`K`$ per unit of $`k`$, at $`k = 40`$, is $`0.0536 (K = 8)`$, 0.0142 (16), 0.0083 (32), $`4.5\cdot 10^{-4} (64)`$,
$`1.9\cdot 10^{-4} (128)`$, $`3.6\cdot 10^{-5} (256)`$, $`1.0\cdot 10^{-5} (1024)`$. Between $`K = 64`$ and $`K = 256`$ this corresponds to a local
tail exponent $`\log (12.4)/\log 4 = 1.8`$, in favour of the hypothesis (a finite-size observation, not a proof).

## BIA-89 — Intrinsic composition of binary nesting transducers

**Status: INVESTIGATION** (the composition law and the size invariant are proved).

*Composition law.* The first $`j`$ steps of a history of $`2^{k}`$ from the state $`x_{0} = 2^{k}`$ to $`x_{j} = 2^{a_j} m_{j}`$ are one linear map:
$`x \mapsto x \cdot x_{j} / 2^{k}`$, i.e. delete $`s_{j} = k - a_{j}`$ trailing digits (they must be 0) and multiply by the odd number $`m_{j}`$.
Its residual machine is the carry automaton of $`y = m_{j} x' (a = m_{j}, b = 1)`$, with **exactly $`m_{j}`$ states** by BIA-81.
The complete relation, including the delay, has $`m_{j} + 2^{s_j} - 1`$ live states. The product of the machines
of the single steps has $`\prod_{i} (t_{i}^{2} + d_{i} - 2)`$ states (reachable pairs may be fewer).

*Size invariant.* For every history of $`2^{k}`$ and every $`j, **m_{j}^{2} \le 2^{k - a_j}`$**, hence
$`m_{j} < 2^{k/2}`$ for $`k \ge 1`$.
Proof by induction on the invariant $`m \le 2^{(k-a)/2}`$, which holds at $`x_{0} = 2^{k} (m = 1, a = k)`$. Let the step be $`d = 2^{e} t`$:
- $`e \ge 1`$ (d even): $`d - 1`$ is odd, $`a' = a - 2e`$ and $`m' = m (d-1)/t^{2} \le m\cdot 2^{e}`$, so
  $`m' \le 2^{(k-a)/2 + e} = 2^{(k-a')/2}`$;
- $`e = 0`$ (d = t odd, $`d \ge 3`$): with $`v = v_{2}(d-1) \ge 1`$ we have $`a' = a + v`$ and $`m' = m\cdot ((d-1)/2^{v})/d^{2}`$. Since
  $`(d-1)/d^{2} < 1`$, $`m' < m 2^{-v} \le m 2^{-v/2} \le 2^{(k-a-v)/2} = 2^{(k-a')/2}`$. ∎

The bound is nearly attained at the first step $`d = 2^{j}`$ from $`2^{k}`$ with $`k = 2j`$, which gives $`m_{1} = 2^{j} - 1`$ and
$`a_{1} = 0`$, so $`m_{1}^{2}`$ is just below $`2^{k - a_1} = 2^{2j}`$. Hence $`m_{j} < 2^{k/2}`$ for $`k \ge 1`$.

So along any history the complexity of the composite stays below $`2^{k/2}`$ for any number of steps, while the
product of the single-step sizes grows with the length. The profile along the complete history ending at 1 starts and ends with the
trivial one-state machine $`(m_{0} = m_\ell = 1)`$.

**Evidence** (results/composition_profile.csv, $`k \le 24`$; check V10).
For all 11,809 histories with $`k \le 20`$ the product $`\prod (d_{i} - 1)/d_{i}^{2}`$ equals $`x_{j}/2^{k}`$ exactly and $`m_{j}^{2} \le 2^{k - a_j}`$; the
maximum of $`\log_{2} m_{j} / k`$ is 0.4999 at $`k = 20`$ (limit 1/2).

| $`k`$ | histories | mean $`\log_{2} (\max m_{j})/k`$ | max $`\log_{2} (\max m_{j})/k`$ | mean $`\log_{2} (\text{product of step sizes})/k`$ |
|---|---|---|---|---|
| 8 | 17 | 0.2072 | 0.4884 | 0.2316 |
| 12 | 91 | 0.2579 | 0.4981 | 0.3461 |
| 16 | 615 | 0.2790 | 0.4996 | 0.4465 |
| 20 | 5128 | 0.2872 | 0.4999 | 0.5369 |
| 24 | 51013 | 0.2894 | 0.5000 | 0.6083 |

Open (BIA-O22): the distribution of the profile maximum, the relation of the profile to the nonregular
collective structure (BIA-84), and whether the complexity profile of a typical history is governed by a few of its labels.

---

## Open problems

- **BIA-O8** (v004): the value of $`\lambda`$, $`2.11 \le \lambda \le 2.9221`$.
- **BIA-O9** (v005): $`\lambda = \sup_{B} \beta^{*}(B)`$?
- **BIA-O11 / BIA-55** (v006, v007): the shallow endpoint of the spectrum.
- **BIA-56** (v007): unique typical depth.
- **BIA-O12** (v006): depth-weighted certificates.
- **BIA-O15** (v008): reduced by BIA-86 and BIA-87 to BIA-88: $`B_{k} = o(k)`$ suffices for $`H(M_{k})/H(W_{k}) \to 0`$.
- **BIA-O16** (v008): the fixed-defect generating function.
- **BIA-O18** (v009): the limit of $`S_{r}(\ell )/(\mathrm{FC}(r) C(\ell , 3r))`$ along rays.
- **BIA-O19** (v010): the coefficient of $`\eta^{e_7}`$ in $`s - M`$.
- **BIA-O21.** A closed form of the exact reachability depth ecc(a, b) (BIA-82).
- **BIA-O22.** The distribution of the composition profile (BIA-89) and its link to BIA-84.
- **BIA-O23.** The minimal size of an automaton correct on all words of length at most $`2J + 1`$ (BIA-85): the
  lower bound $`J`$ is probably far from the truth.
- **BIA-O6, BIA-O7** (local fields): deferred.

BIA-81 to BIA-89 use classical tools: Myhill–Nerode, Moore minimisation, Mealy machines, Gibbs' inequality, stars-and-bars counting,
Stormer's theorem in Lehmer's form. Their literature priority has not been investigated.
