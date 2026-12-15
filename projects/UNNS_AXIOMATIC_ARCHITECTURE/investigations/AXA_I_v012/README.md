# AXA-I v012 — Transcendence thresholds, arbitrary schedules and recoverable information

Authorship: UNNS Research Collective.

v001 to v011 are frozen and unchanged. v012 asks how the continuation rule of an indefinitely extended nesting history decides the arithmetic nature of its normalized limit, whether arbitrary integer labels can be used, and what finitely many or all degrees of nesting can recover.

## Principal results

- **Threshold (T81, T82).** $`\limsup a_{m+1}/s_m>1`$ implies transcendence (Ridout); the constant $`1`$ is sharp. The growth coordinate $`\Theta_m=\log N_{m+1}/\log A_m`$ is the approximation exponent of the partial products.
- **Dichotomy (T83).** For $`N_{m+1}=A_m^{c_m}`$: rational iff $`c_m=1`$ eventually; otherwise transcendental. $`c=1`$ gives $`3`$, every $`c\ge2`$ a transcendental number.
- **Slow growth (T84).** $`\prod(1+q^n)`$ is transcendental for algebraic $`q`$ (modular invariant); $`N_{j+1}=bN_j`$ has a transcendental limit.
- **Arbitrary labels (T85, T86).** Every divisor is reachable; every sequence of positive-integer labels is the active part of one admissible history, with normalized state $`Q_m^k`$.
- **Information (T87 to T89).** Two consecutive labelled degrees encode the field operations; no finite family of degrees sees the limit's nature; all degrees together recover the schedule.
- **Corrected:** v011 CORRECTIONS item 5 (Gaussian row) in part; v011 T75, T78, T80 qualified. **Open:** O45 (partly resolved), O46, O48, O49, O50.

## Reproduce

```text
RUN_AXA.bat            (or: python scripts/run_axa12.py  then  python scripts/verify_axa12.py)
```

Generator about 3 seconds; verifier about 20 seconds (most of it hashing the sibling releases for V0); standard library only. Status: verifier 20/20 PASS.

## Contents

REGISTER.md · CORRECTIONS.md · RELEASE_NOTES.md · SOURCE_PROVENANCE.md · MANIFEST.json · scripts/ · results/

Illustrative examples are methodology, not novelty claims; theorem identifiers are provisional (AXA-O13).
