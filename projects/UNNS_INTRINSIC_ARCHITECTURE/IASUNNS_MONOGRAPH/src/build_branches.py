"""Writes the register of the four-branch integration and the atlas/access map. Standard library only."""
import csv, sys
from pathlib import Path
root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
S = "7924109bb51c5d5b54c04fad12bbf84ebfc6fb4a"
MF1 = "projects/UNNS_MATH_FOUNDATIONS/Manuscript/UNNS_Math_Foundations_Vol_I/UNNS_Math_Foundations_Vol_I.tex"
MF2 = "projects/UNNS_MATH_FOUNDATIONS/Manuscript/UNNS_Math_Foundations_Vol_II/"
GG = "projects/UNNS_Generative_Geometry/MANUSCRIPT_WORKSPACE/"
GG1, GG2, GG3, GG4 = (GG + p for p in ("PAPER_I_TRANSPORT/", "PAPER_II_HISTORIES/", "PAPER_III_EVOLUTION/", "PAPER_IV_SYNTHESIS/"))
ESC = "projects/complex_echoes_and_admissibility/synthesis/esc_i_synthesis_manuscript_v2.pdf"
RS = "projects/regime_synthesis/"
F, C, R, B = "full development", "mathematical correspondence", "scholarly reference", "scope boundary"
cols = ["id", "branch", "result", "source_path", "source_locator", "hypotheses", "source_standing", "treatment", "monograph_location", "relation_to_monograph", "state"]
rows = []
def add(i, br, res, path, loc, hyp, st, tr, where, rel):
    rows.append([i, br, res, path, loc, hyp, st, tr, where, rel, "VERIFIED AS STATED IN MONOGRAPH" if tr == "full development" else "NOT REVIEWED"])
M = "Mathematical Foundations"
add("MF-01", M, "occurrence multiplicity and square-root reduction", MF1, "cor:mult; thm:sqrtpart", "a/b reduced", "proved", C, "Ch. 26, after Theorem 26.1", "completes the occurrence fibre theorem")
add("MF-02", M, "common values of a set of labels", MF1, "thm:pair; thm:coll", "finite non-empty label set", "proved", F, "Theorem 26.5", "restated for any finite label set, without reference to a base value")
add("MF-03", M, "no least common descendant; no greatest common ancestor", MF1, "thm:nojoin; prop:nomeet", "descent in G_2", "proved by finite exhaustive enumeration", F, "Theorem 26.6", "new order-theoretic property of the architecture")
add("MF-04", M, "incompatibility of stationarity and weak partner independence", MF1, "thm:incompat", "value-valued rules on all distinct pairs; Dirichlet", "proved", F, "Theorem 26.7", "limit of intrinsic composition of nestings")
add("MF-05", M, "no equivariant occurrence selector; all admissible and label-blind rules", MF1, "thm:noselector; thm:star-family; thm:blind", "permutation group on each fibre", "proved", C, "text after Theorem 26.7", "stated without full classification")
add("MF-06", M, "fibre rigidity and three-route shapes", MF1, "thm:int-three; thm:shape; thm:signature; thm:infinite", "weighted fibre graph", "proved", R, "cited with the treatise", "internal geometry of single fibres; not needed for the arguments")
add("MF-07", M, "anchor-route joins", MF1, "thm:semi; thm:absorb; prop:jref", "declared anchor-route domain", "proved on a declared domain", R, "cited with the treatise", "depends on an added route domain")
add("MF-08", M, "collective successor: retention and monotonicity", MF2, "volume II", "C is an adopted rule", "proved", F, "Proposition 28.6", "second evolution on the same occurrences")
add("MF-09", M, "integer states with G=1: eventual x(n+3)=4x(n)", MF2, "volume II, regime I; also GG-III thm:B2T6, prop:B2T7", "x positive integer divisible by 4", "proved in source; self-contained proof written here", F, "Theorem 28.7", "links the collective evolution with the translation x->4x")
add("MF-10", M, "eventual exact scaling; persistent regimes; transient bounds; certification limits", MF2, "volume II", "rational states", "proved with stated computational certificates", R, "Ch. 28, last paragraph", "universal period 3 is false and is stated as false")
G = "Generative Geometry"
add("GG-01", G, "occurrence indices do not determine the relation lattice", GG3, "thm:R3T1", "two reduced rationals", "proved", C, "Ch. 26", "geometry carries more than the index list")
add("GG-02", G, "planar monotonicity and rank-three failure of realised containment", GG1, "thm:planar; thm:C1", "nested lattices, common box", "proved", C, "Ch. 26", "embedding of arithmetic information into geometry is not monotone")
add("GG-03", G, "every valuation kernel vector is realised by two histories", GG2, "thm:kernel; thm:realise", "non-zero relation", "proved", F, "Proposition 26.4", "converse side of common refinement")
add("GG-04", G, "factorisation and obstruction form of determination", GG4, "lem 2.5", "maps of sets", "elementary", C, "Ch. 30", "organising form for negative results")
add("GG-05", G, "thresholds, swap criteria, feeding digraphs, block factorisation", GG2, "thm:threshold ff.", "finite label contents", "proved or finite-exact as marked", R, "cited with GG-II", "history topology beyond Ch. 26 and the GIG results already used")
add("GG-06", G, "cell transport criteria, slab criterion, finite censuses", GG1, "thm:cell-transport; thm:slab-ii", "added cell rules", "proved or finite-exact as marked", B, "not reproduced", "geometry defined by additional attaching rules")
add("GG-07", G, "evolution of complexes along collective orbits", GG3, "main theorems", "added cell rules", "proved or finite-exact as marked", B, "not reproduced", "same; no universal law claimed in source")
E = "Complex Echoes and Admissibility"
add("CE-01", E, "escape radius under bounded projection error", ESC, "Theorem B", "dominant eigen-coordinate, |e_n|<=h", "proved; sufficient condition only", F, "Proposition 26.8", "projected recursion; one-coordinate form")
add("CE-02", E, "regime of projected map not determined by spectrum; observation traps", ESC, "sections 3, 7", "rational 2x2 systems", "counterexamples proved or exact", C, "Ch. 26", "parallel to finite observation (Ch. 17); no map to G_2")
add("CE-03", E, "phase inletting theorem; rules AR-1..3.1; PRD-1 counts", ESC, "sections 4-8", "as stated in source", "mixed: theorems, finite confirmations, one falsified rule", B, "not reproduced", "concerns real linear recursions; source states no equivalence with other admissibility criteria")
add("CE-04", E, "complex numbers as derived structure", ESC, "section 10", "-", "not established (source)", B, "not reproduced", "source does not establish unique emergence")
S_ = "Regime Synthesis"
add("RS-01", S_, "universal structural inequality on ordered ladders", RS + "Foundations of the UNNS Substrate.pdf", "section 3", "ordered numerical ladders", "empirical, corpus-scoped; definitions need review (see review note R09)", B, "Ch. 30, empirical investigations", "no structure-preserving map to the architecture")
add("RS-02", S_, "taxonomy of structural motion across thirteen branches", RS + "Nature as Structural Motion — A Cross-Domain UNNS Synthesis.pdf", "sections 5-13", "branch-specific", "interpretation tier (source)", B, "Ch. 30, empirical investigations", "shared vocabulary only")
add("RS-03", S_, "individual branches (turbulence, recurrence, plasma, boundary continuity, charge routing, confinement, cosmology, extreme transitions, galaxies, non-crossability, predictive search, stellar, time crystals)", RS, "topic folders", "branch protocols", "empirical or branch-scoped theorems; NOT_REVIEWED here", B, "not reproduced", "outside the intrinsic architecture as defined")
(root / "registers").mkdir(exist_ok=True)
with open(root / "registers/BRANCH_INTEGRATION.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(cols + ["commit"]); w.writerows(r + [S] for r in rows)

O = {1: "Part I", 2: "Part II; Ch. 25", 3: "Ch. 27", 4: "Ch. 28", 5: "Ch. 26 (Theorems 26.1, 26.5, 26.7)", 6: "Part I; Ch. 29", 7: "Part I; Ch. 25", 8: "Part II", 9: "Part I", 10: "Ch. 25", 11: "Parts II-III; Ch. 25", 12: "Parts II-III", 13: "Ch. 17", 14: "Ch. 17", 15: "Ch. 27; Ch. 30", 16: "Ch. 27", 17: "Ch. 25; Ch. 27", 18: "Ch. 28", 19: "Ch. 28 (Theorem 28.4)", 20: "Ch. 28 (cited certificate)", 21: "Ch. 28", 22: "Ch. 25; Ch. 27", 23: "Part VI; Ch. 25", 24: "Ch. 25; Ch. 26 (Proposition 26.4)", 25: "Ch. 25 (Theorem 25.5)"}
A = {1: "Introduction; Part I", 2: "Parts II-III; Ch. 25", 3: "Ch. 27", 4: "Ch. 28", 5: "Ch. 25; Ch. 27", 6: "Ch. 26 (cell rules, scope stated)", 7: "Ch. 26", 8: "Part I; Ch. 29", 9: "Ch. 30, empirical investigations (scope boundary; not developed)", 10: "Ch. 25", 11: "Ch. 25", 12: "Ch. 17", 13: "Ch. 28", 14: "Ch. 28 (cited certificate)", 15: "Part VI"}
src = Path(sys.argv[2])
out = []
for fn, key, table in (("02_ATLAS/OBJECTS.csv", "object_id", O), ("04_ACCESS/MECHANISMS.csv", "access_id", A)):
    recs = list(csv.DictReader(open(src / fn, encoding="utf-8-sig")))
    assert len(recs) == len(table)
    for r in recs:
        n = int(r[key].split("-")[1])
        out.append([r[key], r.get("name") or r.get("mechanism"), table[n], "PENDING"])
with open(root / "registers/ATLAS_ACCESS_MAP.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["record", "name", "monograph_location", "state"]); w.writerows(out)
print(len(rows), "branch records;", len(out), "atlas and access records")
