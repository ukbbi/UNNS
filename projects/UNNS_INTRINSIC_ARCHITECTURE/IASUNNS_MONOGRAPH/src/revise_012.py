r"""Version 0.12: a positive conclusion to Chapter 30; open problems placed with their mathematics.

Applies the replacements below to a copy of the version 0.11 manuscript directory.
Each old string must occur exactly once.

    python3 src/revise_012.py <manuscript directory of 0.11, copied> [ledger.md]
"""
import sys
from pathlib import Path

E = []                      # (file, category, old, new)


def e(f, cat, old, new):
    E.append((f, cat, old, new))


S = "section"       # section of Chapter 30 replaced or paragraph removed
P = "placement"     # open problem stated beside the mathematics from which it arises
V = "version"

e("iasunns.tex", V, "{Version 0.11 \\quad", "{Version 0.12 \\quad")

e("part6.tex", P, r"""shortens it for some multiplier exactly when the distance exceeds the word length of the ratio.""",
  r"""shortens it for some multiplier exactly when the distance exceeds the word length of the ratio. An arithmetic description of the pairs whose distance equals that word length, and is therefore unchanged by every scaling, is an open problem.""")
e("part6.tex", P, "\\end{proof}\n\n\\begin{proposition}[Doubling with restricted labels]",
  "\\end{proof}\n\nWhich of the remaining $n$ have distance $4$ and which have distance $5$ is an open problem.\n\n\\begin{proposition}[Doubling with restricted labels]")
e("part7.tex", P, r"""the statement about integers rests in addition on the legal ordering argument.""",
  r"""the statement about integers rests in addition on the legal ordering argument. For which families of labels the integers of each coset of the multiplier group are connected is an open problem.""")
e("part7.tex", P, r"""The sharp values for $j\ge3$ are not known.""",
  r"""The sharp values for $j\ge3$ are not known. Whether the word length with respect to the numbers $r_N$ is bounded on the positive rationals is also an open problem.""")
e("part7.tex", P, "The arithmetic delimits the admissible choices exactly and does not make one.",
  "The arithmetic delimits the admissible choices exactly and does not make one. Which additional principle, if any, singles out a composition is an open question.")
e("part7.tex", P, "Ancestry is an order but not a lattice.\n",
  "Ancestry is an order but not a lattice. Which pairs of states have a least common descendant is an open question.\n")
e("part7.tex", P, "\\section{Capacity of the whole and of a finite grammar}",
  "Further induced families with exactly solvable spectra, the validity for them of an identity like that of Theorem~\\ref{new:identity}, and the stability of these results under other history constraints are open problems.\n\n\\section{Capacity of the whole and of a finite grammar}")
e("part7.tex", P, "A trajectory exposes part of the architecture, and which part depends on the rule that chose it.",
  "A trajectory exposes part of the architecture, and which part depends on the rule that chose it.\n\nSeveral questions about selection are open: a natural equivalence of selectors and a classification under it; which changes of the comparison rule preserve the Sturmian regime of MAXPP, and which changes of the priority list preserve the return gain of ADJ4; and whether a selector of low complexity can read out arithmetic observables of positive entropy.")
e("part7.tex", P, r"""the intermediate values $x_{n+1},x_{n+2}$ need not descend from $x_n$ in $\mathcal G_2$.""",
  r"""the intermediate values $x_{n+1},x_{n+2}$ need not descend from $x_n$ in $\mathcal G_2$. How the collective orbit of a state is placed with respect to its descendants in $\mathcal G_2$, and which general theorem lies behind this return for other laws, are open questions.""")

NEW = r"""\section{Structural existence and the limits of formal accessibility}
The investigations developed in this monograph distinguish the intrinsic organization of a mathematical structure from the expressive capabilities of the formal instruments through which it is accessed.

The rigidity and definability results demonstrate that structural identity and formal accessibility are distinct mathematical properties. An architecture can determine the identity of every element even when a particular logical language cannot express those identities individually. An extension of the available expressive resources can reveal relationships that were previously inaccessible, without altering the architecture itself.

The present investigation examines how the capabilities and limitations of formal instruments relate to the organization of the structures they describe.

The boundaries of a particular mode of access must therefore be distinguished from the boundaries of the architecture under investigation. Determining the former does not, by itself, determine the latter.

This distinction constitutes one of the principal mathematical conclusions of the monograph and opens further directions for investigating the intrinsic architecture of the Substrate.

\section{The continuing investigation}
The mathematical characterization developed in this monograph reveals an architecture possessing intrinsic relational organization, structural identity, differentiated accessibility, information geometry and extensive possibilities for internal nesting.

These properties emerge through several complementary mathematical investigations. Their interconnections provide a foundation for further exploration of the Substrate and its manifestations across independently specified structures.

Of particular significance is the distinction between the nesting principle and its particular realizations. The arithmetic relationship through which the investigation began has opened access to mathematical phenomena extending considerably beyond its original formulation.

Further investigations may reveal additional forms of nesting, new structural correspondences and previously unrecognized means of access. The relationship between mathematical organization and physical realization constitutes an equally legitimate direction of inquiry.

The characterization presented here is a stage in the investigation of the Substrate. Its significance lies both in the mathematical knowledge established and in the possibilities that this knowledge makes accessible.

"""


def run(root, ledger=None):
    root = Path(root)
    texts, rows = {}, []

    def get(f):
        return texts.setdefault(f, (root / f).read_text())

    t = get("part7.tex")
    i = t.index("\\section{Open questions}")
    j = t.index("\\section*{What Part VII establishes about the Substrate}")
    extra = [("part7.tex", S, t[i:j], NEW)]
    k = t.index("\\paragraph{Further mathematical directions.} The open questions above;")
    n = t.find("\n", k)
    line = t[k:] if n < 0 else t[k:n + 1]
    extra.append(("part7.tex", S, line, ""))
    for f, cat, old, new in E + extra:
        t = get(f)
        assert t.count(old) == 1, (f, t.count(old), old[:90])
        texts[f] = t.replace(old, new)
        rows.append((f, cat, old, new))
    for f, t in texts.items():
        (root / f).write_text(t)
    if ledger:
        out = ["# Version 0.12: ledger of changes to the text of version 0.11", "",
               "Categories: section (Chapter 30); placement (open problem stated beside its mathematics); version.", ""]
        for i, (f, cat, old, new) in enumerate(rows, 1):
            out += [f"## {i}. {f} ({cat})", "", "Before:", "", "```latex", old.strip("\n"), "```", "", "After:", ""]
            out += ["```latex", new.strip("\n"), "```", ""] if new else ["(removed)", ""]
        Path(ledger).write_text("\n".join(out))
    print(len(rows), "changes applied")


if __name__ == "__main__":
    run(*sys.argv[1:])
