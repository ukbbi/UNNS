# Complex Architecture of the UNNS Substrate

*Nesting, Recurrence, Intrinsic Symmetry and Mathematical Accessibility*

UNNS Research Collective · First Edition, Version 1.0 · December 2026 · 189 pages · eight parts · twenty-eight chapters

The monograph studies the nesting principle of the UNNS Substrate over the Gaussian integers. A state $`z`$ and a label $`N`$ determine the nesting

```math
z \perp_k N \;=\; \frac{z\,(N+1)^k}{N^{\,k-1}},
```

which is admissible when $`N^{k-1} \mid z`$. Gaussian nesting is this law on the nonzero Gaussian integers with Gaussian labels; for $`k = 2`$ it defines the directed graph $`G_2`$, the elementary graph of the monograph.

## Abstract

This monograph advances the mathematical characterization of the UNNS Substrate through the development and investigation of its complex architecture. Continuing the foundations established in *Intrinsic Architecture of the UNNS Substrate*, it extends the UNNS nesting principle to the Gaussian integers; Gaussian nesting is the resulting complex realization of the generative architecture investigated in UNNS. The questions are what organization it displays that the positive-integer realization does not, how its forms depend on one another, and how they become accessible. Nesting acts on a state $`z`$ by a label $`N`$ through $`z \perp_k N = z(N+1)^k/N^{k-1}`$. Gaussian nesting is this law on the nonzero Gaussian integers with Gaussian labels. For $`k=2`$ it defines the directed graph $`G_2`$.

*Accessibility, identity and information.* In the Gaussian realization every state reaches every other, by histories of length linear in the norm, reachability itself retains nothing beyond equality, and the shortest closed histories are three-cycles. The elementary graph has exactly the dihedral group of order eight as its group of symmetries, and reducing its relations enlarges this group through a strict chain of four levels. Complete observation of the graph fixes a state up to these symmetries, with at most three bits of uncertainty about which image is observed, and relational information survives in a structure that retains no information about a single state.

*Recurrence and arithmetic.* The elementary transitions that lie on directed three-cycles are precisely those that preserve every prime coordinate except the one at $`1+i`$. Recurrence makes Gaussian arithmetic intrinsically accessible: doubling, quadrupling, negation, association and the valuation classes are recovered from the graph. They decompose the recurrent structure into isomorphic components, one per odd core. Transitions between components obey an exact law in prime coordinates, a finite certificate for adjacency and unbounded activation thresholds; the dyadic valuation of a state determines which external transformations are available to it, with an exact minimum length of preparation within the source component.

*Orientation and the identity of transformations.* Complex orientation is organized into two mutually disconnected paired structures. The signed quarter-turn is not first-order definable, even with finitely many parameters. Relative orientation of two quarter-turn pairs is definable by transitive closure without parameters, and the signed quarter-turn in FO+TC with the reference pair $`1, i`$. Synchronization organizes pairs of states into isomorphic ratio sheets, one per nonzero Gaussian rational; the identity of a transformation, expressed by synchronization, is definable in FO+TC exactly when multiplication is, with the parameter $`1`$ admitted.

*What this shows about the Substrate.* In the quadratic Gaussian realization, structural determination, individual definability and uniform accessibility are distinct. The elementary graph determines each state up to its intrinsic symmetries, and each symmetry orbit is first-order definable. Naming the reference states $`1`$ and $`i`$ makes every individual state first-order definable, while divisibility, multiplication and the signed quarter-turn are not first-order definable. The architecture reproduces itself in three exact forms: scale copies, recurrent components and ratio sheets. The results extend the characterization of the UNNS Substrate established in the preceding monograph, and show further mechanisms through which nesting organizes states and transformations. Their scope is the investigated quadratic Gaussian realization.

## Structure

| Part | Title | Chapters |
|---|---|---|
| I | The Emergence of Complex Architecture | 1–3 |
| II | Universal Accessibility and Recurrence | 4–6 |
| III | Intrinsic Identity and Geometric Symmetry | 7–9 |
| IV | Recurrence as an Organizational Principle | 10–12 |
| V | Intrinsic Symmetry and Structural Information | 13–15 |
| VI | Intrinsic Orientation and Accessibility | 16–18 |
| VII | Intrinsic Prime Architecture and Arithmetic Synchronization | 19–22 |
| VIII | Mathematical Accessibility and Foundational Synthesis | 23–28 |

The back matter holds the theorem provenance, the computational certificates, the reproducibility note, the notation, the references and the index.

## Contents of this folder

| File | Purpose |
|---|---|
| `ICAUNNS_MONOGRAPH_v1.0.pdf` | The monograph |
| `ICAUNNS_MONOGRAPH_v1.0.tar.gz` | Complete LaTeX sources, figure sources and verification programs with their recorded outputs |
| `CHECKSUMS.sha256` | SHA-256 checksums of the two files above |

The sources archive unpacks to a single directory, `ICAUNNS_MONOGRAPH_v1.0/`:

| Path | Content |
|---|---|
| `main.tex` | Master file |
| `preface.tex`, `ch01.tex` to `ch28.tex`, `backmatter.tex` | Abstract, preface, the twenty-eight chapters and the back matter |
| `figstyle.tex`, `fig_obs.tex`, `figs/` | Figure style and the TikZ sources of the figures |
| `verification/` | Python programs and their recorded outputs (`*.out`) |
| `build.sh` | Build script |

## Building from the sources

```sh
tar xzf ICAUNNS_MONOGRAPH_v1.0.tar.gz
cd ICAUNNS_MONOGRAPH_v1.0
sh build.sh
```

`build.sh` runs `pdflatex`, then `makeindex`, then `pdflatex` twice more: the first pass writes the index entries, `makeindex` sorts them, and the later passes settle the cross-references, the table of contents and the bookmarks. The build needs a TeX Live installation with `pdflatex` and `makeindex`, and the packages `lmodern`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `booktabs`, `array`, `microtype`, `tikz`, `adjustbox`, `longtable`, `makeidx` and `hyperref`.

## Verification programs

The programs in `verification/` are written for Python 3. `verify5.py` and `verify5b.py` use `networkx` and `numpy`; the others use the standard library and the helper modules in the same directory (`gi.py`, `lib4.py`, `unns_lib.py`). Run each from its own directory as `python3 verifyN.py`. A run that reproduces the recorded `*.out` file line for line, up to the order of any random sampling with a fixed seed, reproduces the check. Running times on one core range from a few seconds to about four minutes; the table in the Reproducibility chapter of the monograph lists them.

## Verifying the files

```sh
sha256sum -c CHECKSUMS.sha256
```

On Windows, `Get-FileHash -Algorithm SHA256 <file>` in PowerShell gives the same values.

## Provenance

The mathematical baseline of the monograph is the commit-pinned collection *Complex Architecture of the UNNS Substrate*, releases v001 to v005, project `UNNS_COMPLEX_ARCHITECTURE` of `ukbbi/UNNS`, pinned at commit [`3d5d242b58fa94a9745b0aa387b0e263597d14da`](https://github.com/ukbbi/UNNS/tree/3d5d242b58fa94a9745b0aa387b0e263597d14da/projects/UNNS_COMPLEX_ARCHITECTURE). Results are cited in the text by release and entry number. The foundational collection is pinned at commit [`d4c598b8f7c5b671c7e44cd1605c8d262d033a34`](https://github.com/ukbbi/UNNS/tree/d4c598b8f7c5b671c7e44cd1605c8d262d033a34/projects/UNNS_INTRINSIC_ARCHITECTURE). Both collections are read-only references and are not modified by this publication.

## Related material

- [Monograph (PDF)](https://unns.tech/media/unns/UNNS_COMPLEX_ARCHITECTURE/Complex_Architecture_of_the_UNNS_Substrate.pdf)
- Companion monograph: [Intrinsic Architecture of the UNNS Substrate](https://unns.tech/media/unns/UNNS_intrinsic_architecture/Intrinsic_Architecture_of_the_UNNS_Substrate.pdf)

## Citation

UNNS Research Collective, *Complex Architecture of the UNNS Substrate: Nesting, Recurrence, Intrinsic Symmetry and Mathematical Accessibility*, First Edition, Version 1.0, December 2026.

```bibtex
@book{unns_complex_architecture_2026,
  author  = {{UNNS Research Collective}},
  title   = {Complex Architecture of the {UNNS} Substrate: Nesting, Recurrence, Intrinsic Symmetry and Mathematical Accessibility},
  edition = {First},
  year    = {2026},
  month   = dec,
  note    = {Version 1.0},
  url     = {https://unns.tech/}
}
```
