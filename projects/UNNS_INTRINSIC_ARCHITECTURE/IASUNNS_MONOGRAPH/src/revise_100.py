r"""Version 1.0 (First Edition): localized corrections; Section 30.8 of version 0.13 moved to the research records.

Applies the replacements below to a copy of the version 0.13 manuscript directory.
Each old string must occur exactly once.

    python3 src/revise_100.py <manuscript directory of 0.13, copied> [ledger.md]
"""
import sys
from pathlib import Path

E = []


def e(f, cat, old, new):
    E.append((f, cat, old, new))


e("iasunns.tex", "version", r"{Version 0.13 \quad$\cdot$\quad December 2026\par}",
  r"{Version 1.0 \quad$\cdot$\quad First Edition \quad$\cdot$\quad December 2026\par}")

e("part7.tex", "30.2", r"The law is recovered from its labelled order of ancestry (Part~I).",
  r"The law is recovered from the bare relational order of ancestry (Part~I).")
e("part7.tex", "30.2", r"The evolution defined by all labels at once retains every label and, on multiples of $4$, returns in three steps to the unit nesting (Chapter~\ref{ch:selected}).",
  r"The evolution defined by all labels at once retains every label and, on multiples of $4$, returns eventually, though not necessarily from its initial state, in three steps to the unit nesting (Chapter~\ref{ch:selected}).")
e("part7.tex", "30.5", r"The collective evolution adds a recurrence in which three successive steps compose to one nesting (Theorem~\ref{ir:threesteps}).",
  r"The collective evolution adds a recurrence which is eventual, not necessarily present from the initial state, and in which three successive steps compose to one nesting (Theorem~\ref{ir:threesteps}).")
e("part7.tex", "30.6", r"A first common descendant, a last common ancestor, a stationary partner-independent composition of occurrences and a distinguished successor are not supplied (Theorems~\ref{ir:joins} and~\ref{ir:nocomposition}; Chapter~\ref{ch:selected}).",
  r"A first common descendant, a last common ancestor and a stationary partner-independent composition of occurrences are not supplied, and the architecture prescribes no rule of selection among the occurrences at a state (Theorems~\ref{ir:joins} and~\ref{ir:nocomposition}; Chapter~\ref{ch:selected}).")
e("part7.tex", "30.6", r"""The rigidity results (Theorem~\ref{src:v2:T9}, Corollary~\ref{src:v2:C9.1}) demonstrate that arithmetic coordinates can be recovered from relational organization. Numerical identity, although used in the initial presentation of the architecture, is determined by its relationships.""",
  r"""The rigidity results (Theorem~\ref{src:v2:T9}, Corollary~\ref{src:v2:C9.1}) demonstrate that arithmetic coordinates are uniquely determined by relational organization. Their effective recovery is a further property, established under the additional conditions of the reconstruction theorems (Theorem~\ref{new:dichotomy}, Corollary~\ref{new:family}). Numerical identity, although used in the initial presentation of the architecture, is determined by its relationships.""")
e("part7.tex", "30.6", r"(Theorem~\ref{src:v4:T2}, Theorem~\ref{new:dichotomy}, Proposition~\ref{new:completion}), together with",
  r"(Theorem~\ref{src:v4:T2}, Theorem~\ref{new:dichotomy}, Proposition~\ref{new:completion}, Corollary~\ref{new:five}), together with")
e("part7.tex", "30.6", r"governing both the aspects of intrinsic organization", r"governing aspects of intrinsic organization")
e("part7.tex", "30.6", r"""{Four interconnected dimensions of the intrinsic architecture revealed by the investigation. Each is developed in the part named in the text of Section~\ref{sec:consequences}. \kindschematic}""",
  r"""{Four interconnected dimensions of intrinsic architecture revealed by the investigation: identity (Parts~I--II), accessibility (Parts~III--V), self-similarity (Part~VI) and realization (Part~VII). \kindschematic}""")
e("part7.tex", "30.7", r"The results of this monograph are theorems, with finite certificates where stated, about objects defined by the nesting law.",
  r"The results of this monograph are theorems, with finite certificates where stated, about the structures defined by the nesting law and about independently defined structures studied beside them: books, words and linear recursions.")


def run(root, ledger=None):
    root = Path(root)
    texts, rows = {}, []
    t = (root / "part7.tex").read_text()
    i = t.index("\\section{Directions towards a general characterization}")
    j = t.index("\\section{Structural existence and the limits of formal accessibility}")
    moved = t[i:j]
    texts["part7.tex"] = t
    E2 = E + [("part7.tex", "30.8 moved", moved, "")]
    for f, cat, old, new in E2:
        s = texts.setdefault(f, (root / f).read_text())
        assert s.count(old) == 1, (f, s.count(old), old[:90])
        texts[f] = s.replace(old, new)
        rows.append((f, cat, old, new))
    for f, s in texts.items():
        (root / f).write_text(s)
    if ledger:
        out = ["# Version 1.0: ledger of changes to the text of version 0.13", ""]
        for n, (f, cat, old, new) in enumerate(rows, 1):
            out += [f"## {n}. {f} ({cat})", "", "Before:", "", "```latex", old.strip("\n"), "```", "", "After:", ""]
            out += ["```latex", new.strip("\n"), "```", ""] if new else ["(removed; preserved in research_directions/GENERAL_CHARACTERIZATION.md)", ""]
        Path(ledger).write_text("\n".join(out))
    print(len(rows), "changes applied")
    return moved


if __name__ == "__main__":
    run(*sys.argv[1:])
