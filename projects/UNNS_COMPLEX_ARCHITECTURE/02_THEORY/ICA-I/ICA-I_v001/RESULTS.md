# ICA-I v001 — Results

UNNS Research Collective

## Principal results

1. **The elementary Gaussian architecture has exactly the dihedral symmetry** (T17). Two nonzero Gaussian integers have the same structural identity only if they are associates or conjugate associates.
2. **Identity is first-order up to symmetry** (T18). Every orbit is first-order definable in the unlabelled graph; naming $1$ and $i$ makes every Gaussian integer definable.
3. **Universal accessibility persists for every exponent** (T07). The unit history $1 \rightsquigarrow i$ has length $2k-1$.
4. **Accessibility is constructive and short** (T08): linear in the norm.
5. **Order depends on the grammar; information depends on the level of access** (T13, T19–T22).

## Answers to the central question

| Property | Intrinsic to nesting | Depends on grammar | Depends on level of access |
|---|---|---|---|
| Scaling of histories | yes | — | — |
| Order or recurrence | — | yes (T07, T19–T22) | — |
| Symmetry | — | $D_4$ (T17) against $\mathrm{Sym}(P)$ (T05) | all permutations under reachability (T13) |
| Arithmetic identity | — | complete up to $D_4$ with all labels; only radial with positive labels | lost under reachability |

## Acceptance checklist

| Criterion | Result |
|---|---|
| Baseline complex propositions audited and proved | met (T01–T06); one example corrected (R01) |
| Primitive-direction decomposition | met (T04), with weak components settled |
| Universal Gaussian accessibility or obstruction | met (T07), every $k$ |
| Constructive accessibility with exact replay | met (T08, `histories.py`) |
| Degree formulas established and independently verified | met (T10, V03) |
| Intrinsic recognition of units and primes | met (T11) |
| Dihedral automorphism subgroup | met (T02), and the full group (T17) |
| Information loss under reachability | met (T13) |
| Restricted-grammar and higher-exponent results | met (T19–T22, T07, T10) |
| Independent verification, register, reproducibility | met (`verify.py`, this register, checksums) |

## Computed data

- `outputs/degrees.csv` — degrees on one symmetry sector, norm at most 100.
- `outputs/history_lengths.csv` — exact shortest and constructive history lengths, norm at most 50.
- `outputs/degree_collisions.csv` — exponent patterns sharing both degree counts.
- `outputs/forced_closure.csv` — forced-vertex closure for $k=2,3,4$.
- `outputs/rigidity_base_certificate.json` — the base case of T17.
