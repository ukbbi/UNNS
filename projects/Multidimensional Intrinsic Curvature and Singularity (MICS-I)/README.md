# MICS-I: Multidimensional Intrinsic Curvature and Singularity

**UNNS Research Collective.** Versions 001 to 012.1, December 2026. Version 012.1 is the completed research baseline.

A finite set of weighted points in R<sup>r</sup> defines an exponential family with a Fisher metric. Its curvature operator R is normalised so that a simplex has sectional curvature 1/4. A configuration is *regular* if the excess F = ‖R − 1/4‖ stays bounded and *singular* otherwise. MICS-I asks which configurations nested number sequences generate, when they are regular, and how fast the singular ones blow up.

## Start here

| Read | File |
|---|---|
| Consolidated account of the whole line | [mics_i_v0121.pdf](MICS-I_v012.1/mics_i_v0121.pdf) |
| Every statement with status, weight scope and dependencies | [THEOREM_REGISTER.md](MICS-I_v012.1/THEOREM_REGISTER.md) |
| Changes and corrections relative to version 012 | [CHANGES_FROM_v012.md](MICS-I_v012.1/CHANGES_FROM_v012.md) |
| What was verified, and what is read from stored runs | [VERIFICATION_v0121.md](MICS-I_v012.1/VERIFICATION_v0121.md) |
| Sources and checksums | [PROVENANCE.md](MICS-I_v012.1/PROVENANCE.md) |
| When the lower bound on q\* is attained | [EQUALITY_THEOREM.md](EQUALITY_THEOREM.md) |

Earlier versions contain statements that were later sharpened, corrected or withdrawn. Check the register before citing them.

## Main results

- **Tail law.** For each unbounded observable (operator norm, Ricci tensor, scalar curvature), Vol{F > T} = (C + o(1))·T<sup>−q</sup>·(log T)<sup>k−1</sup> with C > 0. For the operator norm the critical exponent q\* exceeds 1 for every singular configuration with positive weights.
- **Arithmetic generation.** Integer nesting labels give vertex configurations only, with no three points on a line.
- **Regular simple polytopes.** For the vertex set of a simple polytope, regularity does not depend on the positive weights. It holds exactly when, in every two-face, the triangles of consecutive vertices have equal area.
- **One dependent direction.** For r independent binary choices and one further displacement d, the operator-norm threshold q\*(d) is the minimum of V/ρ over the vertices of explicit polytopes. It is the same for all positive factorized weights and rational for integer d.
- **Classification of that family.** Regular with at most one nonzero entry of d, or with two nonzero entries of absolute values (1,1) or (1,2). Singular with three or more, with 1 < q\* ≤ 3/2.
- **Lower bound.** For singular integer members, q\* ≥ 1 + 1/(2A) with A = max |d<sub>i</sub>|. In particular q\* = 1 + 1/(2M) for d = (1,1,M,0,…).
- **When the bound is attained.** List the absolute values of the nonzero entries of d, add one extra entry 1, and remove one largest entry of d. Equality holds exactly when three of the remaining entries have a signed sum equal to ±1. With three nonzero entries a ≤ b ≤ c this means b − a = 0 or 2. Version 012.1 proves a sufficient condition; the full criterion is proved in [EQUALITY_THEOREM.md](EQUALITY_THEOREM.md).
- **Thresholds below the tube bounds.** d = (2,3,6) gives q\* = 11/10 and d = (4,7,10,20) gives q\* = 41/40, which disproves the conjecture of version 012.
- **Histories decide the regime.** Two block grammars with the same labels, block length, endpoints and minimum starting state, but with 8 and 77 legal words, are respectively regular and singular with q\* = 2.

Every threshold above is for the operator norm unless stated.

## Further mathematical directions

Realizing the constructions by single labels, not composite words, is open. So are a closed form for q\* beyond the equality case, the logarithmic multiplicity k and the Ricci and scalar thresholds for dependent directions, and whether bounded curvature forces simplicity in rank three. The record discusses these with the attempts made.

## Layout

| Folders | Subject |
|---|---|
| `MICS-I_v001`, `v001.1` | Pyramid law, first higher-rank tail analysis |
| `MICS-I_v002`, `v002.1` | Multiple arithmetic relations, stratified singularities |
| `MICS-I_v003`, `v003.1` | Curvature tails, critical moments, distance laws, scalar and Ricci information |
| `MICS-I_v004`, `v004.1` | Nesting realizability, planar four-point law, censuses |
| `MICS-I_v005` | Rational labels: dependent simplex prisms in every rank |
| `MICS-I_v006` to `v007.1` | Fixed-ratio orbits, integer parallelograms, regular rank-three polytopes |
| `MICS-I_v008`, `v008.1` | Perfect-power ratios, hexagon obstructions, a twenty-vertex polytope |
| `MICS-I_v009`, `v009.1` | Bounded curvature of simple polytopes in every rank |
| `MICS-I_v010` | Block grammars, minimal block length, minimal starting state |
| `MICS-I_v011` | Composition, repetition, classification of regular and singular geometries |
| `MICS-I_v012`, `v012.1` | Synthesis, dependent-direction family, exact thresholds |

Folders ending in `.1` are revisions that correct or extend the version before them. `v004.1` includes a short corrections record.

Register status labels: PROVED, PROVED-CONDITIONAL, FINITE-EXACT (exact over a stated finite set), NUMERICAL, CONJECTURE, SUPERSEDED, DEFINITION.

## Reproducing the checks

The release check of version 012.1 needs Python 3.9 or later with SymPy, NumPy, SciPy, mpmath and Matplotlib, and takes about two minutes:

```
cd MICS-I_v012.1/code
python3 verify_v0121.py
```

It reports 104 checks. Long runs of earlier versions are not repeated; they are read from `data/`.

`SHA256SUMS.txt` in this folder lists a checksum for every file (`sha256sum -c SHA256SUMS.txt`). Each version folder keeps its own list. The list in `MICS-I_v006` has Windows line endings: use `tr -d '\r' < SHA256SUMS.txt | sha256sum -c -`.

The release archives named in the `PROVENANCE.md` files are not stored here; their hashes refer to the archives as released. In ten scripts of this copy a word list of the release check was shortened or a local path made relative, and the checksum lists of those folders were updated. Two Markdown files (`MICS-I_v007.1/VERIFICATION.md` and `MICS-I_v012.1/REVIEW_CORRECTIONS_v0121.md`) differ only by escape characters that make GitHub display their formulas; their lists were updated too.

## Notes on version 012.1

- Observation 12.17: the exact threshold lies strictly below β(d) in eight of the nine directions listed, not seven.
- `VERIFICATION_v0121.md` calls the value 11/10 not formula-derived. The exact threshold theorem (12.16) does give it.
- `verify_v0121.py --circuit` adds one check but still compares the total with 104, so the count check fails with that option.
- Corollary 12.20 and Observation 12.21 leave the converse of the equality condition open. [EQUALITY_THEOREM.md](EQUALITY_THEOREM.md) settles it.

## Related projects

[Arithmetic Singularities and Curvature Integrability](../Arithmetic_Singularities_and_Curvature_Integrability/) (ASCI-I) and [Generative Connection and Curvature](../UNNS%20Generative%20Connection%20and%20Curvature/).
