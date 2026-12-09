r"""Version 0.11: removal of defensive and anticipatory exposition.

Applies the replacements below to a copy of the version 0.10 manuscript directory.
Each old string must occur exactly once.

    python3 src/revise_011.py <manuscript directory of 0.10, copied> [ledger.md]
"""
import sys
from pathlib import Path

E = []                      # (file, category, old, new)


def e(f, cat, old, new):
    E.append((f, cat, old, new))


# categories
D = "disclaimer"            # statement of what is not claimed or not to be inferred
A = "affirmative"           # limitation restated as a finding or an open question
S = "status"                # development history, verification or review status
R = "section"               # section rewritten or removed

e("iasunns.tex", S, "{Version 0.10 \\quad", "{Version 0.11 \\quad")

# ---- abstract
e("abstract.tex", D, ", while distinguishing established results from unresolved general principles.", ".")

# ---- introduction
f = "introduction.tex"
e(f, A, " The relation is an entry point, not an exhaustive definition of the Substrate. Developing", " Developing")
e(f, D, "Following these forms is one of the central themes of the monograph. They are distinct mathematical phenomena; a general theory of nesting is a separate undertaking.",
  "Following these forms is one of the central themes of the monograph: the investigation establishes several distinct mathematical forms of nesting.")
e(f, D, "; it does not reproduce the treatise.", ".")

# ---- Part I
f = "part1.tex"
e(f, A, "The conclusion is conditional on the two analytic theorems quoted before it. Under them, the least",
  "Under the two analytic theorems quoted before the statement, the least")
e(f, A, "Whether the graph alone is rigid, and whether the graph alone determines the orientation, are not settled by these statements \\cite{UNNS_IAS_I_v001}; Part~II relates the two questions.",
  "The rigidity of the graph alone, and the determination of the orientation from the graph alone, are further questions \\cite{UNNS_IAS_I_v001}; Part~II relates them to one another.")

# ---- Part II
f = "part2.tex"
e(f, D, "This is a statement about determination, not yet a procedure using a specified logical language. We turn to that distinction in the next chapter.",
  "The determination is relational. How it can be observed, and in which logical language it can be expressed, is the subject of what follows.")
e(f, A, "It remains open here; this equivalence does not give a first-order orientation rule.",
  "The question is open, as is the existence of a first-order rule for the orientation.")
e(f, D, " Neither statement establishes first-order arithmetic reconstruction from covers or reachability.", "")
e(f, A, "It does not say how far one must look from a given state in order to know which state it is. That is the next question.",
  "The next question is how far one must look from a given state in order to know which state it is.")
e(f, D, " The results apply to the specified nesting family and to the general class of rigid locally finite relational structures under the stated language assumptions.", "")

# ---- Part III
f = "part3.tex"
e(f, A, "The proposition says nothing about states with one or two admissible labels.",
  "The proposition treats the states with at least three admissible labels.")
e(f, S, "For $k=3,4,5$ the research record reports finite searches without a counterexample, for",
  "For $k=3,4,5$ finite searches find no counterexample for")
e(f, S, "\\cite{UNNS_IAS_I_v003}; $C_k$ remains a hypothesis for every $k\\ge3$.",
  "\\cite{UNNS_IAS_I_v003}; whether $C_k$ holds is open for every $k\\ge3$.")
e(f, S, "The theorem was first met as a conjecture supported by a finite search, together with a proof for the states $x\\ge4$ with $x+1$ prime and the observation that the conjecture would make $x\\mapsto4x$ definable \\cite{UNNS_IAS_I_v002}. Theorem~\\ref{src:v3:T1} settles the conjecture, and the special case and the conditional statement are contained in it and in Theorem~\\ref{src:v3:T2}.",
  "Theorem~\\ref{src:v3:T1} contains the case of the states $x\\ge4$ with $x+1$ prime \\cite{UNNS_IAS_I_v002}, and Theorem~\\ref{src:v3:T2} draws from it the definability of $x\\mapsto4x$.")
e(f, D, "\\begin{remark}[Scope of the theorem]", "\\begin{remark}[The query model]")
e(f, D, " It is not a general statement about computable categoricity or about other notions of computable reconstruction, in which a procedure may be given a presentation as a whole or further information about it.", "")
e(f, A, "No bound on the radius of the anchored procedure is given by the compactness argument.",
  "The radius which the anchored procedure needs is obtained by compactness, and an explicit bound for it is an open problem.")
e(f, A, "Two classical structures show that definability of every element should not be confused with expressive strength.",
  "Two classical structures separate definability of every element from expressive strength.")
e(f, D, " The phenomenon is established here for the specified nesting laws and for the stated class of relational structures.", "")

# ---- Part IV
f = "part4.tex"
e(f, A, "How far are the first-order formulas of the order $\\mathcal R_2$ from full arithmetic? The question is not settled, but it can be reduced to a single missing map.",
  "How far are the first-order formulas of the order $\\mathcal R_2$ from full arithmetic? This open question can be reduced to a single missing map.")
e(f, A, "Whether the first-order formulas of $\\mathcal R_2$ define all arithmetical relations is not decided here. Theorem~\\ref{src:v3:T7} settles the question negatively for the covering relation $\\mathcal G_2$ alone.",
  "Whether the first-order formulas of $\\mathcal R_2$ define all arithmetical relations is an open question. For the covering relation $\\mathcal G_2$ alone the answer is negative (Theorem~\\ref{src:v3:T7}).")
e(f, A, "It does not yet say anything about the state $10$, which is not on the orbit. To do so one must be able to express which position of the orbit corresponds to which state",
  "The state $10$ is not on the orbit. To speak about it one must express which position of the orbit corresponds to which state")
e(f, A, "It says nothing yet about the elements which are not in the orbit, nor about which number of the copy belongs to which element.",
  "The next step is to reach the elements outside the orbit, by determining which number of the copy belongs to which element.")
e(f, S, " This last statement is a finite observation, on which nothing depends.", "")

# ---- Part V
f = "part5.tex"
e(f, D, " The probability is concentrated on small states, so the curves describe this choice of $\\mu$.", "")
e(f, D, "The proposition proves that implication and its converse, and does not decide the conjecture.",
  "The proposition proves that implication and its converse.")

# ---- Part VI
f = "part6.tex"
e(f, D, "so it is a property of this form of access and does not by itself single out the nesting family.",
  "so it is a property of this form of access, shared by all such families.")
e(f, A, "Whether they also reflect the reachability order has not been decided.",
  "Whether they also reflect the reachability order is an open question.")
e(f, D, "The classification uses the direction of the covers, and it does not describe the self-embeddings of the undirected graph.",
  "The classification is a classification of maps of the directed covering relation, and it uses that direction.")
e(f, A, "A single principle from which they would all follow has not been formulated.",
  "Whether a single principle yields them all is an open question.")

# ---- Part VII
f = "part7.tex"
e(f, D, "Its purpose is not to add a list of further theorems but to see which of them depend",
  "It asks of these results which of them depend")
e(f, S, "Alongside it the programme established much else:", "Further results concern")
e(f, D, "This statement about integers needs the legal ordering argument; the group computation alone, recorded in the study of algebraic extensions \\cite{UNNS_IS}, does not give it.",
  "The group computation is recorded in the study of algebraic extensions \\cite{UNNS_IS}; the statement about integers rests in addition on the legal ordering argument.")
e(f, S, "These four statements are finite certificates of the cited works and are cited, not recomputed here. They concern arithmetic graphs; the name ``wormhole'' used there carries no physical meaning.",
  "These four statements are finite certificates of the cited works.")
e(f, D, "the shares describe these ranges only.", "the shares refer to these ranges.")
e(f, A, "proves rigidity on a ball and not beyond it;", "establishes rigidity on this ball;")
e(f, D, "to say exactly what, in each case, so that a limitation of a representation is not mistaken for a property of the object represented.",
  "to say exactly what, in each case.")
e(f, A, "these are results for symbolic grammars which are not integer ones, and they rest on finite computer verifications of their hypotheses",
  "these results concern symbolic grammars outside the integer ones, with hypotheses verified by finite computation")
e(f, D, "A limitation of a representation is not by that fact a limitation of what is represented. Each line of the table names a loss which another representation, or the architecture itself, does not suffer.",
  "Each line of the table names a loss belonging to one representation; another representation, or the architecture itself, retains what it loses.")
e(f, D, "These are theorems and examples about real linear recursions. No map from them to $\\mathcal G_2$ has been established; they illustrate in another setting",
  "These theorems and examples about real linear recursions illustrate in another setting")
e(f, A, "The exact constant, if the limit exists, is not known.",
  "The existence of the limit, and its exact value, are open problems.")
e(f, D, "The proposition is a statement about definitions; its content lies in the examples.",
  "The content of the proposition is seen in examples.")
e(f, S, "The proof is computer-assisted; its certificate is cited from that work and was not run again here.",
  "The proof is computer-assisted \\cite{UNNS_ADJ}.")
e(f, S, "& not eventually periodic & not determined here\\\\", "& not eventually periodic & ---\\\\")
e(f, S, "Those theorems, their transient bounds and their limits of certification are developed in the cited work.",
  "Those theorems and their transient bounds are developed in the cited work.")
e(f, D, "A resemblance of vocabulary does not suffice; what is required is two structures defined independently,",
  "A correspondence consists of two structures defined independently,")
e(f, D, "Their results fit together only where an exact relation between the objects has been established.",
  "Their results are joined by exact relations between the objects.")
# a candidate proof whose specialist review is pending: the whole report is taken out
e(f, S, " It also analyses a candidate proof of Conway's refinement conjecture for omnific integers: its structure reduces to a primal base, an exact local step and a strictly decreasing rank, a principle checked in the proof assistant Lean; the independent specialist review of the mechanism concerning generalized power series is still outstanding \\cite{UNNS_CR}.", "")
e(f, A, "How the distribution of information \\emph{within} the fibre over $n$ relates to them is not known: Theorem~\\ref{new:zeta} counts the fibre and says nothing about its shape (Theorem~\\ref{new:counts}).",
  "Theorem~\\ref{new:zeta} counts the fibre over $n$; its shape is a further datum (Theorem~\\ref{new:counts}), and the relation of these laws to the distribution of information \\emph{within} the fibre is an open question.")

# Chapter 29, last section
e(f, R, "\\section{Structural accessibility in other mathematical and physical settings}",
  "\\section{Structural accessibility in other mathematical and physical settings}")
e(f, R, "The two studies are recorded here because they show how the notion of admissibility behaves when it is transported to systems with their own definitions.",
  "The notion of admissibility has also been carried to systems with their own states and constraints, where its behaviour can be examined.")
e(f, R, "A notion of structural admissibility has also been applied to systems which are not the graph $\\mathcal U_2$, with their own definitions. Two outcomes bound what may be expected. A grammar",
  "Two studies apply a notion of structural admissibility to systems with their own definitions. A grammar")
e(f, R, "A study of the pure Yang--Mills vacuum did not establish a universal structural exclusion boundary; the evidence supported coexistence of structural accessibility with positive spectral scales, and no proof of a mass gap is claimed \\cite{UNNS_YM}. These are studies of other objects. No map from them to $\\mathcal U_2$ preserving the relations of this monograph has been established, so they are not consequences of its theorems nor evidence for them.",
  "In a study of the pure Yang--Mills vacuum the evidence supported coexistence of structural accessibility with positive spectral scales, without a universal structural exclusion boundary \\cite{UNNS_YM}.")
e(f, D, "Each correspondence in the table is limited to what its map preserves.",
  "Each correspondence in the table is specified by what its map preserves.")

# Chapter 30
e(f, D, "The present chapter does not add a new method. It states what the results, read together, say about the organization which the nesting relation makes accessible, which of its features are established and which general principles remain proposals.",
  "The present chapter reads the results together: it states what they establish about the organization which the nesting relation makes accessible, and which general questions they raise.")
e(f, A, "These are different phenomena. Some are linked by theorems. No single principle from which all would follow has been formulated, and the thesis that nesting is the foundational principle of the Substrate remains a thesis about which this mathematics is the evidence.",
  "These are distinct phenomena, several of them linked by theorems. Whether one principle yields them all, so that nesting is the foundational principle of the Substrate, is the central question which this mathematics raises.")
e(f, D, " This is a description of the mathematics obtained. It is not a derivation of that mathematics from a single principle of nesting.", "")

OLD_EMPIRICAL_HEAD = "\\section{Mathematical architecture and empirical investigations}"
e(f, R, "The results of this monograph are theorems, with finite certificates where stated, about objects defined by the nesting law. A separate body of UNNS work",
  "The results of this monograph are theorems, with finite certificates where stated, about objects defined by the nesting law. A further body of UNNS work")
e(f, R, "Its findings are empirical statements about the data sets examined, under their own protocols; its own synthesis separates observed patterns, interpretations and conjectures, and records negative results \\cite{UNNS_RS_NATURE}.",
  "Its findings are empirical statements about the data sets examined, under their own protocols; its synthesis distinguishes observed patterns, interpretations and conjectures, and records negative results \\cite{UNNS_RS_NATURE}.")
e(f, R, "The two bodies of work share a vocabulary: admissibility, boundary, connectivity, recurrence. A shared word is not a correspondence. Admissibility of a step here is the divisibility $N\\mid M$; admissibility there is an inequality evaluated on an ordered numerical sequence. No map between these objects which preserves a stated structure has been established. The empirical investigations are therefore neither consequences of the theorems above nor evidence for them, and the theorems do not validate the empirical findings. Whether such a map exists is a question which can be posed precisely: it requires",
  "The two bodies of work share the notions of admissibility, boundary, connectivity and recurrence. Admissibility of a step here is the divisibility $N\\mid M$; admissibility there is an inequality evaluated on an ordered numerical sequence. Whether a structure-preserving map joins these objects is a question which can be posed precisely: it requires")

e(f, R, "\\section{Candidate general characteristics}", "\\section{Directions towards a general characterization}")
e(f, R, "The candidates below indicate the directions in which the present evidence points.",
  "The questions below indicate the directions in which the present results point.")
e(f, R, "The following are not theorems. Each is stated with the evidence which bears on it and a test which could decide it \\cite{UNNS_IA001}.",
  "Each is stated with the mathematics which bears on it and with an investigation which could decide it \\cite{UNNS_IA001}.")
e(f, R, "Candidate & Present evidence & Discriminating test\\\\", "Question & Present results & Deciding investigation\\\\")
e(f, R, "Generation may expose an architecture rather than constitute it. &", "Does generation expose an architecture rather than constitute it? &")
e(f, R, "Selected dynamics can expose only part of the organization. &", "Is the part of the organization exposed by selected dynamics always partial? &")
e(f, R, "Limits of access need not be limits of structure. &", "When are limits of access distinct from limits of structure? &")
e(f, R, "A common architecture may admit a description independent of the grammar. &", "Does a common architecture admit a description independent of the grammar? &")
e(f, R, "With further guards on legality, patterns still separate into relations and placement. &", "With further guards on legality, do patterns still separate into relations and placement? &")
e(f, R, "What is specific to the Substrate may lie in the lattice of relations together with placement. &", "Does what is specific to the Substrate lie in the lattice of relations together with placement? &")
e(f, R, "The unlabelled graph determines every integer. &", "Does the unlabelled graph determine every integer? &")

# Section 30.9 removed
e(f, R, "\\section{Logical boundaries}\nThe study uses formal instruments, and their classical limits apply to it: the paradoxes of unrestricted comprehension, Cantor's theorem, G\\\"odel's incompleteness theorems and Tarski's theorem on the undefinability of truth. Nothing here circumvents them. The definability results of Parts~III--V concern definability of elements within a fixed countable structure by formulas of a stated logic; a statement that a structure is rigid, or that its identities are definable, is not a claim that a formal system describes everything about it. Nor is a limit proved for one language a limit of the structure.\n\n", "")
e(f, D, "The Substrate, as far as it has been investigated, is not exhausted by any one of the ways of looking at it.",
  "The Substrate shows a different aspect to each way of investigating it.")

e(f, A, "A complexity measured along a trajectory is therefore not the complexity of the architecture, and neither bounds the other without further hypotheses. The same holds for access in general: a property of an access mechanism does not by itself determine a property of what is accessed.",
  "Complexity measured along a trajectory and complexity of the architecture are therefore distinct quantities, and a bound for one in terms of the other requires further hypotheses. So it is with access in general: properties of an access mechanism and properties of what is accessed are established separately.")
e(f, D, "Divisibility, topology and dynamics are not three descriptions chosen to agree: they are three measurements",
  "Divisibility, topology and dynamics are here three measurements")

# ---- bibliography: records of review and preparation (not cited in the text)
f = "references.tex"
for key in ("UNNS_IA_R", "UNNS_IA_S"):
    E.append((f, S, "@bibitem:" + key, ""))
e(f, S, " Foundational and mathematical research records. Review baseline.", " Foundational and mathematical research records.")


def bibitem(text, key):
    lines = text.split("\n")
    hit = [i for i, l in enumerate(lines) if l.startswith("\\bibitem{%s}" % key)]
    assert len(hit) == 1, key
    return lines[hit[0]] + "\n"


def run(root, ledger=None):
    root = Path(root)
    texts, rows = {}, []
    for f, cat, old, new in E:
        t = texts.setdefault(f, (root / f).read_text())
        if old.startswith("@bibitem:"):
            old = bibitem(t, old.split(":", 1)[1])
        assert t.count(old) == 1, (f, t.count(old), old[:90])
        if old == new:
            continue
        texts[f] = t.replace(old, new)
        rows.append((f, cat, old, new))
    for f, t in texts.items():
        (root / f).write_text(t)
    if ledger:
        out = ["# Version 0.11: ledger of changes to the text of version 0.10", "",
               "Categories: disclaimer (statement of what is not claimed); affirmative (limitation restated",
               "as a finding or an open question); status (development, verification or review commentary);",
               "section (section rewritten or removed).", ""]
        for i, (f, cat, old, new) in enumerate(rows, 1):
            out += [f"## {i}. {f} ({cat})", "", "Before:", "", "```latex", old.strip("\n"), "```", "",
                    "After:", "", "```latex" if new else "", new.strip("\n") if new else "(removed)", "```" if new else "", ""]
        Path(ledger).write_text("\n".join(out))
    print(len(rows), "changes applied")


if __name__ == "__main__":
    run(*sys.argv[1:])
