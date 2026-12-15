# AXA-I v012 — Release notes

Authorship: UNNS Research Collective. Date: 2026-12-15. Frozen predecessors: v001 to v011 (unchanged).

## What this release does

Consolidates the two independent reviews of v011 into "Transcendence thresholds, arbitrary schedules and recoverable information".

1. **Dyadic transcendence threshold (T81).** $`\limsup a_{m+1}/s_m>1`$ implies a transcendental normalized limit (Ridout's theorem, because every denominator is a power of $`2`$); the constant $`1`$ is sharp (squaring schedule, limit $`2`$).
2. **Growth coordinate (T82).** $`\Theta_m=\log N_{m+1}/\log A_m`$ equals the approximation exponent of the partial products up to $`O(1/s_m)`$; algebraic limits force $`\limsup\Theta_m\le1`$.
3. **Exact dichotomy for $`N_{m+1}=A_m^{c_m}`$ (T83).** Rational iff $`c_m=1`$ eventually, transcendental otherwise; for constant $`c`$, the limit is $`3`$ for $`c=1`$ and transcendental for every $`c\ge2`$. The rational-to-transcendental transition is controlled by one integer of the continuation rule.
4. **Consecutive amplification (T84).** $`\prod(1+q^n)`$ is transcendental for algebraic $`q`$ (modular $`j`$-invariant; classical input); the slow rules $`N_{j+1}=bN_j`$ have transcendental limits, so growth speed alone does not decide.
5. **Divisibility reachability and schedule embedding (T85, T86).** Every divisor can be prepared; every sequence of positive-integer labels is the active part of one admissible history, with normalized state exactly $`Q_m^k`$ relative to the padding.
6. **Information (T87 to T89).** Two consecutive labelled degrees encode the field operations (encoding faithfulness, not intrinsic detection); no finite family of degrees separates rational from transcendental limits; the complete family recovers the schedule.

## Corrections

v011 CORRECTIONS item 5 (Gaussian row) is withdrawn in part: the preservation criterion is v008 T59(c). v011 T75(1) (exponent), T78 Reading (reals greater than $`1`$; terminating expansions) and T80 (synchronized stages) are qualified. A proof referred to by one review (group completion, O41) was not supplied and is not registered. See CORRECTIONS.md.

## Verification

- Generator `scripts/run_axa12.py` (about 3 s) writes `results/summary.json` and the CSV tables.
- Independent verifier `scripts/verify_axa12.py` (about 20 s, most of it the sibling-manifest hashing; own series arithmetic, own divisibility algorithm, own greedy expansion, own field classes): **20/20 PASS**, including V0 (frozen manifests v002 to v011 byte-identical when the sibling releases are present).
- Inherited, NOT_RERUN: v011 T74 to T80, v010 T67 to T69, AXA-T46, IAS-I v002.

## Honest scope

- The theorems are proofs; the finite computations check exact identities, explicit histories at finitely many stages and witness inequalities, not the limit statements.
- Transcendence rests on Ridout's theorem (T81, T83) and on the Mahler–Manin theorem (T84); both are classical external inputs, cited, not re-proved. The $`\sinh(\pi)/\pi`$ example rests on Nesterenko's 1996 theorem (cited, only in an example).
- T87 is an encoding statement for labelled families; the intrinsic form of AXA-O46 stays open. The marking of active steps in T86 is information supplied by the construction (AXA-O49).
- Not decided: $`a_j=j^2`$ and other schedules not covered by T81, T83, T84 (AXA-O45); the profiles of $`\Theta_m`$ below $`1`$ (AXA-O50).
- Novelty is not assessed.

## Suggested next steps

(a) Consolidation into the monograph: the transcendental investigation of v011 and v012 forms a self-contained part (finite closure, field extensions, normalized limits, thresholds, representation blindness). (b) AXA-O45/O50: schedules below the threshold, e.g. $`\prod(1+2^{-j^2})`$. (c) AXA-O48/O49: axioms of limits and intrinsic normalization. (d) The v010 open problems O41 to O44 (global rings), including the proof referred to in CORRECTIONS.md item 9, if supplied.
