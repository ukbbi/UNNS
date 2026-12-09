"""Short captions, figure kinds and missing labels for the figures and tables carried over from version 0.9.
key = the figure label of version 0.9, or the first words of the caption where version 0.9 had no label."""
import re

# key: (short caption, kind, label to add or None)
FIG = {
    "fig:substrate": ("The Substrate and the investigations of it", "schematic", None),
    "fig:g2": ("The beginning of the nesting law G_2", "exact", None),
    "fig:interval": ("Grammars generating one order", "schematic", None),
    "fig:levels": ("Levels of identity of two grammars", "schematic", None),
    "fig:refine": ("Two histories without common refinement", "exact", None),
    "fig:route": ("Reconstruction over multiplication", "schematic", None),
    "fig:square": ("The square which determines the translation", "exact", None),
    "fig:period": ("The order announces the exponent", "computed", None),
    "fig:rigidity-square": ("Compatible transitions and their images", "exact", None),
    "fig:valuation-recovery": ("Recovery of a valuation", "schematic", None),
    "fig:pointed-observation": ("Successive observations around 4", "exact", None),
    "fig:regimes": ("The two regimes of identity", "schematic", None),
    "fig:copy": ("A copied neighbourhood", "schematic", None),
    "fig:meet": ("Which upper covers of 6 meet", "exact", None),
    "fig:fib": ("The same words with and without an end", "schematic", None),
    "The map $h$ is not read": ("The definable map x to 2x+1", "exact", "fig:definable-h"),
    "The orbit comes from iteration": ("Orbit and numbering", "schematic", "fig:orbit-numbering"),
    "The codes of $10$": ("Dyadic codes of three states", "computed", "fig:codes"),
    "Addition as a walk": ("Addition as a walk on pairs", "exact", "fig:addition-walk"),
    "fig:ladder": ("The hierarchy of languages", "schematic", None),
    "The word $w^\\circ$ about": ("The reflected word about its centre", "exact", "fig:word-centre"),
    "Why a formula cannot single": ("Disjoint sets of first witnesses", "schematic", "fig:bsets"),
    "fig:tree": ("Separation of the states 1 to 12", "computed", None),
    "fig:completion": ("Completion of the observation space", "schematic", None),
    "fig:entropy": ("Remaining uncertainty under refinement", "computed", None),
    "fig:projection": ("Projection to finitely many primes", "exact", None),
    "fig:nullprimes": ("Separation radius of primes from 1", "computed", None),
    "fig:idlevels": ("Logical levels of identity", "schematic", None),
    "fig:copies": ("The lattice of scale copies", "schematic", None),
    "fig:chain": ("The chain of the rational scaling limit", "schematic", None),
    "fig:relocation": ("Relocation of the root", "exact", None),
    "fig:propagation": ("Propagation of the translation", "exact", None),
    "fig:fibres": ("Translation-preserving embeddings by scale", "computed", None),
    "fig:exclusions": ("The finite exclusion certificate", "computed", None),
    "fig:noncommute": ("Composition of copies depends on order", "exact", None),
    "fig:distances": ("Exact distances on finite ranges", "computed", None),
    "fig:book": ("The arithmetic book F(8)", "exact", None),
    "fig:bookentropy": ("History entropy of books", "computed", None),
    "fig:maxpp": ("The interval exchange of MAXPP", "exact", None),
    "fig:threesteps": ("Eventual three-step return", "exact", None),
    "fig:synthesis": ("The separation of sources of structure", "schematic", None),
}
SHORT_TEXT = {"The beginning of the nesting law G_2": "The beginning of the nesting law $G_2$",
              "The definable map x to 2x+1": "The definable map $x\\mapsto 2x+1$",
              "Which upper covers of 6 meet": "Which upper covers of $6$ meet",
              "Successive observations around 4": "Successive observations around $4$",
              "Separation of the states 1 to 12": "Separation of the states $1,\\dots,12$",
              "Separation radius of primes from 1": "Separation radius of primes from $1$",
              "The arithmetic book F(8)": "The arithmetic book $F(8)$"}
TAB = {"tab:successor": "Path families for consecutive integers", "tab:squares": "Path families for consecutive squares"}


def closing_brace(s, i):
    depth = 0
    j = i
    while True:
        c = s[j]
        if c == "\\":
            j += 2
            continue
        depth += (c == "{") - (c == "}")
        if depth == 0:
            return j
        j += 1


def apply_captions(name, text):
    out, last = [], 0
    for m in re.finditer(r"\\begin\{(figure|table)\}.*?\\end\{\1\}", text, re.S):
        block = m.group(0)
        i = block.index("\\caption{")
        j = closing_brace(block, i + len("\\caption"))
        body = block[i + len("\\caption{"):j]
        lab = re.search(r"\\label\{((?:fig|tab):[^}]*)\}", block)
        if m.group(1) == "table":
            short, kind, add = TAB[lab.group(1)], None, None
        else:
            key = lab.group(1) if lab else next(k for k in FIG if body.startswith(k))
            short, kind, add = FIG[key]
            short = SHORT_TEXT.get(short, short)
        new = "\\caption[%s]{%s%s}" % (short, body, "" if kind is None else " \\kind%s" % kind)
        if add:
            new += "\n\\label{%s}%%<L>" % add
        block = block[:i] + new + block[j + 1:]
        out.append(text[last:m.start()] + block)
        last = m.end()
    out.append(text[last:])
    return "".join(out)
