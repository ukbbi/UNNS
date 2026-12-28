# ASCI-I: Arithmetic Singularities and Curvature Integrability

**UNNS Research Collective.** Versions 001 to 015.1, December 2026.

A planar *sector* is a finite set of labelled points carrying a curvature K. ASCI-I asks for which exponents q the integral ∫|K|<sup>q</sup> dA is finite, what arithmetic the critical exponent and the bounded-curvature configurations carry, and how often random nesting blocks realise them.

## Start here

| Read | File |
|---|---|
| Consolidated account of the whole line | [ASCI_I_research_synthesis.pdf](ASCI_I_v015_1/ASCI_I_research_synthesis.pdf) |
| Every statement with its final status, and what not to cite | [FROZEN_THEOREM_REGISTER.md](ASCI_I_v015_1/FROZEN_THEOREM_REGISTER.md) |
| Latest proofs | [asci_i_v015_1.pdf](ASCI_I_v015_1/asci_i_v015_1.pdf) |
| How the results depend on one another | [DEPENDENCY_MAP.md](ASCI_I_v015_1/DEPENDENCY_MAP.md), [dependency_map.pdf](ASCI_I_v015_1/dependency_map.pdf) |

Earlier versions contain statements that were later sharpened or corrected. Check the register and the `ERRATA` files before citing them.

## Monograph

The results are consolidated in *The Arithmetic of Singularity: Curvature, Integrability and Realizability in Nested Number Sequences*, version 1.0 (4 parts, 18 chapters, 294 pages).

- [Read the monograph (PDF)](MONOGRAPH/The%20Arithmetic%20of%20Singularity%20-%20version%201.0.pdf)
- [Sources, programs and data](MONOGRAPH/arithmetic_of_singularity_1.0_sources.tar.gz), with [checksums](MONOGRAPH/SHA256SUMS.txt)
- [Interactive dashboard](https://unns.tech/media/unns/UNNS_Arithmetic_Singularities/UNNS_ARITHMETIC_OF_SINGULARITY_dashboard.html)

## Main results

- **Critical exponent.** For four labels q\* = (2 − η) / (2(1 − η)), independent of the weights, where η is determined by the affine relation of the points. A circuit formula gives the integrability criterion for every configuration.
- **Bounded curvature.** A strictly convex sector has bounded curvature exactly when all triangles of three consecutive vertices have equal area. Lattice n-gons with this property exist exactly for n ≠ 5.
- **Heptagons.** The minimal lattice area constant is 120. Rational shapes are governed by a family of elliptic curves with 7-torsion, and there are infinitely many of them.
- **Block alphabets.** The shortest block length giving a bounded-curvature convex heptagon is 46, attained by exactly six alphabets. The number of such alphabets grows as C<sub>A</sub>·B⁶.
- **Random four-block configurations.** Extremal values, limit laws of the critical exponent, and the laws under Dirichlet reinforcement.
- **Corner theory.** For each heptagon class and reinforcement parameter α < 4/7, the probability is asymptotic to K<sub>α</sub>·S<sub>c</sub>·B<sup>(−14α)</sup>. The class sum converges for α < 11/21, which includes the Jeffreys case α = 1/2.

## Further mathematical directions

The central open problem is to show that the non-corner contributions, summed over all heptagon classes, are o(B<sup>(−14α)</sup>); this is equivalent to the global law. The full list is at the end of the register.

## Layout

| Folders | Subject |
|---|---|
| `ASCI_I_v001` to `v002_2` | Circuits, critical exponent, tail laws |
| `ASCI_I_v003` to `v005_1` | Bounded curvature, lattice polygons, heptagons |
| `ASCI_I_v006` | Elliptic and K3 structure, alphabets |
| `ASCI_I_v007` to `v011_1` | Block alphabets and probability laws |
| `ASCI_I_v012` to `v014_2` | Random four-block critical exponent, reinforced laws |
| `ASCI_I_v015`, `v015_1` | Corner theory and consolidation |
| `MONOGRAPH` | The monograph, version 1.0 |

A version folder holds its paper (TeX and PDF) and, where computation is involved, scripts, recorded outputs and data. Folders whose names end in `_1` or `_2` may hold only corrections.

Status labels used throughout: **P** proved, **X** exact computation, **N** numerical evidence only, **I** input from earlier work or the monograph, **O** open. The results are not refereed and no priority is claimed.

## Reproducing the checks

The release check needs Python 3 with NumPy and SciPy, and a C compiler (gcc):

```
cd ASCI_I_v015_1
python3 asci_i_v015_1_verify.py
```

It runs 11 check groups of version 015.1 and reruns the 14 checks of version 015. Scripts of earlier versions are run from their own folders; depending on the version they also use SymPy, mpmath, numba, pycddlib or cypari2. Their recorded outputs are kept beside them.

`SHA256SUMS.txt` lists a checksum for every file (`sha256sum -c SHA256SUMS.txt`).

## Reference

The monograph cited as [M] is *Generative Connection and Curvature*, frozen version 1.0.
