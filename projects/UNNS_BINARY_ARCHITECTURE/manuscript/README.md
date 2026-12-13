# Binary Architecture of the UNNS Substrate

*Generative Information, Arithmetic Organization and Computational Structure*

UNNS Research Collective · First Edition, Version 1.0 · December 2026 · 214 pages · nine parts · twenty-five chapters

The monograph studies the nesting relation of the UNNS Substrate in the notation in which computation is carried out, base two. A state $`s`$ and a label $`N \ge 1`$ with $`N \mid s`$ determine the state

```math
s \;\longmapsto\; \frac{s\,(N+1)^2}{N}.
```

Read backwards from a positive integer $`x`$, the admissible steps are $`x \mapsto x(d-1)/d^2`$ with $`d \ge 2`$ and $`d^2 \mid x`$. The histories of a number are the finite sequences of such steps, the empty sequence included.

## Abstract

This monograph develops the binary architecture of the UNNS Substrate through the arithmetic, analytic, informational and computational properties of its elementary nesting relation $`s\mapsto s(N+1)^2/N`$. Binary representation serves as a mathematical instrument. It exposes the trailing-zero structure of the relation and the discriminant that recovers each label from a pair of endpoints, and it shows that numerical representation and generative complexity do not bound one another: a number with a single nonzero binary digit carries exponentially many histories, while integers of large binary weight may carry none.

Arithmetic completion over non-Archimedean local fields replaces finite ancestry by universal accessibility. It yields exact laws governing structural visibility, ramification and accessibility, among them the measure $`\tfrac{25}{72}`$ of the completed relation over the dyadic integers and a sharp depth at which finite counting first detects ramification. Over the integers the histories of a power of two grow at a definite exponential rate exceeding that of binary counting, with a convex pressure and a concave entropy spectrum linked by variational duality, and with a large-deviation law for the depth of a history.

Near the maximal depth the organization of ancestry is governed by a single arithmetic budget. It yields the defect of a history, an elementary cycle of exceptional steps, Fuss–Catalan laws for the histories of fixed defect, and an exact endpoint law for the spectrum. The coupling of prime resources through arithmetic admissibility then determines the finer structure: the spectrum receives contributions at the exact fractional orders $`\eta^{8/3}`$ and $`\eta^{10/3}`$, with explicit coefficients. The information of a history is recovered by constructive coding theorems: an enumerative code is optimal among codes of common length, every coarse observation reveals a vanishing share of the information, and the unresolved content is localized in the large labels and bounded by observation and entropy estimates.

Finally the relation is analysed as a computational object. The exact state complexity of single steps and composed histories is determined, alongside computed state counts for selected finite unions, and the unrestricted nesting relation is not regular in synchronized binary representation although its membership is decided in polynomial time. A concluding chapter draws these results together into an account of the mathematical character of the Substrate in binary representation, and relates it to the companion monographs on the intrinsic and complex architectures of the Substrate.

## Principal results

Let $`F(x)`$ be the number of histories of $`x`$, the empty history included.

- **Completion.** The completed relation over the dyadic integers has Haar measure $`\mu(\overline{E}_{\mathbb{Z}_2}) = 25/72`$.
- **Growth.** The histories of a power of two grow at an exponential rate $`\lambda`$,

  ```math
  F(2^k) = \lambda^{\,k+o(k)}, \qquad 2.11 \le \lambda \le 2^{1.547},
  ```

  so that $`F(2^k)/2^k \to \infty`$.
- **Budget and defect.** Every history $`x \to x_1 \to \cdots \to x_\ell`$ of $`2^k`$ with labels $`d_1,\dots,d_\ell`$ satisfies

  ```math
  \sum_{i=1}^{\ell} \log_2 \frac{d_i^{2}}{d_i - 1} \;=\; k - \log_2 x_\ell \;\le\; k,
  ```

  hence $`\ell \le k/2`$. The defect $`r = k - 2\ell`$ bounds the number $`J`$ of exceptional steps by $`J \le 3r`$, and at fixed defect the number of histories of length $`\ell`$ is eventually a polynomial of degree $`3r`$ whose leading coefficient is $`\mathrm{FC}(r)/(3r)! = 1/\bigl(r!\,(2r+1)!\bigr)`$, with $`\mathrm{FC}(r)`$ the Fuss–Catalan number.
- **Information spectrum.** With $`\eta = \tfrac12 - \alpha`$ the distance from maximal relative depth,

  ```math
  \widehat{s}\!\left(\tfrac12 - \eta\right)
  = S_{\mathrm{main}}(\eta)
  + \frac{96}{\ln 2}\,\eta^{8/3}
  + \frac{3\cdot 2^{22/3}}{\ln 2}\,\eta^{10/3}
  + O\!\left(\eta^{11/3}\right).
  ```
- **Coding.** An enumerative code identifies a history of $`x`$ with $`\lceil \log_2 F(x) \rceil`$ bits, which is optimal among codes of common length.
- **Computation.** For a fixed label $`d`$ the carry automaton has $`d^2 + d - 2`$ live states; the unrestricted nesting relation is not regular in synchronized binary representation, and its membership is decided in polynomial time.

## Contents of this folder

| File | Purpose |
|---|---|
| `BAUNNS_MONOGRAPH_v1.0.pdf` | The monograph |
| `BAUNNS_SOURCES_v1.0.zip` | Complete LaTeX sources, figure data and figure-generation code |
| `CHECKSUMS.sha256` | SHA-256 checksums of the two files above |
| `bia_monograph.tex` | Master file: title page, front matter, the nine parts, appendix, references, index |
| `preamble.tex` | Packages, theorem environments and macros |
| `abstract.tex`, `introduction.tex` | Front matter |
| `part_art_captions.tex` | Captions of the nine part-opening illustrations |
| `concordance.tex` | Appendix: chapters of the monograph against the entries of the research collection |
| `research_links.tex` | Links from each entry to its location in the research collection at the pinned commit |
| `references.tex` | Bibliography |

The `.tex` files listed above are identical to the copies of the same name inside the sources archive.

## Structure

| Part | Title | Chapters |
|---|---|---|
| I | The Emergence of Binary Architecture | 1–2 |
| II | Completion and Structural Visibility | 3–5 |
| III | Generative Ancestry and Growth | 6–8 |
| IV | The Generative Information Spectrum | 9–11 |
| V | Combinatorial Organization of Ancestry | 12–14 |
| VI | Arithmetic Composition of Information | 15–18 |
| VII | Information Accessibility and Recovery | 19–21 |
| VIII | Computational Structure | 22–24 |
| IX | The Mathematical Character of Binary Nesting | 25 |

## Building from the sources

`bia_monograph.tex` reads the chapters from `../chapters/` and the figures from `../figures/`. The sources archive contains the complete tree (`chapters/`, `figures/`, `manuscript/`), so the simplest route is to unpack it and build inside `manuscript/`:

```sh
unzip BAUNNS_SOURCES_v1.0.zip -d BAUNNS_SOURCES
cd BAUNNS_SOURCES/manuscript
pdflatex -interaction=nonstopmode -halt-on-error bia_monograph.tex
pdflatex -interaction=nonstopmode -halt-on-error bia_monograph.tex
makeindex bia_monograph.idx
pdflatex -interaction=nonstopmode -halt-on-error bia_monograph.tex
pdflatex -interaction=nonstopmode -halt-on-error bia_monograph.tex
```

The second pass before `makeindex` matters: the index and the table of contents refer to page numbers, which settle only after the front matter has been typeset twice. The build needs a TeX Live installation with `pdflatex` and `makeindex`, and the packages `lmodern`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `microtype`, `booktabs`, `tabularx`, `longtable`, `enumitem`, `xcolor`, `makeidx`, `aliascnt`, `graphicx`, `tikz`, `pgfplots`, `hyperref` and `cleveref`.

The ten additional vector figures are in `figures/additional/`. To regenerate them run `python figures/generate_additional.py` from the source root (Python 3 with numpy, matplotlib, networkx). The twenty-five mathematical illustrations (nine part-title illustrations and sixteen chapter figures) are in `figures/illustrations/`. To regenerate them run `python figures/generate_illustrations.py` from the source root; additionally `mpmath` is needed for the high-precision curves. The figures are reproducible and predominantly vector graphics (the dense scatter layer of the Chapter 2 figure is rasterized): exact enumerations are asserted against the values stated in the text while they are generated (residue-image counts, Fuss–Catalan numbers, the budget identity, the ledger balances, the counting formula, the sizes of the composed machine). The kind of each figure (exact, computed, analytic curve, seeded sample, schematic) is stated in its caption. The numerical plot data are in `figures/data/`.

## Verifying the files

```sh
sha256sum -c CHECKSUMS.sha256
```

On Windows, `Get-FileHash -Algorithm SHA256 <file>` in PowerShell gives the same values.

## Provenance

Many results were established in the Binary Architecture research collection, cited in the text as the primary provenance reference. The collection is pinned at commit [`e5bf7ad6f74f0f826df4160c8b133d1ce04441b2`](https://github.com/ukbbi/UNNS/tree/e5bf7ad6f74f0f826df4160c8b133d1ce04441b2/projects/UNNS_BINARY_ARCHITECTURE) of `ukbbi/UNNS`, `projects/UNNS_BINARY_ARCHITECTURE`. The concordance appendix maps each chapter to the numbered entries of that collection, and every entry links to its location in the corresponding register at the pinned commit (`research_links.tex`). The collection itself is not modified by this publication.

## Related material

- [Monograph (PDF)](https://unns.tech/media/unns/UNNS_BINARY_ARCHITECTURE/Binary_Architecture_of_the_UNNS_Substrate.pdf)
- [Interactive dashboard](https://unns.tech/media/unns/UNNS_BINARY_ARCHITECTURE/UNNS_BINARY_ARCHITECTURE_dashboard.html)
- Companion monographs: [Complex Architecture of the UNNS Substrate](https://unns.tech/media/unns/UNNS_COMPLEX_ARCHITECTURE/Complex_Architecture_of_the_UNNS_Substrate.pdf) and [Intrinsic Architecture of the UNNS Substrate](https://unns.tech/media/unns/UNNS_intrinsic_architecture/Intrinsic_Architecture_of_the_UNNS_Substrate.pdf)

## Citation

UNNS Research Collective, *Binary Architecture of the UNNS Substrate: Generative Information, Arithmetic Organization and Computational Structure*, First Edition, Version 1.0, December 2026.

```bibtex
@book{unns_binary_architecture_2026,
  author  = {{UNNS Research Collective}},
  title   = {Binary Architecture of the {UNNS} Substrate: Generative Information, Arithmetic Organization and Computational Structure},
  edition = {First},
  year    = {2026},
  month   = dec,
  note    = {Version 1.0},
  url     = {https://unns.tech/}
}
```
