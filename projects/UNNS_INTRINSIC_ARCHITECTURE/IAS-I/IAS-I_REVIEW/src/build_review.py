"""Builds the registers of the coordinated review from the six releases.

Reads only the files of IAS-I_v001 ... IAS-I_v006 (statement indices, proofs, check
records, open-problem lists, revision records, connection records). Writes the
registers into the parent folder of this script's directory. Every review state
written is PENDING; nothing is assigned by this script.
"""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
ROOT = OUT.parent

RELEASES = [
    ("R01", "v001", "Structural Identity and Access Independence"),
    ("R02", "v002", "Intrinsic Reconstruction of Arithmetic"),
    ("R03", "v003", "Relational Definability and Arithmetic Reconstruction"),
    ("R04", "v004", "Global Structural Accessibility"),
    ("R05", "v005", "Structural Identity and Information Geometry"),
    ("R06", "v006", "Intrinsic Self-Embeddings and Structural Scale"),
]
RID = {v: r for r, v, _ in RELEASES}
TITLE = {v: t for _, v, t in RELEASES}
FOUND = ["v001", "v002", "v003", "v004", "v005", "v006"]


def rel_dir(v):
    return ROOT / f"IAS-I_{v}"


def cells(line):
    parts = [c.strip() for c in line.strip().strip("|").split("|")]
    return parts


def tables(path):
    """Yield (heading, header, rows) for every pipe table of a markdown file."""
    text = path.read_text(encoding="utf-8").splitlines()
    heading = ""
    i = 0
    while i < len(text):
        line = text[i]
        if line.startswith("#"):
            heading = line.lstrip("# ").strip()
        if line.startswith("|") and i + 1 < len(text) and re.match(r"^\|[\s:|-]+\|$", text[i + 1].strip()):
            header = cells(line)
            rows = []
            i += 2
            while i < len(text) and text[i].startswith("|"):
                rows.append(cells(text[i]))
                i += 1
            yield heading, header, rows
            continue
        i += 1


def md_escape(s):
    return s.replace("\n", " ")


def write_csv(name, header, rows):
    with open(OUT / name, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    for r in rows:
        out.append("| " + " | ".join(md_escape(str(c)).replace("|", "\\|") for c in r) + " |")
    return "\n".join(out)


# ---------------------------------------------------------------- statements
STATEMENT_HEAD = re.compile(
    r"^\*\*(Theorem|Lemma|Corollary|Proposition|Fact|Conjecture|Remark|Definition)\s+([A-Za-z]+[0-9]*(?:\.[0-9]+)?)"
)


def route(evidence):
    e = evidence.lower()
    steps = []
    if "cited" in e:
        steps.append("proof check; check of the cited external theorem and of its hypotheses")
    elif "counterexample" in e:
        steps.append("proof check; direct verification of the example")
    elif "certificate" in e or "computation" in e:
        steps.append("re-execution; audit of the arithmetic used")
    elif "conditional" in e:
        steps.append("proof check; check of the stated hypothesis")
    elif "corollary" in e or "inherited" in e:
        steps.append("check of the derivation from the named result")
    else:
        steps.append("proof check")
    if "inherited" in e and not steps[0].startswith("check of the derivation"):
        steps.append("check of the inherited part")
    return "; ".join(steps)


def load_statements():
    stm = []
    for v in FOUND:
        for _, header, rows in tables(rel_dir(v) / "THEOREMS.md"):
            if header[:2] != ["ID", "Statement"]:
                continue
            for r in rows:
                rid, stmt, dom, ev, chk, _rev = (r + [""] * 6)[:6]
                stm.append(
                    {"v": v, "id": rid, "statement": stmt, "domain": dom, "evidence": ev, "check": chk}
                )
    return stm


def load_blocks(v):
    """Statement blocks of PROOFS.md: id -> text of the block."""
    lines = (rel_dir(v) / "PROOFS.md").read_text(encoding="utf-8").splitlines()
    blocks, cur, buf = {}, None, []
    for line in lines:
        m = STATEMENT_HEAD.match(line)
        if m or line.startswith("## "):
            if cur is not None:
                blocks[cur] = "\n".join(buf)
            cur, buf = (m.group(2) if m else None), [line]
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        blocks[cur] = "\n".join(buf)
    return blocks


CITE = re.compile(r"\[(v00\d[^\]]*)\]")


def parse_cite(body):
    """'v001, T3, C3.1' or 'v003, G0; v004, T2' -> [(version, id or '')]."""
    out = []
    for part in body.split(";"):
        toks = [t.strip() for t in part.split(",") if t.strip()]
        ver = None
        for t in toks:
            if re.fullmatch(r"v00\d", t):
                ver = t
                out.append((ver, ""))
            elif ver:
                out.append((ver, t))
    # drop the bare-version entry when the same version has named ids in the citation
    named = {v for v, i in out if i}
    return [(v, i) for v, i in out if i or v not in named]


LOCAL = re.compile(r"\b([TLCPFB][0-9]+(?:\.[0-9]+)?)\b")


def dependencies(stm):
    ids = {(s["v"], s["id"]) for s in stm}
    edges = []  # (from_v, from_id, to_v, to_id, kind)
    for v in FOUND:
        blocks = load_blocks(v)
        for (sv, sid) in sorted(ids):
            if sv != v:
                continue
            text = blocks.get(sid)
            if not text:
                continue
            seen = set()
            for m in CITE.finditer(text):
                for tv, tid in parse_cite(m.group(1)):
                    key = (tv, tid)
                    if key in seen or tv == v:
                        continue
                    seen.add(key)
                    edges.append((v, sid, tv, tid, "cites"))
            local = set()
            for m in LOCAL.finditer(CITE.sub("", text)):
                tid = m.group(1)
                if tid != sid and (v, tid) in ids:
                    local.add(tid)
            for tid in sorted(local):
                edges.append((v, sid, v, tid, "refers to"))
    return edges


# ---------------------------------------------------------------- registers
def theorem_register(stm):
    rows = []
    for s in stm:
        rows.append(
            [
                f"{s['v']} {s['id']}",
                RID[s["v"]],
                s["id"],
                s["statement"],
                s["domain"],
                s["evidence"],
                s["check"],
                route(s["evidence"]),
                "PENDING",
            ]
        )
    header = ["Register ID", "Review", "Release ID", "Statement", "Domain", "Evidence as stated", "Check", "Review route", "Review state"]
    write_csv("THEOREM_REGISTER.csv", header, rows)
    md = ["# IAS-I — Unified theorem register", "",
          "UNNS Research Collective. Review state of every entry: **PENDING**.", "",
          "The register lists every statement of the six statement indices, in release order, under one identifier of the form `v00X ID`. The evidence column repeats what the release states about its own argument; the review route says what the reviewer has to do for that kind of evidence. Novelty is recorded separately (`NOVELTY_RECORD.md`) and is not part of the state of a statement.", ""]
    for r, v, t in RELEASES:
        sub = [row for row in rows if row[1] == r]
        md += [f"## {r} — {v}: {t}", "", f"{len(sub)} statements.", "",
               md_table(["Register ID", "Statement", "Domain", "Evidence as stated", "Check", "Review route", "State"],
                        [[x[0], x[3], x[4], x[5], x[6], x[7], x[8]] for x in sub]), ""]
    (OUT / "THEOREM_REGISTER.md").write_text("\n".join(md), encoding="utf-8")
    return rows


def dependency_register(stm, edges):
    rows = [[f"{a} {b}", f"{c} {d}" if d else c, kind] for a, b, c, d, kind in
            [(e[0], e[1], e[2], e[3], e[4]) for e in edges]]
    write_csv("DEPENDENCY_EDGES.csv", ["Statement", "Depends on", "Kind"], rows)
    # release level: every citation of an earlier release anywhere in the proof file
    agg = {}
    for fv in FOUND:
        text = (rel_dir(fv) / "PROOFS.md").read_text(encoding="utf-8")
        for m in CITE.finditer(text):
            for tv, tid in parse_cite(m.group(1)):
                if tv != fv:
                    agg.setdefault((fv, tv), set()).add(tid)
    cross = sorted(agg)
    dot = ["digraph IAS_I {", "  rankdir=LR;", '  node [shape=box, fontname="Helvetica"];']
    for r, v, t in RELEASES:
        dot.append(f'  {v} [label="{r} {v}\\n{t}"];')
    for (fv, tv) in cross:
        dot.append(f'  {fv} -> {tv} [label="{len(agg[(fv, tv)])}"];')
    dot.append("}")
    (OUT / "DEPENDENCY_GRAPH.dot").write_text("\n".join(dot) + "\n", encoding="utf-8")

    md = ["# IAS-I — Dependency graph", "",
          "UNNS Research Collective. Generated from the citations and textual references in the proof files; every state is **PENDING**.", "",
          "Two kinds of edge are recorded. **Cites**: the proof of a statement names a statement of an earlier release in square brackets. **Refers to**: the proof of a statement mentions another statement of the same release. Both are read from the text of the proofs. They give the dependencies the proofs declare, not a minimal set; the reviewer of each release confirms or corrects them. A citation that names a release without a statement identifier is listed at the level of the release.", "",
          "## Release order", "",
          "R01 v001 → R02 v002 → R03 v003 → R04 v004 → R05 v005 → R06 v006 → R07 synthesis. Each release depends only on earlier ones (checked below).", "",
          "## Between releases", ""]
    brows = []
    for (fv, tv) in cross:
        items = sorted(i for i in agg[(fv, tv)] if i)
        names = ", ".join(items) if items else "the release as a whole"
        general = " and the release as a whole" if items and "" in agg[(fv, tv)] else ""
        brows.append([f"{RID[fv]} {fv}", f"{RID[tv]} {tv}", names + general])
    md.append(md_table(["Release", "Cites release", "Cited statements"], brows))
    order = {v: i for i, v in enumerate(FOUND)}
    assert all(order[tv] < order[fv] for fv, tv in cross), "a release cites a later release"
    md += ["", "## Statement by statement", ""]
    for r, v, t in RELEASES:
        sub = [e for e in edges if e[0] == v]
        md += [f"### {r} — {v}", ""]
        by = {}
        for fv, fid, tv, tid, kind in sub:
            by.setdefault(fid, {"cites": [], "refers to": []})[kind].append(f"{tv} {tid}".strip() if tid else tv)
        srows = []
        for s in stm:
            if s["v"] != v:
                continue
            d = by.get(s["id"], {"cites": [], "refers to": []})
            srows.append([s["id"], ", ".join(d["cites"]) or "-", ", ".join(d["refers to"]) or "-"])
        md += [md_table(["Statement", "Cites earlier releases", "Refers to, within the release"], srows), ""]
    (OUT / "DEPENDENCY_GRAPH.md").write_text("\n".join(md), encoding="utf-8")
    return cross


def verification_register():
    rows = []
    summ = []
    for r, v, t in RELEASES:
        data = json.loads((rel_dir(v) / "outputs" / "CHECKS.json").read_text(encoding="utf-8"))
        summ.append([f"{r} {v}", data["summary"]])
        for c in data["checks"]:
            rows.append([f"{r} {v}", c["id"], c["refs"], c["status"], c["detail"]])
    write_csv("VERIFICATION_REGISTER.csv", ["Release", "Check", "Tests", "Status", "Recorded result"], rows)
    md = ["# IAS-I — Verification register", "",
          "UNNS Research Collective. The register copies the check record of each release (`outputs/CHECKS.json`). A finite check tests a statement or one of its ingredients; it does not replace a proof, and no entry of this register changes the state of a statement.", "",
          "## Check suites", "", md_table(["Release", "Recorded run"], summ), "",
          "Re-execution at review: `RUN_VERIFY.bat` (Windows) or `python3 run_all.py` in each release folder; the record `outputs/CHECKS.txt` is overwritten by each run.", ""]
    for r, v, t in RELEASES:
        sub = [x for x in rows if x[0] == f"{r} {v}"]
        md += [f"## {r} — {v}", "", md_table(["Check", "Tests", "Status", "Recorded result"], [x[1:] for x in sub]), ""]
    (OUT / "VERIFICATION_REGISTER.md").write_text("\n".join(md), encoding="utf-8")
    return rows, summ


def open_problems():
    rows = []
    status = []
    for r, v, t in RELEASES:
        for heading, header, tr in tables(rel_dir(v) / "OPEN_PROBLEMS.md"):
            if header[:2] == ["ID", "Problem"]:
                for x in tr:
                    x = (x + [""] * 4)[:4]
                    rows.append([f"{v} {x[0]}", f"{r}", x[0], x[1], x[2], x[3]])
            elif header[0] == "Problem" and len(header) >= 2 and heading.lower().startswith("status"):
                for x in tr:
                    status.append([f"{r} {v}", x[0], x[1]])
    write_csv("OPEN_PROBLEM_CATALOGUE.csv", ["Register ID", "Review", "Problem ID", "Problem", "Why it matters", "Known at that release"], rows)
    md = ["# IAS-I — Open-problem catalogue", "",
          "UNNS Research Collective. Every problem as listed in the problem file of its release, in release order. A problem number may recur in later releases with a sharpened statement; the latest listing of a number states its current form, and the status table of each release records what changed. Evidence for the entries is that of the release; none is reviewed yet.", ""]
    for r, v, t in RELEASES:
        sub = [x for x in rows if x[1] == r]
        md += [f"## {r} — {v}", "", md_table(["Problem", "Statement", "Why it matters", "Known"], [[x[2], x[3], x[4], x[5]] for x in sub]), ""]
    md += ["## Status changes recorded by the releases", "", md_table(["Release", "Problem", "Status"], status), ""]
    (OUT / "OPEN_PROBLEM_CATALOGUE.md").write_text("\n".join(md), encoding="utf-8")
    return rows, status


GRADES = ["EXACT", "EXACT CONDITIONAL", "PARTIAL", "SHARED FORMAL QUANTITY", "DEFINITIONAL", "NOT ESTABLISHED", "INTERPRETIVE"]


def correspondences():
    rows = []
    for v in ("v005", "v006"):
        p = rel_dir(v) / "CONNECTIONS.md"
        for heading, header, tr in tables(p):
            if header[:3] == ["Investigation", "Strength", "Content"]:
                for x in tr:
                    rows.append([f"{v}", x[0], x[1], x[2], heading])
    # latest entry per investigation
    latest = {}
    for v, inv, grade, content, heading in rows:
        latest.setdefault(inv, []).append((v, grade, content))
    write_csv("CORRESPONDENCE_REGISTER.csv", ["Release", "Investigation", "Strength", "Content", "Table"], rows)
    md = ["# IAS-I — Graded cross-structural correspondence register", "",
          "UNNS Research Collective. Grades are those defined in `IAS-I_v005/CONNECTIONS.md`; a grade states how far a mathematical relation has been established, and a shared structural property alone does not establish one intrinsic architecture. Review state of every grade: **PENDING**.", "",
          "## Grades", "", md_table(["Grade", "Meaning"], [
              ["EXACT", "a statement of one investigation is, or implies, a statement of the other"],
              ["EXACT CONDITIONAL", "as EXACT, under a stated open hypothesis"],
              ["PARTIAL", "a result applies to a stated part of the other investigation's objects"],
              ["SHARED FORMAL QUANTITY", "the same formula applied to different objects; no theorem passes between them"],
              ["DEFINITIONAL", "the other investigation supplies definitions only"],
              ["NOT ESTABLISHED", "no explicit map has been constructed"],
              ["INTERPRETIVE", "a similarity of language or idea, with no mathematical content claimed"]]), "",
          "## Register", ""]
    for inv in latest:
        md += [f"### {inv}", ""]
        md += [md_table(["Release", "Strength", "Content"], [[v, g, c] for v, g, c in latest[inv]]), ""]
    (OUT / "CORRESPONDENCE_REGISTER.md").write_text("\n".join(md), encoding="utf-8")
    return rows


def corrections():
    rows = []
    for r, v, t in RELEASES:
        p = rel_dir(v) / "REVISIONS.md"
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        rev = None
        for line in text.splitlines():
            m = re.match(r"^## (Revision \d+ — .*)$", line)
            if m:
                rev = m.group(1)
        # tables
        cur = None
        for line in text.splitlines():
            m = re.match(r"^## (Revision \d+) — (.*)$", line)
            if m:
                cur = (m.group(1), m.group(2))
            if cur and line.startswith("|") and not line.startswith("| #") and not re.match(r"^\|[\s:|-]+\|$", line):
                c = cells(line)
                if len(c) == 4 and c[0].isdigit():
                    rows.append([f"{r} {v}", cur[0], cur[1], c[1], c[2], c[3]])
    write_csv("CORRECTION_LEDGER.csv", ["Release", "Revision", "Date", "Item", "Review point", "Change"], rows)
    md = ["# IAS-I — Correction ledger", "",
          "UNNS Research Collective. Part A repeats the revision records of the releases, in release order, so that every change made after a release was first written can be traced to its review point. The hashes before and after each change are in the `REVISIONS.md` of the release. Part B records the matters carried forward to the coordinated review. A correction here is a change of wording, of a check or of a proof; no statement of any release has been withdrawn.", "",
          "## A. Revisions made", "",
          md_table(["Release", "Revision", "Date", "Item", "Review point", "Change"], rows), "",
          "## B. Carried forward to the coordinated review", "",
          md_table(["No.", "Matter", "Where", "Proposed handling", "State"], [
              ["B1", "The symbol $\\Gamma_k$ denotes the undirected step graph on $\\mathbb Z_{>0}$ in v002 C9.4 and the directed scaling-limit graph on $\\mathbb Q_{>0}$ in v005 T8", "R02, R05", "rename at R07 ($\\mathcal U_k$ and $\\mathcal G_k^{\\mathbb Q}$ proposed in `IAS-I_SYNTHESIS/PLAN.md`); the releases keep their symbols", "PENDING"],
              ["B2", "Statement numbers restart in each release", "all", "R07 numbers by part, with a table back to `v00X ID` (this register)", "PENDING"],
              ["B3", "v002 Conjecture C records the knowledge of v002; v003 T1 proves it", "R02, R03", "R07 cites v003 T1; v002 is left unchanged", "PENDING"],
              ["B4", "Hypothesis $C_k$ of v003 for $k\\ge3$ is open (OP11)", "R03", "kept as a stated hypothesis wherever it enters", "PENDING"],
              ["B5", "Search results for higher exponents (v006 OP32, check K14) are computations, not proofs", "R06", "kept apart from proofs in the register of verification", "PENDING"],
              ["B6", "K13 of v006 stopped at the reviewer's execution limit", "R06", "re-execution at review of R06; expected counts are asserted by the check", "PENDING"]]), ""]
    (OUT / "CORRECTION_LEDGER.md").write_text("\n".join(md), encoding="utf-8")
    return rows


def novelty(stm):
    rows = [[f"{s['v']} {s['id']}", s["statement"], "NOT ASSESSED", "", ""] for s in stm]
    write_csv("NOVELTY_RECORD.csv", ["Register ID", "Statement", "Novelty", "Known source or equivalent", "Note"], rows)
    md = ["# IAS-I — Novelty record", "",
          "UNNS Research Collective. This record is kept apart from the state of each statement: a statement can be proved and known, or new and not yet proved. Each row of `NOVELTY_RECORD.csv` is completed by the reviewer of its release after a literature check, with the source of any known or equivalent result.", "",
          "| Novelty entry | Meaning |", "|---|---|",
          "| NOT ASSESSED | no literature check made |",
          "| NEW IN THIS SEQUENCE | no equivalent found after the check |",
          "| KNOWN | the statement, or an immediate equivalent, is in the literature |",
          "| CLASSICAL SPECIALISATION | the statement is a stated case of a known theorem |", "",
          f"All {len(rows)} statements: NOT ASSESSED.", ""]
    (OUT / "NOVELTY_RECORD.md").write_text("\n".join(md), encoding="utf-8")


def release_sheets(stm, edges, vrows):
    d = OUT / "RELEASE_SHEETS"
    d.mkdir(exist_ok=True)
    for r, v, t in RELEASES:
        md = [f"# {r} — {v}: {t}", "", "UNNS Research Collective. Review sheet; every state is **PENDING**.", "",
              f"Folder: `../../IAS-I_{v}/`. Statements: `THEOREMS.md`. Proofs: `PROOFS.md`. Checks: `outputs/CHECKS.txt`. Revision record: " + ("`REVISIONS.md`." if (rel_dir(v) / "REVISIONS.md").exists() else "none."), "",
              "## Statements", ""]
        rows = []
        for s in stm:
            if s["v"] != v:
                continue
            cites = sorted({f"{e[2]} {e[3]}".strip() for e in edges if e[0] == v and e[1] == s["id"] and e[4] == "cites"})
            rows.append([s["id"], s["statement"], s["evidence"], s["check"], ", ".join(cites) or "-", "PENDING", ""])
        md += [md_table(["ID", "Statement", "Evidence as stated", "Check", "Cites earlier releases", "State", "Reviewer note"], rows), "",
               "## Checks", ""]
        checks = [[x[1], x[2], x[3]] for x in vrows if x[0] == f"{r} {v}"]
        md += [md_table(["Check", "Tests", "Recorded status"], checks), ""]
        (d / f"{r}_{v}.md").write_text("\n".join(md), encoding="utf-8")
    syn = ["# R07 — Cross-release synthesis", "",
           "UNNS Research Collective. Review sheet; every state is **PENDING**.", "",
           "R07 starts after R01–R06 are complete. It takes from `../IAS-I_SYNTHESIS/PLAN.md` the six-part architecture, the placement of the statements and the notation to unify, and it settles: the unified numbering (`../CORRECTION_LEDGER.md`, B1–B2); the unified theorem register with final states; the dependency graph with the corrections of R01–R06; the open-problem catalogue; the graded correspondence register; and the nesting principles (`../NESTING_PRINCIPLES.md`), which stay a conceptual synthesis unless a release proves a statement about them.", "",
           "| Task | Input | State |", "|---|---|---|",
           "| Unified theorem register | `../THEOREM_REGISTER.csv`, states from R01–R06 | PENDING |",
           "| Dependency graph | `../DEPENDENCY_GRAPH.md`, `../DEPENDENCY_EDGES.csv` | PENDING |",
           "| Correction ledger | `../CORRECTION_LEDGER.md` | PENDING |",
           "| Verification register | `../VERIFICATION_REGISTER.md` | PENDING |",
           "| Open-problem catalogue | `../OPEN_PROBLEM_CATALOGUE.md` | PENDING |",
           "| Correspondence register | `../CORRESPONDENCE_REGISTER.md` | PENDING |",
           "| Novelty record | `../NOVELTY_RECORD.md` | PENDING |", ""]
    (d / "R07_synthesis.md").write_text("\n".join(syn), encoding="utf-8")


def main():
    stm = load_statements()
    edges = dependencies(stm)
    trows = theorem_register(stm)
    cross = dependency_register(stm, edges)
    vrows, summ = verification_register()
    orows, status = open_problems()
    crows = correspondences()
    corr = corrections()
    novelty(stm)
    release_sheets(stm, edges, vrows)
    counts = {v: sum(1 for s in stm if s["v"] == v) for v in FOUND}
    print("statements", len(stm), counts)
    print("edges", len(edges), "release pairs", len(cross))
    print("checks", len(vrows), [s[1].split()[0] for s in summ])
    print("open problems", len(orows), "status rows", len(status))
    print("correspondences", len(crows), "corrections", len(corr))
    assert all(counts[v] > 0 for v in FOUND)
    assert len(trows) == len(stm) == sum(counts.values())
    return 0


if __name__ == "__main__":
    sys.exit(main())
