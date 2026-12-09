r"""Version 0.13: architectural consequences added to Section 30.6.

Applies the replacement below to a copy of the version 0.12 manuscript directory.

    python3 src/revise_013.py <manuscript directory of 0.12, copied> [ledger.md]
"""
import sys
from pathlib import Path

NEW = r"""
\subsection*{Architectural consequences of the mathematical results}
The interconnections established throughout this monograph reveal several complementary aspects of intrinsic mathematical organization. Their significance lies not only in the individual results, but also in what their coexistence establishes about the investigated architecture. \Cref{fig:dimensions} shows how they are related.

\begin{figure}[!htbp]
\centering
\input{figs/dimensions}
\caption[Four dimensions of the intrinsic architecture]{Four interconnected dimensions of the intrinsic architecture revealed by the investigation. Each is developed in the part named in the text of Section~\ref{sec:consequences}. \kindschematic}
\label{fig:dimensions}
\end{figure}

\paragraph{Relational determination of identity.}\label{sec:consequences}
The rigidity results (Theorem~\ref{src:v2:T9}, Corollary~\ref{src:v2:C9.1}) demonstrate that arithmetic coordinates can be recovered from relational organization. Numerical identity, although used in the initial presentation of the architecture, is determined by its relationships. The architecture consequently carries mathematical information which is not explicitly supplied in its relational language.

\paragraph{Determination and accessibility.}
The distinction between definable and distributed identity (Theorem~\ref{src:v4:T2}, Corollary~\ref{src:v4:C2.3}) establishes that intrinsic determination and formal accessibility are different mathematical properties. A structure can determine every individual identity while finite observations leave infinitely many alternatives indistinguishable. Logical expressibility (Theorem~\ref{src:v4:T2}), computational reconstruction (Theorem~\ref{new:dichotomy}), observational geometry (Proposition~\ref{new:completion}) and informational uncertainty (Proposition~\ref{src:v5:P13}) provide complementary mathematical descriptions of this distinction.

\paragraph{Non-temporal nesting.}
Nesting occurs in the organization of admissible histories, relational neighbourhoods, observational equivalence classes, logical languages and structural self-embeddings (Section~\ref{sec:forms-of-nesting}). These nested organizations coexist independently of an external evolution parameter. Successive generation and observation provide means of accessing relationships within an architecture whose nested organization is itself a mathematical object.

\paragraph{Rigidity and internal structural freedom.}
The coexistence of global rigidity (Theorem~\ref{src:v2:T9}) with continuum many self-embeddings for $k\ge3$ (Theorem~\ref{src:v6:T3}) shows that unique structural identity is compatible with extensive internal freedom. Exact structural self-similarity need not imply global symmetry or uniform numerical scaling.

\paragraph{The intrinsic algebra of structural copies.}
The noncommutative composition of self-embeddings (Corollary~\ref{src:v6:C2.1}), arising within architectures presented through commutative arithmetic multipliers, distinguishes the algebra of structural organization from the algebra of its generating operations. Investigating how an architecture contains itself exposes mathematical relationships beyond those apparent in its initial presentation.

\paragraph{Unity through exact correspondences.}
The equivalences connecting logical definability, computational recoverability, observational distinction, topology and information (Theorem~\ref{src:v4:T2}, Theorem~\ref{new:dichotomy}, Proposition~\ref{new:completion}), together with the identities connecting arithmetic multiplicity, graph homology and spectral entropy (Theorem~\ref{new:identity}), show how different mathematical disciplines express common structural properties within precisely specified domains.

\paragraph{Architecture and realization.}
The distinction between admissible relationships and selected histories (Chapter~\ref{ch:selected}) establishes that intrinsic organization exceeds any particular traversal of it. Different selections, representations and access mechanisms expose different properties of the same architecture.

These consequences are interconnected. Identity concerns what an architecture determines; accessibility concerns what can be recovered from it; self-similarity concerns how it is contained within itself; and realization concerns how its structural possibilities become manifest.

Nesting appears throughout these relationships, governing both the aspects of intrinsic organization and the refinement of the information through which that organization becomes accessible.

The mathematical investigation of nesting thereby extends from the composition of elementary operations to the organization of structures, identities, information and structural possibilities themselves.

"""


def run(root, ledger=None):
    root = Path(root)
    t = (root / "part7.tex").read_text()
    anchor = "\\section{Mathematical architecture and empirical investigations}"
    assert t.count(anchor) == 1
    i = t.index(anchor)
    # the new text is added at the end of Section 30.6
    t = t[:i].rstrip("\n") + "\n" + NEW + t[i:]
    f = "\\section{The forms of nesting}"
    assert t.count(f) == 1
    t = t.replace(f, f + "\\label{sec:forms-of-nesting}")
    (root / "part7.tex").write_text(t)
    g = (root / "iasunns.tex").read_text()
    assert g.count("{Version 0.12 \\quad") == 1
    (root / "iasunns.tex").write_text(g.replace("{Version 0.12 \\quad", "{Version 0.13 \\quad"))
    if ledger:
        Path(ledger).write_text("# Version 0.13: ledger of changes to the text of version 0.12\n\n"
            "1. iasunns.tex: version number 0.12 to 0.13.\n2. part7.tex: label sec:forms-of-nesting on Section 30.5.\n"
            "3. part7.tex, end of Section 30.6: added (nothing removed), with the new figure figs/dimensions.tex.\n\n```latex"
            + NEW + "```\n")
    print("applied")


if __name__ == "__main__":
    run(*sys.argv[1:])
