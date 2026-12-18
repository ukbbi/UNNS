#!/usr/bin/env python3
"""Build PROOF_DEPENDENCY_GRAPH.csv and stage3/DEPENDENCY_REVIEW.md.

Input : PROOF_DEPENDENCIES.csv (automatic textual-citation extract, kept unchanged as a separate record),
        THEOREM_CROSSWALK.csv, and the frozen REGISTER.md files (read only, for source lines).
Output: PROOF_DEPENDENCY_GRAPH.csv  (one row per edge; textual citations in their own column)
        stage3/DEPENDENCY_REVIEW.md (method, unresolved prerequisites, cycle check, chapter-order check)

Edge classes (Stage 3 packet): logical_prerequisite, inherited_result, classical_input,
computational_certificate, contextual_reference.  A citation is not a dependency: every edge of a reviewed
theorem carries a decision and a one-line scope.  Edges of theorems outside the reviewed set keep the class
'unclassified' and the review status 'unreviewed-textual'.
"""
import argparse
import csv
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)

LP, INH, CL, CERT, CTX = ("logical_prerequisite", "inherited_result", "classical_input",
                          "computational_certificate", "contextual_reference")

# Theorem-to-theorem decisions for reviewed theorems: (from, to) -> (class, scope).
D = {
    ("T36", "T28"): (LP, "domain and action formula F_w(x)=rho x iff D_w | x (v004 T28) used in part (1)"),
    ("T37", "T23"): (CTX, "motivating remark: multiplication forgets route and length; not used in the proof"),
    ("T37", "T29"): (CTX, "same remark as for T23"),
    ("T37", "T36"): (LP, "composition law and pair (D,rho) of T36(1) define the quotient; Reading refers to T36(2)"),
    ("T38", "T36"): (LP, "direct corollary of T36 and T37 (register wording)"),
    ("T38", "T37"): (LP, "(i) implies (ii),(iii) by T37(b)"),
    ("T52", "T51"): (LP, "the inequality in (a) is T51(c)"),
    ("T53", "T46"): (LP, "(a) is T46 with a weaker hypothesis; steps (b),(c) of the T46 proof are reused"),
    ("T53", "T49"): (CTX, "T53(b) replaces the withdrawn T49; supersession reference only"),
    ("T39", "T42"): (CTX, "forward note: the finiteness fact is used in T42; the logical edge is T42 to T39"),
    ("T40", "T39"): (LP, "completeness of the fibre rests on the bounds of T39"),
    ("T41", "T36"): (CTX, "comparison table entry only"),
    ("T41", "T37"): (LP, "factorization through pi in part (1) uses the universal property of T37"),
    ("T41", "T39"): (LP, "part (2) is T39 with the definition of beta"),
    ("T41", "T40"): (LP, "part (4) for k=2 comes from T40"),
    ("T41", "T43"): (LP, "part (4) witnesses for k=3..6 come from the census of T43 (same release; T43 is stated after T41)"),
    ("T42", "T39"): (LP, "enumeration of the fibre and its components uses T39 and its finiteness bound"),
    ("T44", "T45"): (CTX, "remark on the hypothesis; T45 uses T44, not the reverse"),
    ("T45", "T39"): (LP, "two components of the fibre graph (T39)"),
    ("T45", "T43"): (LP, "disjoint domain spectra of A and B (T43)"),
    ("T45", "T44"): (LP, "case k>=4 uses T44 to restrict the fibre to the product fibre"),
    ("T56", "T44"): (CTX, "T56 states T44 as the special case k>h(A_0); the register does not say that the proof of T56 uses T44"),
    ("T56", "T45"): (CTX, "T45 is the instance A_0=840; example of the enumeration"),
    ("T51", "T50"): (LP, "block words are singletons (T50) in the proof of freeness"),
    ("T54", "T46"): (LP, "non-multiplicativity contradicts T46"),
    ("T54", "T51"): (LP, "T51(c) separates e_p e_q from e_q e_p in U_k"),
    ("T54", "T53"): (LP, "T53(a) used together with T46 (left cancellative target)"),
    ("T47", "T46"): (LP, "part (1) is T46(a)"),
    ("T48", "T46"): (LP, "T46 gives f(x)^k=1"),
    ("T48", "T49"): (CTX, "table row cites the withdrawn T49; the row should read T53(b) (flagged U2)"),
    ("T49", "T46"): (LP, "withdrawn source; edge kept for traceability only: steps (b)-(d) of T46 with h in place of f"),
    ("T55", "T47"): (CTX, "Reading: contrast with the recurrence of T47"),
    ("T55", "T50"): (LP, "the word (pq)^m has only the adjacent pairs of T50"),
    ("T55", "T52"): (CTX, "Reading: together with T52"),
    ("T67", "T53"): (CTX, "wording clarification of T53(b); the proof of T67 is self-contained"),
    ("T67", "T58"): (LP, "only for the remark deducing J_{Z[i]}=F^x from T58; not used in T67(1)-(4)"),
    ("T67", "T63"): (CTX, "consistency remark (R=Z_2)"),
    ("T67", "T68"): (CTX, "instance verified in the evidence; forward reference; T67 does not use T68"),
    ("T67", "T69"): (CTX, "instance in the evidence; forward reference"),
    ("T67", "T70"): (CTX, "instance in the evidence; forward reference"),
    ("T67", "T71"): (CTX, "instance in the evidence; forward reference"),
    ("T68", "T67"): (LP, "T67(3): F^x/J_Z is torsion, so the universal object is F^x/J_Z^k"),
    ("T69", "T63"): (CTX, "comparison with the case R=Z_2"),
    ("T69", "T67"): (LP, "T67 applies once weak connectivity is shown; F^x/J_R trivial"),
    ("T69", "T70"): (CTX, "remark: connectivity of non-local domains and of complete DVRs; forward reference"),
    ("T70", "T62"): (CTX, "T70 strengthens T62 (diameter 2); not used"),
    ("T70", "T67"): (LP, "remark (b): the proof of T67 applies once two-step accessibility holds"),
    ("T70", "T69"): (LP, "remark (b), second proof of T69 uses the unit argument of T69(2); scope: that remark only"),
    ("T71", "T64"): (CTX, "for p=2 the formula specializes to T64; consistency check"),
    ("T71", "T69"): (LP, "T69 gives the universal group K^x/(K^x)^k"),
    ("T72", "T71"): (LP, "the orders of the universal groups are taken from T71"),
    ("T73", "T66"): (CTX, "T73 generalizes T66; its proof is independent"),
    ("T81", "T77"): (CTX, "Reading: the Liouville criterion of T77 is weaker"),
    ("T81", "T78"): (LP, "sharpness remark: the squaring schedule of T78(3); not used in the implication"),
    ("T81", "T84"): (CTX, "remark that the criterion is not necessary (T84); forward reference"),
    ("T82", "T78"): (LP, "part (c): the greedy dyadic expansion of T78"),
    ("T82", "T81"): (LP, "part (b) is the contrapositive of T81"),
    ("T83", "T81"): (LP, "the dichotomy applies T81 in the transcendental branch"),
    ("T84", "T77"): (LP, "case b=2^d: the schedule a_j=dj is realized by T77(1)"),
    ("T84", "T81"): (CTX, "remark: T81 is silent for a_j=j"),
    ("T84", "T83"): (CTX, "Reading: together with T83"),
    ("T84", "T86"): (LP, "general b: the schedule is realized by T86"),
    ("T80", "T46"): (LP, "classes in G_k are given by T46"),
    ("T80", "T76"): (CTX, "Reading: same limitation as T76(5)"),
    ("T80", "T77"): (LP, "the history of T77(1) is the object studied"),
    ("T87", "T76"): (CTX, "scope remark: T76 showed that one degree does not distinguish; not used"),
    ("T88", "T77"): (LP, "transcendence of the constructed limit, by T77 or by T81 (either)"),
    ("T88", "T80"): (LP, "the class formula is T80"),
    ("T88", "T81"): (LP, "transcendence of the constructed limit, by T77 or by T81 (either)"),
    ("T89", "T80"): (LP, "class formula and recovery of the schedule from the family"),
    ("T89", "T88"): (CTX, "Reading: contrast with T88"),
    # Edges of the two textual cycles of Chapter 4 (T26/T29 and T30/T35): decided by reading the cited relations
    # in the register sections of T26, T29, T30 and T35 (edge-level review, Stage 3 follow-up).
    ("T26", "T29"): (CTX, "Step 4 computes the 2-adic valuations of the two fragile pairs directly and remarks that this is the case k_max=3 of T29; the computation does not use T29"),
    ("T29", "T26"): (CTX, "consequence remark: the pair classification is the mechanism illustrated by the threshold law; not used in the proof of T29"),
    ("T30", "T35"): (CTX, "remark that the bounds are far from sharp (5<=T_3<=23 by T35); the statement and Proof A of T30 do not use T35"),
    ("T35", "T30"): (LP, "finiteness of T_l, the maximum of k_max over fragile words of length l, uses the uniform threshold K_l of T30"),
    ("T35", "T26"): (LP, "T_2=3 uses the pair classification of T26 (five pairs integral at k=3; only the three stable pairs for k>=4)"),
    ("T75", "T69"): (LP, "T69 gives weak connectivity and the universal group of a field"),
    ("T76", "T68"): (LP, "part (4): the universal group of A_k(Z)"),
    ("T76", "T75"): (CTX, "part (5): the pi-coordinates of T75 are destroyed in C"),
    ("T77", "T78"): (CTX, "remark: T78 shows the property is of the schedule, not of the architecture; forward reference"),
    ("T78", "T77"): (LP, "T77(1) realizes the dyadic schedules as admissible histories"),
    ("T79", "T78"): (LP, "the single dyadic history with normalized limit e^k is that of T78 for x=e"),
    ("T86", "T84"): (CTX, "example only: N_j=b^j has limit L_b, transcendental by T84; not in the proof"),
    ("T86", "T85"): (LP, "proof: padding is prepared by T85 with D=N_j^(k-1)"),
}

# Edges to nodes outside the T01..T89 set, for reviewed theorems: (from, to node, class, scope, location hint)
X = [
    ("T46", "IAS-I v002 T1", INH, "step (d): any two positive integers are joined by a chain of single steps; used for the group generated by M_k and for constancy of J (NOT_RERUN)"),
    ("T46", "results/t46_connectivity_certificates.csv (v007)", CERT, "explicit zigzag paths for k=2..10 (at most 14 steps); the finite part c=0 needs only that 1, 2, 3 are connected"),
    ("T46", "results/t46_window_orders.csv (v007)", CERT, "evidence (2): orders in finite windows; not used in the proof"),
    ("T53", "IAS-I v002 T1", INH, "connectivity of states in part (b) (NOT_RERUN)"),
    ("T43", "results/family_4_14_15.csv (v006)", CERT, "part (2): complete fibre {A,B} for k=2..20 (COMPUTED_EXACT); part (3) for k>20 is not proved"),
    ("T40", "census of fibres (v006)", CERT, "fibre completeness for k=2 by enumeration within the bounds of T39"),
    ("T45", "enumeration of multiplicative partitions (v007)", CERT, "74 multiplicative partitions of 840 and 1200 for the case k<=3"),
    ("T67", "results/gaussian_determinant_certificate.json (v010)", CERT, "finite certificate for J_{Z[i]}=F^x (minors 160, 32, 13, gcd 1); independent of T67(1)-(4)"),
    ("T68", "IAS-I v002 T1", INH, "connectivity of the signed-integer architecture (NOT_RERUN)"),
    ("T69", "IAS-I v002 T1", INH, "seed [2]=0 for non-local domains and the connectivity argument (NOT_RERUN; see C-v010-04)"),
    ("T70", "Hensel's lemma", CL, "lifting of roots for complete (Henselian suffices) discrete valuation rings"),
    ("T70", "BIA-I v002 BIA-14", CTX, "for k=2 the diameter statement is already BIA-14"),
    ("T71", "classical structure theorem for units of local fields", CL, "orders of K^x/(K^x)^k"),
    ("T72", "BIA-I v003 BIA-22", CTX, "BIA-22 distinguishes the two fields by another invariant; no dependence"),
    ("T77", "Liouville's criterion", CL, "part (2): approximation exponent unbounded implies transcendence"),
    ("T79", "Hermite's theorem (e transcendental)", CL, "transcendence of e, hence of e^k"),
    ("T80", "Liouville's criterion", CL, "part (2): Liouville-type schedule is transcendental"),
    ("T81", "Ridout's theorem (1957)", CL, "the implication limsup a_{m+1}/s_m>1 implies transcendence is Ridout's theorem applied to dyadic rationals (Lemma 0 provides the approximation)"),
    ("T81", "Roth's theorem; Liouville's criterion", CTX, "named in the Reading for comparison only"),
    ("T84", "Mahler-Manin theorem (Barre-Sirieix, Diaz, Gramain, Philibert 1996)", CL, "at least one of q, J(q) is transcendental; cited, not claimed as new"),
    ("T84", "identity j=(t+256)^3/t^2 (coefficientwise check)", CERT, "checked coefficientwise in the register"),
    ("T86", "Nesterenko 1996 (transcendence of sinh(pi)/pi)", CTX, "example only; CITED, used nowhere else"),
]

TARGET_RESOLVE = {}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workspace", default=WS)
    a = ap.parse_args()
    ws = a.workspace
    cw = {r["id"]: r for r in csv.DictReader(open(os.path.join(ws, "THEOREM_CROSSWALK.csv"), encoding="utf-8"))}
    tex = list(csv.DictReader(open(os.path.join(ws, "PROOF_DEPENDENCIES.csv"), encoding="utf-8")))

    reviewed = set()
    for i, r in cw.items():
        if int(r["primary_chapter"]) in (5, 6, 7, 8, 11, 14, 15, 16):
            reviewed.add(i)
    reviewed |= {"T75", "T76", "T77", "T78", "T79", "T85", "T86"}
    edge_only = {"T26", "T29", "T30", "T35"}  # edges decided for the cycle resolution; proofs not fully reviewed
    reviewed |= edge_only

    tex_map = {(e["from"], e["to"]): e for e in tex}
    problems = []
    rows = []
    for e in tex:
        f, t = e["from"], e["to"]
        loc = "%s:%s" % (cw[f]["source_register"], cw[f]["source_line"])
        if f in reviewed:
            if (f, t) not in D:
                problems.append("reviewed theorem %s has an undecided textual edge to %s" % (f, t))
                continue
            cls, scope = D[(f, t)]
            rows.append([f, t, "theorem", "theorem", cls, scope, "yes", e["occurrences"], e["kind"], "reviewed", loc, ""])
        else:
            rows.append([f, t, "theorem", "theorem", "unclassified", "", "yes", e["occurrences"], e["kind"],
                         "unreviewed-textual", loc, ""])
    for (f, t) in D:
        if (f, t) not in tex_map:
            problems.append("decision for an edge that is not in the textual extract: %s -> %s" % (f, t))
    for (f, node, cls, scope) in X:
        if f not in reviewed:
            problems.append("external edge from unreviewed theorem %s" % f)
        loc = "%s:%s" % (cw[f]["source_register"], cw[f]["source_line"])
        rows.append([f, node, "theorem", "external", cls, scope, "no", "", "", "reviewed", loc, ""])
    if problems:
        sys.exit("\n".join(problems))

    # flags
    flags = defaultdict(list)
    for r in rows:
        f, t, fk, tk, cls = r[:5]
        if tk == "theorem":
            if cw[t]["registry_class"].startswith("withdrawn"):
                flags[(f, t)].append("target_withdrawn")
            if cw[f]["registry_class"].startswith("withdrawn"):
                flags[(f, t)].append("source_withdrawn")
            if cls in (LP, INH) and r[8] == "forward_reference":
                flags[(f, t)].append("logical_edge_against_numbering")
            if cls in (LP, INH) and int(cw[t]["primary_chapter"]) > int(cw[f]["primary_chapter"]):
                flags[(f, t)].append("prerequisite_in_later_chapter")
            if cls == CTX and r[8] == "forward_reference":
                flags[(f, t)].append("contextual_forward_reference")
        if tk == "external" and cls == INH:
            flags[(f, t)].append("inherited_NOT_RERUN")
        if tk == "external" and cls == CL:
            flags[(f, t)].append("classical_cited_not_proved")
        if tk == "external" and cls == CERT:
            flags[(f, t)].append("certificate_not_rerun_in_review")
    for r in rows:
        r[11] = ";".join(flags.get((r[0], r[1]), []))

    out = os.path.join(ws, "PROOF_DEPENDENCY_GRAPH.csv")
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["from", "to", "from_kind", "to_kind", "edge_class", "scope_of_dependence", "textual_citation",
                    "citation_occurrences", "citation_kind", "review_status", "source_location_of_from", "flags"])
        w.writerows(rows)

    # ---- crosswalk column dependency_review (run after build_tables.py) -----------------------
    cwp = os.path.join(ws, "THEOREM_CROSSWALK.csv")
    with open(cwp, encoding="utf-8", newline="") as f:
        rd = csv.DictReader(f)
        fields = [c for c in rd.fieldnames if c != "dependency_review"] + ["dependency_review"]
        allrows = list(rd)
    for r in allrows:
        r["dependency_review"] = ("reviewed (edges of the Chapter 4 cycles only)" if r["id"] in edge_only else "reviewed (Stage 3)") if r["id"] in reviewed else "unreviewed-textual"
    with open(cwp, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(allrows)

    # ---- cycle check -----------------------------------------------------------------------
    def sccs(edges, nodes):
        idx, low, on, st, res, c = {}, {}, set(), [], [], [0]
        sys.setrecursionlimit(10000)

        def go(v):
            idx[v] = low[v] = c[0]
            c[0] += 1
            st.append(v)
            on.add(v)
            for w2 in edges.get(v, ()):
                if w2 not in idx:
                    go(w2)
                    low[v] = min(low[v], low[w2])
                elif w2 in on:
                    low[v] = min(low[v], idx[w2])
            if low[v] == idx[v]:
                comp = []
                while True:
                    x = st.pop()
                    on.discard(x)
                    comp.append(x)
                    if x == v:
                        break
                if len(comp) > 1:
                    res.append(sorted(comp))
        for v in sorted(nodes):
            if v not in idx:
                go(v)
        return res

    nodes = set(cw)
    text_edges = defaultdict(set)
    for e in tex:
        text_edges[e["from"]].add(e["to"])
    log_edges = defaultdict(set)
    for r in rows:
        if r[3] == "theorem" and r[4] in (LP, INH):
            log_edges[r[0]].add(r[1])
    c_text = sccs(text_edges, nodes)
    c_log = sccs(log_edges, nodes)

    # ---- review note -----------------------------------------------------------------------
    from collections import Counter
    cc = Counter((r[4], r[9]) for r in rows)
    rev = [r for r in rows if r[9] == "reviewed"]
    L = []
    L.append("# Proof-dependency review (Stage 3)\n")
    L.append("`PROOF_DEPENDENCY_GRAPH.csv` is the reviewed graph. `PROOF_DEPENDENCIES.csv` stays as the record of the automatic textual extraction; the graph keeps the textual citation in its own columns (`textual_citation`, `citation_occurrences`, `citation_kind`). A citation is never read as a dependency by itself.\n")
    L.append("## Method\n")
    L.append("For every theorem of the reviewed set the register section (statement, proof, reading, evidence) was read and each cited theorem was given one class and a one-line scope. The reviewed set is every theorem whose primary chapter is 5, 6, 7, 8, 11, 14, 15 or 16 (%d theorems), together with T75 to T79, T85 and T86, which are inputs of Chapters 14 to 16 (%d theorems in all, including T26, T29, T30 and T35 whose edges were decided for the cycle resolution). Edges of the other theorems keep the status `unreviewed-textual`; they are textual citations only and must not be used as proof dependencies.\n" % (len([i for i in reviewed if int(cw[i]['primary_chapter']) in (5,6,7,8,11,14,15,16)]), len(reviewed)))
    L.append("Classes: `logical_prerequisite` (the proof or the statement uses the cited result), `inherited_result` (a result of an earlier programme, NOT_RERUN here), `classical_input` (a named classical theorem, cited and not proved here), `computational_certificate` (a finite or exact computation recorded in the register; not re-run in this review), `contextual_reference` (comparison, motivation, forward reference, supersession note, or an instance; not used in the proof). Where a statement uses a result only in one remark or part, the scope column says so.\n")
    L.append("Limits of the review: the register text is the only source. A prerequisite that a proof uses without naming it cannot be seen by a citation scan; for the reviewed theorems the proofs were read for this (the examples found are in the list below), but no independent referee has re-derived the proofs. Frozen releases were not changed.\n")
    L.append("## Counts\n")
    L.append("| Class | Reviewed | Unreviewed |\n|---|---|---|")
    for cls in (LP, INH, CL, CERT, CTX, "unclassified"):
        L.append("| %s | %d | %d |" % (cls, cc[(cls, "reviewed")], cc[(cls, "unreviewed-textual")]))
    L.append("")
    L.append("Edges: %d in total (%d textual, %d added from the proofs). Textual extract after Stage 3: %d edges (2 removed, see U1)." % (len(rows), len(tex), len(X), len(tex)))
    L.append("")
    L.append("## Circular chains\n")
    if c_log:
        L.append("Logical graph (logical prerequisites and inherited results): **cycles found**: " + "; ".join(" - ".join(c) for c in c_log) + ".")
    else:
        L.append("Logical graph (logical_prerequisite and inherited_result edges between theorems): **no cycle** (strongly connected components computed over all 89 theorems).")
    L.append("")
    if c_text:
        L.append("Textual graph (all citations, as extracted): cycles exist: " + "; ".join(" - ".join(c) for c in c_text) + ". Each is a cycle only because of an edge classed `contextual_reference` in the reviewed graph:")
        for c in c_text:
            for f in c:
                for t in sorted(text_edges[f] & set(c)):
                    r = [x for x in rows if x[0] == f and x[1] == t][0]
                    L.append("  - %s -> %s: %s (%s)" % (f, t, r[4], r[5]))
    else:
        L.append("Textual graph: no cycle.")
    L.append("")
    L.append("## Unresolved prerequisites and flags\n")
    items = [
        ("U1", "Two false textual edges in the Stage 2 extract: `T57 -> T04` (\"ICA-I T04\") and `T62 -> T01` (\"IAS-I T1\") are citations of other programmes. They are removed from `PROOF_DEPENDENCIES.csv` (124 to 122 edges) and the extraction pattern in `scripts/build_tables.py` is corrected; the corrected pattern was checked against all 89 register sections (122 edges, no other difference). The two inherited sources are recorded as external nodes in the notation and crosswalk (T57: ICA-I T04; T62: IAS-I v002 T1)."),
        ("U2", "T48 cites the withdrawn T49 in the table row for independent maps. The row should read T53(b) in the manuscript; the register is frozen."),
        ("U3", "T46 uses IAS-I v002 T1 in step (d) (inherited, NOT_RERUN). The Stage 2 crosswalk did not list it in `external_inputs`; added. The same input is used by T53, T68 and T69 and, through T46, by every result that uses T46 (T47, T48, T54, T80, ...). The manuscript must show IAS-I v002 T1 as an inherited prerequisite of Chapter 7 and of Chapter 11."),
        ("U4", "Textual cycles exist (listed above). Among the reviewed theorems every one is closed only by a contextual edge (T39/T42, T44/T45, T67 to T71, T77/T78, and T81/T83/T84/T86, where T84 uses T86 logically and T86 cites T84 in an example). The two cycles of Chapter 4, T26/T29 and T30/T35, were resolved at the level of edges in the Stage 3 follow-up: T26 computes directly what T29 states in general (T26 to T29 is contextual), T29 cites T26 in a consequence remark; T30 cites T35 in a remark on sharpness (contextual), while T35 uses T30 and T26 logically. The logical order is T29, T26, T30, T35. The proofs of T26, T29 and T35 and Proof A of T30 were read for this; Proof B of T30 and the remaining proofs of Chapter 4 are not reviewed, and the complete proof review of Chapter 4 is still required."),
        ("U5", "T41 uses the census witnesses of T43 (same release, T43 stated after T41): the logical order in Chapter 6 puts T43 before T41."),
        ("U6", "T52 (Chapter 5 in the Stage 2 proposal) uses T51, and T53 uses T46 (both Chapter 7): see `ASSIGNMENT_REVIEW.md`; both are moved to Chapter 7."),
        ("U7", "T67: the remark deducing J_{Z[i]}=F^x uses the inherited T58 (and through it IAS-I v002 T1). It is not used in T67(1)-(4). The manuscript states T67 without this remark and gives the remark separately with its dependency."),
        ("U8", "Classical inputs are cited and not proved in the register: Hensel (T70), local-field unit structure (T71), Liouville (T77, T80), Hermite (T79), Ridout (T81), Mahler-Manin (T84). Schanuel's conjecture appears in no register theorem; it enters only in the Chapter 16 note, as a hypothesis."),
        ("U9", "T81 uses Ridout's theorem for the implication; the sharpness remark uses T78(3). Chapter 14 must cite T78 for the remark only."),
        ("U10", "Computational certificates (T40, T43, T45, T46, T67, T84) are recorded as edges; none was re-run for this review (frozen releases were not re-executed). T43(3), the statement for k>20, is not proved and has no certificate."),
        ("U11", "Of the 19 forward references of the textual extract, 14 come from reviewed or edge-reviewed theorems and were each decided: two are logical prerequisites against numbering (T41 to T43 within v006, T84 to T86 across v011 and v012) and twelve are contextual. The other five (from T08, T11, T20 and two from T74) belong to unreviewed theorems and stay unclassified."),
    ]
    for k, t in items:
        L.append("- **%s.** %s" % (k, t))
    L.append("")
    L.append("## Edges against chapter order\n")
    viol = [r for r in rows if "prerequisite_in_later_chapter" in r[11]]
    L.append("Edges of class logical_prerequisite or inherited_result whose target has a later primary chapter than its source (Stage 2 assignment): %d. They are resolved in `ASSIGNMENT_REVIEW.md`." % len(viol))
    for r in viol:
        L.append("- %s (Ch %s) -> %s (Ch %s): %s" % (r[0], cw[r[0]]["primary_chapter"], r[1], cw[r[1]]["primary_chapter"], r[5]))
    L.append("")
    with open(os.path.join(ws, "stage3", "DEPENDENCY_REVIEW.md"), "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(L))
    print("rows", len(rows), "reviewed", len(rev), "logical cycles", c_log, "textual cycles", c_text, "violations", len(viol))


if __name__ == "__main__":
    main()
