"""Builds registers/FOUNDATIONS_COVERAGE.csv and .md from the records of the foundational collection.
Usage: python3 build_foundations.py <FOUNDATIONS folder at the pinned commit> <monograph folder>
Standard library only."""
import collections, csv, re, sys
from pathlib import Path

SHA = "d4c598b8f7c5b671c7e44cd1605c8d262d033a34"
src, out = Path(sys.argv[1]), Path(sys.argv[2])


def read(p):
    return list(csv.DictReader(open(src / p, encoding="utf-8-sig")))


FULL = "incorporated with full mathematical development"
CORR = "integrated through established correspondences"
CITE = "cited from earlier works"
HYP = "remaining hypothetical or open"
PEND = "not yet integrated"
NOT = "not to be stated (correction required)"

aux = (out / "manuscript/iasunns.aux").read_text(encoding="utf-8", errors="replace")


def num(label):
    m = re.search(r"\\newlabel\{" + re.escape(label) + r"\}\{\{([^}]*)\}", aux)
    assert m, label
    return m[1]


# record id -> (category, place, note)
def T(label, kind="Theorem"):
    return f"{kind} {num(label)}"


P = "Proposition"
C_ = "Corollary"
CH = lambda label: "Chapter " + num(label)
M = {
    "SR-01": (FULL, T("new:separation", P), ""),
    "SR-02": (CORR, f"{T('new:oddprime', C_)}; {T('new:components')}", "dependence on the branch family shown by theorem"),
    "SR-03": (CORR, f"{T('src:v1:C3.1', C_)}; {T('new:fixed')}", "uniqueness of the label from the ratio; the final clause of the source sentence is not stated"),
    "SR-04": (CORR, f"Chapter 1; {T('new:parity')}", "immediate from the form of r_N; used in proofs, not stated as a separate theorem"),
    "SR-05": (CORR, T("src:v1:C3.1", C_), "distinct labels have distinct ratios"),
    "SR-06": (CORR, CH("ch:selected"), "growth by a factor at least 4 stated and used"),
    "SR-07": (FULL, "Chapter 1", "least source K(w), for every grammar"),
    "SR-08a": (FULL, T("new:successor"), "all nine identity families printed"),
    "SR-08b": (FULL, T("new:doubling"), ""),
    "SR-08c": (FULL, T("new:squares"), "all twenty-four identity families printed"),
    "SR-09": (FULL, T("new:degrees", P), "neighbour count for every k also after Proposition " + num("src:v5:P6")),
    "SR-10": (FULL, f"{T('new:degrees', P)}; {T('new:girth')}; {T('new:connected', C_)}", "was connectivity only in version 0.6"),
    "SR-11": (FULL, T("new:degrees", P), ""),
    "SR-12": (FULL, f"{T('src:v5:P6', P)}; {T('new:stable', P)}", "edges preserved; distances non-increasing under divisibility"),
    "SR-13": (FULL, T("new:doubling"), ""),
    "SR-14": (FULL, T("new:logdist", C_), ""),
    "SR-15": (CORR, "Chapter " + num("ch:synthesis"), "stated as the methodological separation of architecture and traversal"),
    "SR-16": (FULL, T("new:projection", P), ""),
    "SR-17": (FULL, T("new:projection", P), ""),
    "SR-18": (FULL, "after " + T("new:projection", P), "both collisions, with figure"),
    "SR-19": (FULL, T("new:induced"), ""),
    "SR-20": (FULL, f"{T('new:cubic')}; {T('new:gap', P)}", "proof written out"),
    "SR-21": (FULL, T("new:identity"), ""),
    "SR-22": (CORR, "after " + T("new:identity"), "x=64 and x=729"),
    "SR-23": (FULL, T("new:unbounded", C_), ""),
    "SR-24": (CORR, "after " + T("new:window"), "follows from the stronger two-sided order"),
    "SR-25": (FULL, T("new:gap", P), "simplicity and asymptotics proved in the text"),
    "SR-26": (FULL, T("new:cubic"), "proof for all m in the text"),
    "SR-27": (FULL, T("new:primefire"), ""),
    "SR-28": (FULL, T("new:maxpp"), "proof in the text"),
    "SR-29": (CITE, CH("ch:selected"), "computer-assisted certificate cited, not rerun"),
    "SR-30": (CORR, "after " + T("new:separation", P), ""),
    "SR-31": (FULL, T("new:separation", P), ""),
    "SR-33": (FULL, T("new:lifting", P), ""),
    "IA1-P1": (FULL, T("new:placement", P), "stated for every k; includes the generality qualification"),
    "IA1-P2": (FULL, f"{T('new:stable', P)}; {T('new:stable-inf', C_)}", "stated for every k"),
    "IA1-P3": (FULL, f"{T('new:two-words', 'Lemma')}; {T('new:doubling3')}", ""),
    "IA1-P4": (FULL, f"{T('new:oddgirth')}; {T('new:oddprime', C_)}; {T('new:doubling7', P)}", "d_S(1,2)=7 rests on an exact finite search"),
    "IA1-P5": (FULL, T("new:finitecap"), ""),
    "IA1-P6": (FULL, f"{T('new:components')}; {T('new:connected', C_)}", ""),
    "IA1-P7": (FULL, T("new:induced"), ""),
    "IA1-P8": (FULL, T("new:projadj"), ""),
    "IA1-P9": (FULL, T("new:universal"), ""),
    "IA1-P10": (FULL, T("new:classbounds"), ""),
    "IA1-P11": (FULL, T("new:window"), ""),
    "IA1-C12": (FULL, T("new:fixed"), "finite certificate, recomputed by check_part7.py"),
    "T-001": (FULL, T("new:unbounded", C_), "same content as SR-23"),
    "T-002": (FULL, T("new:maxpp"), "same content as SR-28"),
    "T-003": (FULL, f"Theorems {num('new:doubling')}, {num('new:successor')}, {num('new:squares')}", ""),
    "T-004": (CITE, "after " + T("new:excursion", C_), "finite certificates of the scale releases, not rerun"),
    "T-005": (CITE, f"{T('new:fibre')} and the following paragraph", "fibre theorem proved; embedding and topology results cited"),
    "T-006": (FULL, T("new:72", "Example"), ""),
    "T-007": (FULL, T("new:counts"), "finite certificate, recomputed"),
    "T-008": (CITE, "after " + T("new:counts"), "nerve duality cited with its hypothesis"),
    "T-009": (CORR, f"{T('new:primal')}; {T('new:rankone')}", "elementary criterion and rank one proved; affine and omnific results cited; specialist review of the omnific mechanism outstanding at source"),
}
NOTES = {}
rows = []


def add(rid, kind, title, state, cat, place="", note=""):
    rows.append({"Record": rid, "Kind": kind, "Content": " ".join(title.split())[:160], "Source state": state,
                 "Category": cat, "Place in the monograph": place, "Note": note, "Commit": SHA})


results = read("09_SYNTHESIS/IA-001/RESULTS.csv")
for r in results:
    rid, state = r["result_id"], r["review_status"]
    if rid == "SR-32":
        cat, place, note = NOT, "", "the Sturmian, zero-entropy sentence holds for MAXPP only (limit L-07)"
    else:
        cat, place, note = M[rid]
    add(rid, "foundational statement", f"{r['source_label']}", state, cat, place, note)
for r in read("03_THEOREMS/REGISTER.csv"):
    c = r["claim_id"]
    if int(c[2:]) <= 9:
        cat, place, note = M[c]
        add(c, "road-map lead", r["extraction_lead"], r["review_status"], cat, place, note)

LIM = {
    "L-01": (CITE, "after " + T("new:fibre"), ""),
    "L-02": (CITE, "after " + T("new:counts"), ""),
    "L-03": (CITE, CH("ch:correspondence"), ""),
    "L-04": (CITE, CH("ch:correspondence"), ""),
    "L-05": (CORR, CH("ch:synthesis") + ", logical boundaries", ""),
    "L-06": (NOT, "", "the corrected clause is not stated"),
    "L-07": (NOT, "", "see SR-32; the manuscript attributes zero entropy to MAXPP and the constant selector only"),
    "L-08": (FULL, T("new:finitecap"), ""),
    "L-09": (FULL, f"after {T('new:placement', P)}", "stated as a qualification"),
    "L-10": (CORR, "after " + T("new:window"), ""),
}
for r in read("06_LIMITS/LIMITS.csv"):
    cat, place, note = LIM[r["limit_id"]]
    add(r["limit_id"], "limit", r["reported_limitation"], r["review_status"], cat, place, note)

HN = {k: (CH("ch:synthesis") + ", the continuing investigation", "") for k in "H-01 H-02 H-03 H-04 H-05 H-06".split()}
HN["H-07"] = (f"{T('new:fixed')}; Chapter {num('ch:synthesis')}", "certificate on a ball; conjecture open")
for r in read("07_HYPOTHESES/HYPOTHESES.csv"):
    place, note = HN.get(r["hypothesis_id"], ("", ""))
    add(r["hypothesis_id"], "hypothesis", r["candidate"], r["status"], HYP, place, note)

text = (src / "09_SYNTHESIS/OPEN_QUESTIONS.md").read_text(encoding="utf-8-sig")
for m in re.finditer(r"^\| (RQ-\d+|IA1-Q\d) \| ([^|]+) \|", text, re.M):
    add(m[1], "open question", m[2], "open", HYP, CH("ch:synthesis") + ", open questions",
        "partly answered: Theorem " + num("new:finitecap") + " and Theorem " + num("new:window") + " give bounds" if m[1] == "IA1-Q4" else "")

AREA = {"Occurrence": "Parts I, III", "Identity": "Parts II, III", "Compatibility": "Part I", "Accessibility": "Parts III, IV",
        "Refinement": "Part V; Chapter 29", "Geometry": "Part V; Chapters 25, 26", "Topology": "Part V; Chapter 26",
        "Information": "Part V; Chapter 26", "Analysis": "Part I; Chapters 27, 29", "Dynamics": "Chapter 28",
        "Admissibility": "Part I; Chapter 21", "Logic": "Parts III, IV, V", "Structural invariance": "Parts I, VI"}
areas = read("02_ATLAS/CATEGORIES.csv")
maps = read("05_CORRESPONDENCE/MAP.csv")
for r in maps:
    add(r["map_id"], "correspondence question", r["question"], r["review_status"], HYP,
        {"M-01": "Chapter 28", "M-02": "Chapter 25", "M-03": "Chapter 26", "M-04": "Chapter 29", "M-05": "Chapter 29"}[r["map_id"]],
        "no mapping recorded in the source; the monograph gives partial evidence, not an answer")

with open(out / "registers/FOUNDATIONS_COVERAGE.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

cats = [FULL, CORR, CITE, HYP, PEND, NOT]
kinds = list(dict.fromkeys(r["Kind"] for r in rows))
md = ["# Coverage of the foundational collection", "", "UNNS Research Collective. Version 0.7.", "",
      f"Source: `projects/UNNS_INTRINSIC_ARCHITECTURE/FOUNDATIONS` at commit `{SHA}`. "
      "This register is separate from the register of the 121 statements of the six releases. "
      "It records where foundational material stands in the manuscript; it assigns no review state. "
      "Record by record: `FOUNDATIONS_COVERAGE.csv`. "
      "A statement whose source state is not VERIFIED keeps that state wherever it appears.", "",
      "| Category | " + " | ".join(kinds) + " | Total |", "|---|" + "---|" * (len(kinds) + 1)]
for c in cats:
    n = [sum(r["Category"] == c and r["Kind"] == k for r in rows) for k in kinds]
    md.append(f"| {c} | " + " | ".join(map(str, n)) + f" | {sum(n)} |")
for c in cats:
    md += ["", f"## {c[0].upper() + c[1:]}", ""]
    got = [r for r in rows if r["Category"] == c]
    if c == PEND:
        md.append(", ".join(r["Record"] for r in got) + ".")
    else:
        md += [f"- **{r['Record']}** ({r['Source state']}): {r['Content']}"
               + (f". {r['Place in the monograph']}" if r["Place in the monograph"] else "")
               + (f". {r['Note']}" if r["Note"] else "") + "." for r in got]
md += ["", "## Areas of the structural atlas", "", "| Area | Question | In the monograph |", "|---|---|---|"]
md += [f"| {a['category']} | {a['question']} | {AREA[a['category']]} |" for a in areas]
md += ["", "The area allocation is by subject. The individual object and access-mechanism records of the atlas "
       "have not been mapped one by one.", "",
       "## Source branches without extracted statements", "",
       "The records above are the statements, limits, hypotheses and questions which the foundational collection extracted. "
       "Of its fourteen source branches, the following have no extracted statement record, or only questions, and are not "
       "developed mathematically in this version: the Mathematical Foundations treatise (cited as companion work), Generative "
       "Geometry (coordinate and cell geometry), Complex Echoes and Admissibility, and Regime Synthesis (empirical studies of "
       "physical and temporal data). Their material has not been audited statement by statement.", "",
       "## Work remaining before completion", "",
       "Coordinated mathematical review of all statements; a statement-level extraction of the four source branches named "
       "above, if their content is to enter the monograph; individual mapping of the atlas object and access records."]
(out / "registers/FOUNDATIONS_COVERAGE.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(len(rows), collections.Counter(r["Category"] for r in rows))
