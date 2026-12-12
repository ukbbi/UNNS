# BIA-I v011 — Binary automata, computational boundaries and information accessibility

Eleventh research release of UNNS_BINARY_ARCHITECTURE. After the entropy programme of v005 to v010, v011 asks what
kind of computation a nesting step is, where finite-state computation ends, and where the remaining uncertainty of
the generative information can sit.

Answers:

- **Exact size of the elementary step.** The carry automaton of any relation $`b\cdot y = a\cdot x`$ with coprime $`a, b`$ has exactly
  $`a + b - 1`$ live states, all reachable and pairwise different (BIA-81, BIA-83). The nesting step $`d`$ has
  $`d^{2} + d - 2`$ live states; its residual machine has $`t^{2} + d - 2`$ (odd part t), for example 1,120 states for $`d = 33`$.
- **Depth.** Every state is reached in exactly $`n`$ steps for all $`n \ge \lceil \log_{2} (ab)\rceil`$. The exact depth equals the first-reach depth
  (BIA-82); the bound is attained for 54 of the labels $`d \le 200`$.
- **Boundary of finite-state computation.** One label, and any finite set of labels, is finite-state; the unrestricted
  nesting relation is not, already for powers of two (BIA-84). A deterministic automaton correct on words of length at
  most $`2J + 1`$ needs at least $`J`$ states (BIA-85).
- **Content entropy.** The multiplicities of all labels up to $`k^{1+o(1)}`$ carry a vanishing share of the history
  entropy, with explicit bound (BIA-86). The full label multiset has entropy at most $`B_{k} + O(k \log \log k / \log k)`$,
  where $`B_{k}`$ is the expected budget used by labels above $`k`$ (BIA-87). BIA-O15 is reduced to $`B_{k} = o(k)`$, which is open
  (BIA-88).
- **Composition.** The first $`j`$ steps of a history from $`2^{k}`$ compose to a shift and a multiplication by the odd part $`m_{j}`$ of
  the state, a machine with $`m_{j}`$ states, and $`m_{j}^{2} \le 2^{k - a_j}`$ (BIA-89).

Run with Python $`3.10+`$ from this folder. It needs only the standard library and reads the sibling folders BIA_I_v001 and
v004 to v010. The generator takes about one minute and the verifier a few seconds:

    python scripts/run_bia11.py
    python scripts/verify_bia11.py

Or double-click RUN_BIA.bat on Windows.

## Files

- REGISTER.md: BIA-81 to BIA-89 with proofs; open problems.
- CORRECTIONS.md: corrections to v010 and the review's statements as adopted.
- scripts/bia11_common.py: carry automata, minimisation, reachability depth, nesting words, Lehmer's method, explicit bounds.
- scripts/run_bia11.py, scripts/verify_bia11.py: generator and checks V1–V11.
- scripts/make_report.py: builds reports/RESULTS.md from results/.
- results/:
  - state_counts.csv
  - reach_depth.csv
  - union_automata.csv
  - nonregular_words.csv
  - stormer_lehmer.csv
  - growing_alphabet.csv
  - alphabet_bound_asymptotic.csv
  - large_label_budget.csv
  - label_density.csv
  - tail_density.csv
  - composition_profile.csv
  - summary.json
  - verification.json
- reports/RESULTS.md: tables.
- SOURCE_PROVENANCE.md: inputs and classical references.
- MANIFEST.json: SHA-256 of every file, with the v001 to v010 manifest hashes.
