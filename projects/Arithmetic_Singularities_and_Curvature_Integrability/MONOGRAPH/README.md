# The Arithmetic of Singularity

**Curvature, Integrability and Realizability in Nested Number Sequences**

**UNNS Research Collective.** Version 1.0, December 2026. 4 parts, 18 chapters, 294 pages.

In the UNNS Substrate, finite families of nesting sequences carry intrinsic Riemannian geometries: the growth of their histories defines a metric, and the arithmetic relations among their block compositions shape its curvature. This monograph studies the singularities of the planar geometries so generated.

## Main results

- On every singular planar sector, the area on which the absolute curvature exceeds a level obeys a power law, with an explicit critical exponent q\* and at most one logarithm.
- The exponent Γ\* of the fastest divergence of curvature in the intrinsic distance to the boundary is determined, and 2/(2q\* − 1) ≤ Γ\* ≤ 2 always.
- Curvature is bounded under arithmetic conditions: balance on every two-edge for labels in general position, and equal corner-triangle areas for strictly convex configurations. The integer lattice permits the latter for every number of vertices except five.
- Heptagons lead to families of elliptic curves. The least block length of a regular heptagonal alphabet in general position is 46.
- Rational planar geometries are arithmetically realizable, and reinforcement in the nesting grammar redistributes probability between singular and regular geometry.

## Read

- [The monograph (PDF)](The%20Arithmetic%20of%20Singularity%20-%20version%201.0.pdf)
- [Interactive dashboard](https://unns.tech/media/unns/UNNS_Arithmetic_Singularities/UNNS_ARITHMETIC_OF_SINGULARITY_dashboard.html) (also here as [`UNNS_ARITHMETIC_OF_SINGULARITY_dashboard.html`](UNNS_ARITHMETIC_OF_SINGULARITY_dashboard.html); download it and open it in a browser)

## Parts

| Part | Title | Chapters |
|---|---|---|
| I | The Arithmetic Foundations of Intrinsic Geometry | 1–3 |
| II | The Structure of Arithmetic Singularity | 4–8 |
| III | Arithmetic Regularity and Curvature Realizability | 9–12 |
| IV | The Statistical Emergence of Singularity | 13–18 |

Appendices A and B, bibliography and subject index follow.

## Files

| File | Contents |
|---|---|
| `The Arithmetic of Singularity - version 1.0.pdf` | The monograph |
| `arithmetic_of_singularity_1.0_sources.tar.gz` | LaTeX sources, figure programs and data, check programs, verification report and source provenance |
| `MANIFEST.json` | Size and SHA-256 of every file in the archive |
| `UNNS_ARITHMETIC_OF_SINGULARITY_dashboard.html` | Interactive dashboard |
| `SHA256SUMS.txt` | Checksums of the files of this folder |

## Build and verify

```
sha256sum -c SHA256SUMS.txt
tar -xzf arithmetic_of_singularity_1.0_sources.tar.gz
cd arithmetic_of_singularity_1.0
sha256sum -c SHA256SUMS.txt
latexmk -pdf main.tex
python3 check_ch01.py      # likewise the other check_*.py programs
```

The programs need Python 3 with NumPy, SciPy, SymPy and Matplotlib, and a C compiler (gcc); cypari is used for one optional recomputation. The checks test statements, examples, constants and tables; they do not prove theorems. `VERIFICATION.md` in the archive records what was checked.

## Sources

- [ASCI-I: Arithmetic Singularities and Curvature Integrability](https://github.com/ukbbi/UNNS/tree/badbc4946e14136e16c5df0f603eb78b2cfd3eca/projects/Arithmetic_Singularities_and_Curvature_Integrability), the research records, at the fixed state used for the monograph
- [Generative Connection and Curvature: The Intrinsic Geometry of the UNNS Substrate](https://github.com/ukbbi/UNNS/tree/badbc4946e14136e16c5df0f603eb78b2cfd3eca/projects/UNNS%20Generative%20Connection%20and%20Curvature/MONOGRAPH), the companion monograph

## Citation

UNNS Research Collective. *The Arithmetic of Singularity: Curvature, Integrability and Realizability in Nested Number Sequences.* Version 1.0, December 2026.
