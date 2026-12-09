# Directions towards a general characterization

UNNS Research Collective. This was Section 30.8 of version 0.13 of the monograph. It is kept here with its references, as part of the continuing research programme. Numbers refer to version 1.0.

A characterization of the Substrate must eventually go beyond the particular family studied. The questions below indicate the directions in which the present results point. Each is stated with the mathematics which bears on it and with an investigation which could decide it (bibliography entry UNNS_IA001: Intrinsic Architecture, first synthesis investigation IA-001, proofs; commit d4c598b8f7c5).

| Question | Present results | Deciding investigation |
|---|---|---|
| Does generation expose an architecture rather than constitute it? | Different grammars generate one labelled order (Part I). | Independently specified mechanisms with a non-trivial shared invariant beyond recoding. |
| Is the part of the organization exposed by selected dynamics always partial? | Chapter 28. | Whether the separation persists across other mechanisms; exceptions. |
| When are limits of access distinct from limits of structure? | Local against global identification (Parts II--V); windows (Chapter 25). | Ambient against restricted access with explicit reconstruction and obstruction conditions. |
| Does a common architecture admit a description independent of the grammar? | Proposition 21.2; the criterion of Theorem 29.1. | An independently defined object with explicit maps from several domains. |
| With further guards on legality, do patterns still separate into relations and placement? | Proved when legality is integrality alone. | A guarded or non-multiplicative grammar in which legality creates or destroys a finite pattern. |
| Does what is specific to the Substrate lie in the lattice of relations together with placement? | Finite patterns and their transfer hold for every multiplier family; entropy of finite grammars sees only their size. | Comparison of both data with other multiplier families. |
| Does the unlabelled graph determine every integer? | Theorem 25.14. | Extend the certificate to every radius, or construct an automorphism. |

## Source text

```latex
\section{Directions towards a general characterization}
%<+>

A characterization of the Substrate must eventually go beyond the particular family studied. The questions below indicate the directions in which the present results point.

%<->
Each is stated with the mathematics which bears on it and with an investigation which could decide it \cite{UNNS_IA001}.

\begin{center}
\small
\renewcommand{\arraystretch}{1.3}
\begin{tabularx}{\textwidth}{@{}>{\raggedright\arraybackslash}p{44mm}>{\raggedright\arraybackslash}X>{\raggedright\arraybackslash}X@{}}
\toprule
Question & Present results & Deciding investigation\\
\midrule
Does generation expose an architecture rather than constitute it? & Different grammars generate one labelled order (Part~I). & Independently specified mechanisms with a non-trivial shared invariant beyond recoding.\\
Is the part of the organization exposed by selected dynamics always partial? & Chapter~\ref{ch:selected}. & Whether the separation persists across other mechanisms; exceptions.\\
When are limits of access distinct from limits of structure? & Local against global identification (Parts~II--V); windows (Chapter~\ref{ch:placement}). & Ambient against restricted access with explicit reconstruction and obstruction conditions.\\
Does a common architecture admit a description independent of the grammar? & Proposition~\ref{new:placement}; the criterion of Theorem~\ref{new:primal}. & An independently defined object with explicit maps from several domains.\\
With further guards on legality, do patterns still separate into relations and placement? & Proved when legality is integrality alone. & A guarded or non-multiplicative grammar in which legality creates or destroys a finite pattern.\\
Does what is specific to the Substrate lie in the lattice of relations together with placement? & Finite patterns and their transfer hold for every multiplier family; entropy of finite grammars sees only their size. & Comparison of both data with other multiplier families.\\
Does the unlabelled graph determine every integer? & Theorem~\ref{new:fixed}. & Extend the certificate to every radius, or construct an automorphism.\\
\bottomrule
\end{tabularx}
\end{center}
```
