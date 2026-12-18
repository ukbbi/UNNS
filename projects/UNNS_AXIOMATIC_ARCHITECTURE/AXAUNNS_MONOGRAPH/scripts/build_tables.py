#!/usr/bin/env python3
"""Build the machine-readable tables of the monograph workspace from the frozen AXA-I releases.

Reads  <frozen>/AXA_I_v001 ... AXA_I_v012  (read-only; never written)
Writes <workspace>/THEOREM_CROSSWALK.csv
       <workspace>/PROOF_DEPENDENCIES.csv
       <workspace>/FROZEN_SOURCE_HASHES.csv
       <workspace>/OPEN_PROBLEMS_EXTRACT.csv
       <workspace>/generated/chNN_registry.tex   (NN = 01..17)

Everything that is extracted (identifiers, titles, releases, status flags, citations, hashes) is read from
the frozen sources.  The editorial layer (registry class, chapter assignment, external inputs) is the
dictionaries below; it is a proposal for the monograph and does not alter any frozen statement.

Usage:  python3 scripts/build_tables.py [--frozen PATH] [--out PATH]
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)

# ----------------------------------------------------------------------------------------------
# Editorial layer (proposal; decided in Stage 3)
# ----------------------------------------------------------------------------------------------
CH_TITLES = {
    1: "The Architecture of Nesting",
    2: "Succession, Identity and Structural Order",
    3: "The Elementary Laws of Generative Operations",
    4: "Persistence and Structural Decomposition",
    5: "Cancellation and Structural Context Equalization",
    6: "Commutativity and Axiomatic Independence",
    7: "Associativity and the Universal Algebra of Nesting",
    8: "Emergent Torsion and Recurrence",
    9: "Gaussian Architecture and Arithmetic Extension",
    10: "Dyadic Completion and Structural Collapse",
    11: "General Representation Theory of Nesting",
    12: "Finite Generation and Transcendental Extension",
    13: "Infinite Histories and Generative Limits",
    14: "Recurrence Laws and Transcendental Necessity",
    15: "Structural Information, Observation and Identifiability",
    16: "Generative Transcendence and Algebraic Independence",
    17: "The Structural Nature of Mathematical Axioms",
}
PART_OF = {c: (1 if c <= 4 else 2 if c <= 8 else 3 if c <= 11 else 4 if c <= 14 else 5) for c in range(1, 18)}

PRIMARY = {}
for ch, ids in {
    1: [1, 3, 5, 8, 9, 10],
    2: [2, 4, 6, 7, 11, 12, 13, 14, 15, 16, 17, 24],
    3: [18, 19, 20, 21, 23, 27],
    4: [22, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35],
    5: [36, 37, 38],
    6: [39, 40, 41, 42, 43, 44, 45, 56],
    7: [46, 50, 51, 52, 53, 54],
    8: [47, 48, 49, 55],
    9: [57, 58, 59, 60],
    10: [61, 62, 63, 64, 65, 66],
    11: [67, 68, 69, 70, 71, 72, 73],
    12: [74, 75, 76],
    13: [77, 78, 79, 85, 86],
    14: [81, 82, 83, 84],
    15: [80, 87, 88, 89],
}.items():
    for i in ids:
        assert i not in PRIMARY, i
        PRIMARY[i] = ch

SECONDARY = {
    3: [4], 4: [15], 6: [17], 7: [15], 11: [15], 16: [15], 23: [5], 27: [17], 36: [7], 45: [17],
    46: [5, 8, 17], 52: [5], 53: [5, 8, 17], 59: [11], 60: [11, 17], 62: [11], 66: [11], 67: [17],
    73: [10, 17], 75: [16], 78: [14], 80: [13, 16, 17], 81: [13], 82: [13], 87: [16], 88: [16], 89: [16],
}

# registry class: withdrawn > corrected > registered ; inherited_part may be added
CLASSES = {
    2: ("corrected", "graph-path reading needs E(x,s(x)) along the whole orbit; non-recurrence unaffected", "C-v002-02"),
    5: ("corrected", "distinctness of labels proved in T14; multiplier not monotone for k>=3", "C-v002-03"),
    6: ("corrected", "density 1/zeta(k-1) justified as a classical count", "C-v002-04"),
    7: ("corrected", "ratio equals 0.5 for 1<=n<=3 and is undefined at n=0", "C-v002-06"),
    17: ("corrected", "identity of the multiplier monoid is 1, represented by the empty route", "C-v004-01"),
    18: ("corrected", "hypotheses corrected: left side defined iff NM divides x", "C-v004-02"),
    20: ("corrected", "commuting square needs both two-step routes admissible (T19)", "C-v004-03"),
    21: ("corrected", "integrality necessary; infinite iteration also needs first round admissible", "C-v004-04"),
    22: ("corrected", "classifies integral pairs; infinite iteration additionally needs N divides x", "C-v004-04"),
    23: ("corrected;inherited_part", "multiplier group cancellative; the finding that no single multiplier equals a pair multiplier (labels <=1000) is the inherited IAS-I v001 T3 for all lengths and degrees", "C-v004-05"),
    24: ("corrected", "'1 is not a successor' holds on all positive integers; 'only state without predecessor' fails", "C-v004-07"),
    28: ("corrected", "part 4 holds in every degree with domain invariant N^(k-1)", "C-v005-02"),
    29: ("corrected", "segment of integral degrees is 2..kmax for the architecture", "C-v005-01"),
    36: ("corrected;inherited_part", "part 1 (composition law) is ANS-T47 in other coordinates: INHERITED (equivalent form)", "C-v006-01"),
    37: ("corrected", "classification NEW CANDIDATE kept with a qualification on bicyclic-monoid theory", "C-v006-02"),
    38: ("corrected", "same qualification as T37", "C-v006-02"),
    43: ("corrected", "part (3) superseded by T45", "C-v007-01"),
    44: ("corrected", "case 1<Q0<2 sharpened to 1<Q0<=2 (T56)", "C-v008-02"),
    46: ("corrected", "left cancellation suffices (T53(a))", "C-v008-03"),
    49: ("withdrawn", "universal-object statement withdrawn and replaced by T53(b); kept for traceability only, not a valid theorem", "C-v008-01"),
    59: ("corrected", "interpretive 'Reading' sentence withdrawn for 8|k (T60); parts (a)-(c) unchanged", "C-v009-01"),
    62: ("registered;inherited_part", "case k=2 already known (BIA-I v002, BIA-14); not claimed as new", "C-v009-06"),
    66: ("registered", "statement unchanged; hypothesis dropped in T73", "C-v010-12"),
    75: ("corrected", "T75(1): exponent divides k (not necessarily equal to k)", "C-v012-02"),
    78: ("corrected", "reading: reals greater than 1; terminating expansion continued by neutral steps", "C-v012-03"),
    80: ("corrected", "synchronized active-stage observations, single degree; extended by T88, T89", "C-v012-04"),
}
RELATED_LATER = {
    43: "part (3) superseded by T45", 44: "sharpened by T56", 46: "hypothesis weakened by T53(a)",
    49: "replaced by T53(b)", 59: "interpretive sentence replaced by T60", 62: "strengthened by T70",
    66: "hypothesis dropped in T73", 80: "extended by T88 and T89",
}
EXTERNAL = {
    23: "IAS-I v001 T3 (inherited; not re-read)",
    46: "IAS-I v002 T1 (inherited, NOT_RERUN; step (d), connectivity)",
    36: "ANS-I v014 T47 (equivalent form)",
    53: "IAS-I v002 T1 (inherited, NOT_RERUN)",
    57: "IAS-I v002 T1 (inherited, NOT_RERUN); ICA-I T04 (context)",
    58: "IAS-I v002 T1 (inherited, NOT_RERUN)",
    62: "BIA-I v002 BIA-14 (k=2); IAS-I v002 T1 (inherited, NOT_RERUN)",
    69: "IAS-I v002 T1 (inherited, NOT_RERUN)",
    71: "classical structure theorem for units of local fields",
    77: "Liouville criterion (classical)",
    79: "Hermite (transcendence of e)",
    81: "Ridout (1957), cited",
    82: "Ridout (1957), cited, via T81",
    83: "Ridout (1957), cited, via T81",
    84: "Barre-Sirieix, Diaz, Gramain, Philibert (1996); classical j-identity; cited",
    86: "Nesterenko (1996) in an example only",
}

STATUS_TOKENS = ["PROVED", "FINITE_CHECK", "COMPUTED_EXACT", "INHERITED", "NOT_RERUN", "CITED",
                 "NEW CANDIDATE RESULT", "NEW REFINEMENT", "DIRECT COROLLARY"]

HEAD = re.compile(r"^(#{2,3})\s+AXA-T(\d+)\s+—\s+(.*?)\s*$")
ROW = re.compile(r"^\|\s*AXA-T(\d+)\s*\|(.*)\|\s*$")
EXT1 = re.compile(r"\b(?!AXA-)[A-Z]{2,5}-T\d+(?:\s*(?:,|and|to|–)\s*T?\d+)*")
EXT2 = re.compile(r"\b(?!AXA\b)[A-Z]{2,5}-[A-Z]\s+v\d+\s+(?:Theorems?\s+)?T\d+(?:\s*(?:,|and|to|–)\s*T?\d+)*")
EXT3 = re.compile(r"\b(?!AXA\b)[A-Z]{2,5}-[A-Z]\s+(?:Theorems?\s+)?T\d+(?:\s*(?:,|and|to|–)\s*T?\d+)*")
RANGE = re.compile(r"(?<![A-Za-z0-9_\\])T(\d+)\s*(?:to|–|—)\s*T?(\d+)")
SINGLE = re.compile(r"(?<![A-Za-z0-9_\\])T(\d+)(?![\d_])")


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read().replace("\r\n", "\n")


def sha256_file(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def parse_release(frozen, v):
    rel = "AXA_I_v%03d" % v
    path = os.path.join(frozen, rel, "REGISTER.md")
    lines = read(path).split("\n")
    heads = []
    for i, l in enumerate(lines):
        m = HEAD.match(l)
        if m:
            heads.append((i, len(m.group(1)), int(m.group(2)), m.group(3)))
    # section end: next heading of level <= own level (any '##'/'###' heading)
    any_head = [i for i, l in enumerate(lines) if re.match(r"^#{2,3}\s", l)]
    out = {}
    for (i, lvl, tid, title) in heads:
        end = len(lines)
        for j in any_head:
            if j > i:
                lv = len(re.match(r"^(#+)", lines[j]).group(1))
                if lv <= lvl:
                    end = j
                    break
        out[tid] = dict(title=title, line=i + 1, text="\n".join(lines[i + 1:end]))
    rows = {}
    for l in lines:
        m = ROW.match(l)
        if m:
            cells = [c.strip() for c in m.group(2).split("|")]
            if len(cells) >= 3:
                rows[int(m.group(1))] = (cells[-3] if len(cells) == 3 else cells[0], cells[-2], cells[-1])
    return rel, path, out, rows


def refs_in(text, self_id):
    t = EXT2.sub(" ", text)
    t = EXT3.sub(" ", t)
    t = EXT1.sub(" ", t)
    found = {}
    for m in RANGE.finditer(t):
        a, b = int(m.group(1)), int(m.group(2))
        if a <= b <= 89:
            for k in range(a, b + 1):
                found[k] = found.get(k, 0) + 1
    t2 = RANGE.sub(" ", t)
    for m in SINGLE.finditer(t2):
        k = int(m.group(1))
        found[k] = found.get(k, 0) + 1
    found.pop(self_id, None)
    return found


def tex_escape_plain(s):
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("#", r"\#"), ("_", r"\_"), ("~", r"\textasciitilde{}")):
        s = s.replace(a, b)
    return s


def tex_title(title):
    """Convert a register title (with $`..`$ math) to LaTeX."""
    parts = re.split(r"(\$`.*?`\$)", title)
    out = []
    for p in parts:
        if p.startswith("$`") and p.endswith("`$"):
            out.append("$" + p[2:-2] + "$")
        else:
            out.append(tex_escape_plain(p.replace("`", "")))
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frozen", default=next((q for q in (os.path.join(os.path.dirname(WS), "investigations"), os.path.join(os.path.dirname(WS), "UNNS_AXIOMATIC_ARCHITECTURE", "investigations")) if os.path.isdir(q)), os.path.join(os.path.dirname(WS), "UNNS_AXIOMATIC_ARCHITECTURE", "investigations")))
    ap.add_argument("--out", default=WS)
    ap.add_argument("--no-hashes", action="store_true", help="skip FROZEN_SOURCE_HASHES.csv (frozen MANIFEST files not available)")
    ap.add_argument("--allow-partial", action="store_true", help="tolerate missing frozen files (testing only)")
    a = ap.parse_args()
    frozen, out = a.frozen, a.out

    # ---- theorems -------------------------------------------------------------------------
    thm = {}
    for v in range(1, 13):
        rel, path, secs, rows = parse_release(frozen, v)
        for tid, s in secs.items():
            if tid in thm:
                sys.exit("duplicate section for T%02d" % tid)
            flags = [tok for tok in STATUS_TOKENS if tok in s["text"]]
            thm[tid] = dict(id=tid, release=v, title=s["title"], line=s["line"], text=s["text"], flags=flags,
                            path=path, rel=rel)
        for tid, (res, st, pv) in rows.items():
            if tid in thm and thm[tid]["release"] == v:
                thm[tid]["reg_status"] = st
                thm[tid]["reg_prov"] = pv
    missing = [i for i in range(1, 90) if i not in thm]
    extra = [i for i in thm if i > 89 or i < 1]
    if missing or extra:
        sys.exit("identifier set is not T01..T89: missing %s extra %s" % (missing, extra))

    # ---- crosswalk ------------------------------------------------------------------------
    os.makedirs(out, exist_ok=True)
    reg_hash_cache = {}
    cw_rows = []
    for i in range(1, 90):
        t = thm[i]
        cls, note, cref = CLASSES.get(i, ("registered", "", ""))
        ch = PRIMARY[i]
        sec = SECONDARY.get(i, [])
        p = t["path"]
        if p not in reg_hash_cache:
            reg_hash_cache[p] = sha256_file(p)
        cw_rows.append([
            "T%02d" % i, "AXA-T%02d" % i, t["title"], "v%03d" % t["release"],
            t.get("reg_status", ""), t.get("reg_prov", ""), ";".join(t["flags"]),
            cls, note, cref, RELATED_LATER.get(i, ""), EXTERNAL.get(i, ""),
            PART_OF[ch], ch, ";".join(str(c) for c in sec),
            "reassigned in Stage 3 (prerequisites in Chapter 7)" if i in (52, 53) else "reviewed in Stage 3 (ASSIGNMENT_REVIEW.md)",
            "investigations/%s/REGISTER.md" % t["rel"], t["line"], reg_hash_cache[p],
            ("register status table" if t.get("reg_status", "") else
             "no original status table in the register (v001 to v004); no status assigned" if t["release"] <= 4 else
             "register status table: entry empty"),
            "not recorded",
        ])
    with open(os.path.join(out, "THEOREM_CROSSWALK.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "theorem", "title", "release", "register_status", "register_provenance", "status_flags_in_section",
                    "registry_class", "class_note", "correction_refs", "later_release_relation", "external_inputs",
                    "part", "primary_chapter", "secondary_chapters", "chapter_basis",
                    "source_register", "source_line", "source_register_sha256",
                    "status_basis", "independent_proof_review"])
        w.writerows(cw_rows)

    # ---- dependencies ---------------------------------------------------------------------
    dep_rows = []
    for i in range(1, 90):
        refs = refs_in(thm[i]["text"], i)
        for j in sorted(refs):
            if j < 1 or j > 89:
                sys.exit("reference to T%d outside T01..T89 in T%02d" % (j, i))
            kind = "cites_earlier" if j < i else "forward_reference"
            dep_rows.append(["T%02d" % i, "T%02d" % j, "v%03d" % thm[i]["release"], "v%03d" % thm[j]["release"],
                             kind, refs[j],
                             "textual citation inside the register section of T%02d (automatic extraction; logical dependency to be reviewed in Stage 3)" % i])
    with open(os.path.join(out, "PROOF_DEPENDENCIES.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["from", "to", "from_release", "to_release", "kind", "occurrences", "basis"])
        w.writerows(dep_rows)

    # ---- frozen hashes --------------------------------------------------------------------
    hrows = []
    problems = []
    for v in range(1, 1 if a.no_hashes else 13):
        rel = "AXA_I_v%03d" % v
        mpath = os.path.join(frozen, rel, "MANIFEST.json")
        with open(mpath, encoding="utf-8") as mf:
            man = json.load(mf)
        hrows.append([rel, "MANIFEST.json", sha256_file(mpath), os.path.getsize(mpath), "n/a (manifest itself)"])
        for k in sorted(man["sha256"]):
            p = os.path.join(frozen, rel, k)
            if not os.path.isfile(p):
                if a.allow_partial:
                    hrows.append([rel, k, man["sha256"][k], "", "MISSING (partial test run)"])
                    continue
                problems.append((rel, k, "missing"))
                continue
            h = sha256_file(p)
            ok = (h == man["sha256"][k])
            if not ok:
                problems.append((rel, k, "hash differs from manifest"))
            hrows.append([rel, k, h, os.path.getsize(p), "yes" if ok else "NO"])
    if problems and not a.allow_partial:
        sys.exit("frozen source problems: %s" % problems[:5])
    if not a.no_hashes:
        with open(os.path.join(out, "FROZEN_SOURCE_HASHES.csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["release", "file", "sha256", "bytes", "matches_release_manifest"])
            w.writerows(hrows)

    # ---- open problems extract ------------------------------------------------------------
    opat = re.compile(r"^(?:[-*]\s*|\|\s*|\d+\.\s*)\**\s*AXA-O(\d+)\b")
    last = {}
    for v in range(1, 13):
        for l in read(os.path.join(frozen, "AXA_I_v%03d" % v, "REGISTER.md")).split("\n"):
            m = opat.match(l)
            if m:
                ids = [int(x) for x in re.findall(r"O(\d+)", re.split(r"[—:]| \(|\.\*\*", l, maxsplit=1)[0])] or [int(m.group(1))]
                for oid in ids:
                    last[oid] = (v, l.strip())
    with open(os.path.join(out, "OPEN_PROBLEMS_EXTRACT.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "last_stated_in", "line_as_registered"])
        for oid in sorted(last):
            w.writerow(["O%02d" % oid, "v%03d" % last[oid][0], last[oid][1]])

    # ---- generated LaTeX registries -------------------------------------------------------
    gdir = os.path.join(out, "generated")
    os.makedirs(gdir, exist_ok=True)
    cls_text = {"registered": "registered", "corrected": "corrected", "withdrawn": "withdrawn (not a valid theorem)",
                "inherited_part": "inherited part"}

    def cls_label(i):
        c = CLASSES.get(i, ("registered", "", ""))[0]
        return ", ".join(cls_text[x] for x in c.split(";") if x != "registered") or "registered"

    for ch in range(1, 18):
        prim = [i for i in range(1, 90) if PRIMARY[i] == ch]
        sec = [i for i in range(1, 90) if ch in SECONDARY.get(i, [])]
        lines = ["% Machine-generated by scripts/build_tables.py from the frozen registers. Do not edit."]
        def table(ids, caption, with_primary):
            L = ["\\begin{longtable}{@{}p{0.07\\textwidth}p{0.09\\textwidth}p{0.11\\textwidth}p{0.40\\textwidth}p{0.17\\textwidth}@{}}", "\\caption*{%s}\\\\" % caption,
                 "\\toprule ID & Release & %s & Result & Class \\\\ \\midrule \\endhead" % ("Primary ch." if with_primary else "Source")]
            for i in ids:
                t = thm[i]
                third = str(PRIMARY[i]) if with_primary else "AXA-I"
                L.append("T%02d & v%03d & %s & %s & %s \\\\" % (i, t["release"], third, tex_title(t["title"]), cls_label(i)))
            L += ["\\bottomrule", "\\end{longtable}"]
            return L
        if prim:
            lines += table(prim, "Registered results assigned to this chapter", False)
        else:
            lines.append("\\noindent\\emph{No registered result is assigned to this chapter as primary material.}\\par")
        if sec:
            lines += table(sec, "Registered results read here as secondary material", True)
        with open(os.path.join(gdir, "ch%02d_registry.tex" % ch), "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(lines) + "\n")

    summary = dict(theorems=len(cw_rows), dependency_edges=len(dep_rows), hashed_files=len(hrows),
                   open_problem_ids=len(last), withdrawn=[r[0] for r in cw_rows if "withdrawn" in r[7]],
                   corrected=sum(1 for r in cw_rows if "corrected" in r[7]),
                   inherited_part=[r[0] for r in cw_rows if "inherited_part" in r[7]])
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
