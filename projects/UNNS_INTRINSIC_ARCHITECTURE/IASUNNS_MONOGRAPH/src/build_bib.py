"""Writes manuscript/references.bib and manuscript/references.tex from one table. Standard library only."""
from pathlib import Path

B = "d4c598b8f7c5b671c7e44cd1605c8d262d033a34"
E = "859fe81bdea8d3d185790605ba4c9acbca028cf5"
ROOT = f"https://github.com/ukbbi/UNNS/tree/{B}/projects/UNNS_INTRINSIC_ARCHITECTURE"
OLD = f"https://github.com/ukbbi/UNNS/blob/{E}/projects"
C = "{UNNS Research Collective}"


def coll(key, label, title, how, path, note=""):
    return dict(key=key, label=label, type="misc", author=C, title=title, year="2026", howpublished=how,
                url=ROOT + path, note=f"Commit {B[:12]}" + (". " + note if note else ""))


R = [dict(key="UNNS_IA_BASE_2026", label="IA-BASE", type="misc", author=C, year="2026",
          title="Intrinsic Architecture of the UNNS Substrate: Foundational and Mathematical Research Collection",
          howpublished="GitHub research repository", url=ROOT,
          note=f"Commit {B}. Foundational and mathematical research records"),
     coll("UNNS_IA_F", "IA-F", "Foundations of the investigation of intrinsic architecture", "UNNS Research Collection", "/FOUNDATIONS")]
for v, t in enumerate(["Structural Identity and Access Independence", "Intrinsic Reconstruction of Arithmetic",
                       "Relational Definability and Arithmetic Reconstruction", "Global Structural Accessibility",
                       "Structural Identity and Information Geometry", "Intrinsic Self-Embeddings and Structural Scale"], 1):
    R.append(coll(f"UNNS_IAS_I_v00{v}", f"IAS-v00{v}", t, "UNNS Research Collection", f"/IAS-I/IAS-I_v00{v}"))
for key, label, title, path in [
    ("UNNS_IS", "IS", "Induced Structures in the UNNS Substrate, monograph v1.1", "UNNS_INDUCED_STRUCTURES/UNNS_Induced_Structures_Monograph/UNNS_Induced_Structures_Monograph_v1.1.pdf"),
    ("UNNS_ANS_I", "ANS-I", "Analytic Structures of the UNNS Substrate: foundational analytic results", "UNNS_ANALYTIC_STRUCTURES/02_INVESTIGATIONS/ANS_I/v001/PROOFS.md"),
    ("UNNS_ANS_II", "ANS-II", "Analytic Structures of the UNNS Substrate: extensions of the analytic theory", "UNNS_ANALYTIC_STRUCTURES/02_INVESTIGATIONS/ANS_II/v001/PROOFS.md"),
    ("UNNS_ISH", "ISH", "UNNS Intrinsic--Selected Hierarchy, v1.4", "UNNS_Intrinsic_Selected_Hierarchy/UNNS_Intrinsic_Selected_v1_4.tex"),
    ("UNNS_CR", "CR", "UNNS Common Refinement: route traceability equivalence", "UNNS_COMMON_REFINEMENT/05_UNNS/definitions/ROUTE_TRACEABILITY_EQUIVALENCE.md"),
    ("UNNS_SCALE_I", "SCALE", "UNNS-SCALE-I, theory v001", "UNNS_SCALE/releases/UNNS-SCALE-I/THEORY/UNNS_SCALE_I_THEORY_v001.md"),
    ("UNNS_SCALE_I_v002", "SCALE2", "UNNS-SCALE-I, theory v002", "UNNS_SCALE/releases/UNNS-SCALE-I_v002/THEORY/UNNS_SCALE_I_THEORY_v002.md"),
    ("UNNS_U4", "U4", "UNNS Arithmetic Dynamics, U4 specification v001", "UNNS_ARITHMETIC_DYNAMICS/04_symbolic_dynamics/UNNS_U4_SPEC_v001/manuscript/UNNS_U4_SPEC_v001.tex"),
    ("UNNS_GIG", "GIG-I", "UNNS Generative Information Geometry", "UNNS_Generative_Information_Geometry/GIG_I_v001/THEORY/THEOREMS.md")]:
    R.append(dict(key=key, label=label, type="misc", author=C, title=title, year="2026",
                  howpublished="UNNS research repository", url=f"{OLD}/{path}", note=f"Commit {E[:12]}"))
AD = "UNNS_ARITHMETIC_DYNAMICS/Manuscripts"
for key, label, title, path in [
    ("UNNS_GEOM", "GEOM", "UNNS arithmetic graph geometry, v1.4", AD + "/UNNS_GRAPH_GEOMETRY_v004/unns_graph_geometry_v1_4.pdf"),
    ("UNNS_ENT", "ENT", "UNNS arithmetic graph entropy, v1.5", AD + "/UNNS_GRAPH_ENT_v006/unns_graph_entropy_v1_5.pdf"),
    ("UNNS_PV", "PV", "UNNS prime-valuation dynamics, v1.2", AD + "/UNNS_PRIME_DYN_v003/unns_prime_valuation_dynamics_v1_2.pdf"),
    ("UNNS_ADJ", "ADJ", "UNNS autonomous aperiodicity, v2.7", AD + "/UNNS_AUT_APER_v009/unns_autonomous_aperiodicity_v2_7.pdf"),
    ("UNNS_U2FP", "U2FP", "UNNS Arithmetic Dynamics, U2-FP v001", "UNNS_ARITHMETIC_DYNAMICS/02_routes_selectors/UNNS_U2_FP_v001/UNNS_U2_FP_v001.pdf"),
    ("UNNS_GEO_I", "GEO-I", "UNNS Higher-Dimensional Geometry", "UNNS_Higher-Dimensional%20Geometry/README.md"),
    ("UNNS_GIG_INFO", "GIG-INFO", "UNNS Generative Information Geometry: self-contained results, v006", "UNNS_Generative_Information_Geometry/GIG_INFO_v006/THEORY/SELF_CONTAINED_RESULTS.md"),
    ("UNNS_SCALE_v005", "SCALE5", "UNNS-SCALE-I, theory v005", "UNNS_SCALE/releases/UNNS-SCALE-I_v005/THEORY/UNNS_SCALE_I_THEORY_v005.md"),
    ("UNNS_SCALE_v010", "SCALE10", "UNNS-SCALE-I, theory v010", "UNNS_SCALE/releases/UNNS-SCALE-I_v010/THEORY/UNNS_SCALE_I_THEORY_v010.md"),
    ("UNNS_SCALE_v011", "SCALE11", "UNNS-SCALE-I, theory v011", "UNNS_SCALE/releases/UNNS-SCALE-I_v011/THEORY/UNNS_SCALE_I_THEORY_v011.md"),
    ("UNNS_SCALE_v014", "SCALE14", "UNNS-SCALE-I, theory v014", "UNNS_SCALE/releases/UNNS-SCALE-I_v014/THEORY/UNNS_SCALE_I_THEORY_v014.md"),
    ("UNNS_SCR", "SCR", "UNNS Structural Complexity Reduction", "structural_complexity_reduction/README.md"),
    ("UNNS_YM", "YM", "UNNS Yang--Mills Structural--Spectral Research", "UNNS_YM_STRUCTURAL_SPECTRAL/README.md")]:
    R.append(dict(key=key, label=label, type="misc", author=C, title=title, year="2026",
                  howpublished="UNNS research repository", url=f"{OLD}/{path}", note=f"Commit {E[:12]}"))
S = "7924109bb51c5d5b54c04fad12bbf84ebfc6fb4a"
NEW = f"https://github.com/ukbbi/UNNS/blob/{S}/projects"
GG = "UNNS_Generative_Geometry/MANUSCRIPT_WORKSPACE/"
MF = "UNNS_MATH_FOUNDATIONS/Manuscript/"
for key, label, title, path in [
    ("UNNS_MF1", "MF-I", "The Mathematical Foundations of the UNNS Substrate, volume I", MF + "UNNS_Math_Foundations_Vol_I/UNNS_Math_Foundations_Vol_I.pdf"),
    ("UNNS_MF2", "MF-II", "The Mathematical Foundations of the UNNS Substrate, volume II", MF + "UNNS_Math_Foundations_Vol_II/UNNS_Math_Foundations_Vol_II.pdf"),
    ("UNNS_GEOGEN1", "GG-I", "Arithmetic transport and dimensional obstructions in UNNS occurrence geometry, v0.4", GG + "PAPER_I_TRANSPORT/PAPER_I_TRANSPORT_v0.4.pdf"),
    ("UNNS_GEOGEN2", "GG-II", "The geometry of generation: histories, v0.4", GG + "PAPER_II_HISTORIES/PAPER_II_HISTORIES_v0.4.pdf"),
    ("UNNS_GEOGEN3", "GG-III", "The geometry of generation: collective evolution, v0.4", GG + "PAPER_III_EVOLUTION/PAPER_III_EVOLUTION_v0.4.pdf"),
    ("UNNS_GEOGEN4", "GG-IV", "The geometry of generation in the UNNS Substrate: a mathematical synthesis, v0.5", GG + "PAPER_IV_SYNTHESIS/PAPER_IV_SYNTHESIS_v0.5.pdf"),
    ("UNNS_ECHO", "ESC", "Recursive projection and structural admissibility: from complex echoes to predictive boundaries", "complex_echoes_and_admissibility/synthesis/esc_i_synthesis_manuscript_v2.pdf"),
    ("UNNS_RS_F", "RS-F", "Foundations of the UNNS Substrate: from universal admissibility to structural regime theory", "regime_synthesis/Foundations%20of%20the%20UNNS%20Substrate.pdf"),
    ("UNNS_RS_NATURE", "RS-N", "Nature as structural motion: a cross-domain UNNS synthesis", "regime_synthesis/Nature%20as%20Structural%20Motion%20%E2%80%94%20A%20Cross-Domain%20UNNS%20Synthesis.pdf")]:
    R.append(dict(key=key, label=label, type="misc", author=C, title=title, year="2026",
                  howpublished="UNNS research repository", url=f"{NEW}/{path}", note=f"Commit {S[:12]}"))
R.append(coll("UNNS_IA001", "IA-001", "Intrinsic Architecture, first synthesis investigation IA-001: proofs", "UNNS Research Collection",
              "/FOUNDATIONS/09_SYNTHESIS/IA-001/PROOFS.md"))
R += [
    dict(key="KotaniSunada2000", label="KS00", type="article", author="Kotani, Motoko and Sunada, Toshikazu", title="Zeta functions of finite graphs",
         journal="Journal of Mathematical Sciences, University of Tokyo", volume="7", number="1", pages="7--25", year="2000"),
    dict(key="Wigert1907", label="Wig07", type="article", author="Wigert, Severin", title="Sur l'ordre de grandeur du nombre des diviseurs d'un entier",
         journal="Arkiv f{\\\"o}r Matematik, Astronomi och Fysik", volume="3", number="18", pages="1--9", year="1907"),
    dict(key="MorseHedlund1940", label="MH40", type="article", author="Morse, Marston and Hedlund, Gustav A.", title="Symbolic dynamics II. Sturmian trajectories",
         journal="American Journal of Mathematics", volume="62", pages="1--42", year="1940"),
    dict(key="DershowitzManna1979", label="DM79", type="article", author="Dershowitz, Nachum and Manna, Zohar", title="Proving termination with multiset orderings",
         journal="Communications of the ACM", volume="22", number="8", pages="465--476", year="1979")]
R += [
    dict(key="Gaifman1982", label="Gai82", type="article", author="Gaifman, Haim", title="On local and non-local properties",
         journal="Proceedings of the Herbrand Symposium, Studies in Logic and the Foundations of Mathematics 107, North-Holland", pages="105--135", year="1982"),
    dict(key="Hanf1965", label="Han65", type="article", author="Hanf, William", title="Model-theoretic methods in the study of elementary logic",
         journal="The Theory of Models, North-Holland", pages="132--145", year="1965"),
    dict(key="Robinson1949", label="Rob49", type="article", author="Robinson, Julia", title="Definability and decision problems in arithmetic",
         journal="Journal of Symbolic Logic", volume="14", number="2", pages="98--114", year="1949"),
    dict(key="Skolem1930", label="Sko30", type="article", author="Skolem, Thoralf", title="{\\\"U}ber einige Satzfunktionen in der Arithmetik",
         journal="Skrifter Vitenskapsakademiet i Oslo, I", number="7", pages="1--28", year="1930"),
    dict(key="Mostowski1952", label="Mos52", type="article", author="Mostowski, Andrzej", title="On direct products of theories",
         journal="Journal of Symbolic Logic", volume="17", pages="1--31", year="1952"),
    dict(key="GKP1994", label="GKP94", type="book", author="Graham, Ronald L. and Knuth, Donald E. and Patashnik, Oren",
         title="Concrete Mathematics", edition="Second", publisher="Addison-Wesley", year="1994"),
    dict(key="Marker2002", label="Mar02", type="mono", author="Marker, David", title="Model Theory: An Introduction",
         publisher="Graduate Texts in Mathematics 217, Springer", year="2002"),
    dict(key="AshKnight2000", label="AK00", type="mono", author="Ash, C. J. and Knight, J.",
         title="Computable Structures and the Hyperarithmetical Hierarchy",
         publisher="Studies in Logic and the Foundations of Mathematics 144, Elsevier", year="2000"),
    dict(key="Immerman1999", label="Imm99", type="mono", author="Immerman, Neil", title="Descriptive Complexity",
         publisher="Graduate Texts in Computer Science, Springer", year="1999"),
    dict(key="FaginStockmeyerVardi1995", label="FSV95", type="article", author="Fagin, Ronald and Stockmeyer, Larry J. and Vardi, Moshe Y.",
         title="On monadic NP vs.\\ monadic co-NP", journal="Information and Computation", volume="120", number="1",
         pages="78--92", year="1995"),
    dict(key="Lothaire2002", label="Lot02", type="mono", author="Lothaire, M.", title="Algebraic Combinatorics on Words",
         publisher="Encyclopedia of Mathematics and its Applications 90, Cambridge University Press", year="2002"),
    dict(key="PytheasFogg2002", label="PF02", type="mono", author="Pytheas Fogg, N.",
         title="Substitutions in Dynamics, Arithmetics and Combinatorics",
         publisher="Lecture Notes in Mathematics 1794, Springer", year="2002"),
    dict(key="Montalban2015", label="Mon15", type="article", author="Montalb{\\'a}n, Antonio", title="A robuster Scott rank",
         journal="Proceedings of the American Mathematical Society", volume="143", number="12", pages="5427--5436", year="2015"),
    dict(key="AlvirEtAl2021", label="AGHT21", type="article",
         author="Alvir, Rachael and Greenberg, Noam and Harrison-Trainor, Matthew and Turetsky, Dan",
         title="Scott complexity of countable structures", journal="Journal of Symbolic Logic", volume="86", number="4",
         pages="1706--1720", year="2021"),
    dict(key="Sierpinski1920", label="Sie20", type="article", author="Sierpi{\\'n}ski, Wac{\\l}aw",
         title="Sur une propri{\\'e}t{\\'e} topologique des ensembles d{\\'e}nombrables denses en soi",
         journal="Fundamenta Mathematicae", volume="1", pages="11--16", year="1920"),
    dict(key="Kechris1995", label="Kec95", type="mono", author="Kechris, Alexander S.", title="Classical Descriptive Set Theory",
         publisher="Graduate Texts in Mathematics 156, Springer", year="1995")]

out = Path(__file__).resolve().parent.parent / "manuscript"
bib = []
for r in R:
    body = ",\n".join(f"  {k:12s} = {{{v}}}" for k, v in r.items() if k not in ("key", "label", "type"))
    bib.append(f"@{'book' if r['type'] == 'mono' else r['type']}{{{r['key']},\n{body}\n}}")
(out / "references.bib").write_text("\n\n".join(bib) + "\n", encoding="utf-8")


def name(a):
    if a == C:
        return "UNNS Research Collective"
    return ", ".join(" ".join(reversed(p.split(", "))) for p in a.split(" and "))


tex = ["\\begin{thebibliography}{99}", "\\setlength{\\itemsep}{3pt}"]
for r in R:
    s = f"\\bibitem{{{r['key']}}} {name(r['author'])}. "
    if r["type"] == "article":
        s += f"{r['title']}. \\emph{{{r['journal']}}}" + (f" {r['volume']}" if "volume" in r else "") + \
             (f", no.~{r['number']}" if "number" in r else "") + f" ({r['year']}), {r['pages']}."
    elif r["type"] == "mono":
        s += f"\\emph{{{r['title']}}}. {r['publisher']}, {r['year']}."
    elif r["type"] == "book":
        s += f"\\emph{{{r['title']}}}, {r['edition'].lower()} edition. {r['publisher']}, {r['year']}."
    else:
        s += f"\\emph{{{r['title']}}}. {r['howpublished']}, {r['year']}. {r['note']}.\\newline\\url{{{r['url']}}}"
    tex.append(s)
tex.append("\\end{thebibliography}")
(out / "references.tex").write_text("\n".join(tex) + "\n", encoding="utf-8")
