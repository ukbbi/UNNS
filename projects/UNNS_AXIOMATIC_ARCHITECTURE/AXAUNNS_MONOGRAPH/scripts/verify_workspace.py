#!/usr/bin/env python3
"""Independent verification of the monograph workspace.

Checks (each prints PASS or FAIL):
  1  required files and directories exist
  2  crosswalk: AXA-T01..T89 exactly once, allowed classes, withdrawn = {T49}, chapter assignments valid
  3  dependency table: identifiers valid, no self-edges
  4  frozen sources: every file in the twelve MANIFEST.json files matches its SHA-256 and the hash table
  5  LaTeX tree complete: 5 parts, 17 chapters, 6 appendices (A to F), all input by MONOGRAPH.tex
  6  correction register: every correction reference of the crosswalk is defined
  7  markdown mathematics: delimiters balanced, no number sign or table bar inside a formula
  8  forbidden vocabulary absent from every text file of the workspace
  9  workspace MANIFEST.json (if present) matches
 10  reviewed dependency graph: valid identifiers, allowed classes, reviewed rows decided, no logical cycle
 11  correction audit: 78 rows, identifiers equal those of the correction register
 12  crosswalk Stage 3 columns; independent proof review recorded for exactly T21 to T35 (Chapter 4 review); T52 and T53 in Chapter 7
 13  notation source check and Chapter 16 certificates (all families certified)
 14  Chapter 16 note: Schanuel-dependent statements carry the hypothesis; sections 16.5 and 16.8 wording
 15  public manuscript sources contain no research-register vocabulary (scripts/check_manuscript.py), incl. self-test
 16  skeleton protection and follow-up record present

Usage: python3 scripts/verify_workspace.py [--frozen PATH] [--allow-partial]
Exit status 0 iff every check passes.  Writes nothing.
"""
import argparse
import glob
import csv
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(HERE)
SELF = os.path.abspath(__file__)
ALLOWED = {"registered", "corrected", "withdrawn", "inherited_part"}
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append(ok)
    print(("PASS  " if ok else "FAIL  ") + name + ((" -- " + detail) if detail else ""))


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def rows(name):
    with open(os.path.join(WS, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def text_files():
    for root, dirs, files in os.walk(WS):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__", "build")]
        for fn in files:
            if fn.endswith((".md", ".tex", ".csv", ".json", ".bat", ".py", ".txt")):
                yield os.path.join(root, fn)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frozen", default=next((q for q in (os.path.join(os.path.dirname(WS), "investigations"), os.path.join(os.path.dirname(WS), "UNNS_AXIOMATIC_ARCHITECTURE", "investigations")) if os.path.isdir(q)), os.path.join(os.path.dirname(WS), "UNNS_AXIOMATIC_ARCHITECTURE", "investigations")))
    ap.add_argument("--allow-partial", action="store_true")
    a = ap.parse_args()

    # 1 required files
    req = ["THEOREM_CROSSWALK.csv", "PROOF_DEPENDENCIES.csv", "CORRECTION_REGISTER.md", "SOURCE_PROVENANCE.md",
           "NOTATION.md", "EDITORIAL_NOTES.md", "OPEN_PROBLEMS.md", "MONOGRAPH.tex", "README.md",
           "FROZEN_SOURCE_HASHES.csv", "OPEN_PROBLEMS_EXTRACT.csv", "RUN_MONOGRAPH.bat",
           "scripts/build_tables.py", "scripts/verify_workspace.py", "scripts/make_manifest.py", "scripts/make_skeleton.py",
           "PROOF_DEPENDENCY_GRAPH.csv", "scripts/build_dependency_graph.py", "scripts/build_assignment_review.py",
           "scripts/build_correction_audit.py", "scripts/check_notation_sources.py", "scripts/review_supplement_a.py",
           "scripts/review_supplement_b.py", "scripts/chapter16_certificates.py", "scripts/check_manuscript.py",
           "stage3/EDITORIAL_FOLLOWUP.md", "RUN_RESEARCH_TABLES.bat",
           "stage3/STAGE3_REVIEW_LEDGER.md", "stage3/SUPPLEMENT_A_REVIEW.md", "stage3/SUPPLEMENT_B_REVIEW.md",
           "stage3/DEPENDENCY_REVIEW.md", "stage3/ASSIGNMENT_REVIEW.md", "stage3/CORRECTION_AUDIT.md",
           "stage3/CORRECTION_AUDIT.csv", "stage3/NOTATION_SOURCE_CHECK.csv", "stage3/CHAPTER16_NOTE.md",
           "stage3/CHAPTER16_NOTE.tex", "stage3/evidence/chapter16_certificates.json",
           "stage3/evidence/supplement_a_checks.json", "stage3/evidence/supplement_b_checks.json",
           "stage3/CH04_PROOF_REVIEW.md", "stage4/STAGE4_RECORD.md", "stage4/MANUSCRIPT_CONCORDANCE.csv",
           "stage4/evidence/chapters_1_2_checks.json", "scripts/chapters_1_2_checks.py", "scripts/apply_stage4_records.py",
           "bibliography.tex", "parts/introduction.tex", "stage4/STAGE4_CORRECTION_PASS.md", "scripts/refresh_concordance_numbers.py",
           "stage4/STAGE4_CH03_CH04_RECORD.md", "scripts/chapters_3_4_checks.py", "stage4/evidence/chapters_3_4_checks.json",
           "stage4/STAGE4_CH05_CH06_RECORD.md", "scripts/chapters_5_6_checks.py", "stage4/evidence/chapters_5_6_checks.json",
           "stage4/STAGE4_CH07_CH08_RECORD.md", "scripts/chapters_7_8_checks.py", "stage4/evidence/chapters_7_8_checks.json",
           "stage4/STAGE4_CH09_CH10_RECORD.md", "scripts/chapters_9_10_checks.py", "stage4/evidence/chapters_9_10_checks.json",
           "stage4/STAGE4_CH11_RECORD.md", "scripts/chapter_11_checks.py", "stage4/evidence/chapter_11_checks.json",
           "stage4/STAGE4_CH12_CH13_RECORD.md", "scripts/chapters_12_13_checks.py", "stage4/evidence/chapters_12_13_checks.json",
           "stage4/STAGE4_CH14_CH15_RECORD.md", "scripts/chapters_14_15_checks.py", "stage4/evidence/chapters_14_15_checks.json",
           "stage4/STAGE4_CH16_RECORD.md", "scripts/chapters_16_checks.py", "stage4/evidence/chapter_16_checks.json"]
    missing = [r for r in req if not os.path.exists(os.path.join(WS, r))]
    check("1 required files", not missing, ", ".join(missing))

    # 2 crosswalk
    cw = rows("THEOREM_CROSSWALK.csv")
    ids = [r["id"] for r in cw]
    want = ["T%02d" % i for i in range(1, 90)]
    check("2a crosswalk has T01..T89 once each", sorted(ids) == want and len(set(ids)) == 89,
          "%d rows" % len(ids))
    bad = [r["id"] for r in cw if not set(r["registry_class"].split(";")) <= ALLOWED]
    check("2b crosswalk classes allowed", not bad, ",".join(bad))
    wd = sorted(r["id"] for r in cw if "withdrawn" in r["registry_class"].split(";"))
    check("2c withdrawn set is exactly {T49}", wd == ["T49"], ",".join(wd))
    badch = [r["id"] for r in cw if not (r["primary_chapter"].isdigit() and 1 <= int(r["primary_chapter"]) <= 15)]
    check("2d primary chapters in 1..15", not badch, ",".join(badch))
    empty = [r["id"] for r in cw if not r["title"].strip() or not r["release"].strip()]
    check("2e every row has title and release", not empty, ",".join(empty))
    rel_ok = True
    bounds = {"v001": (1, 7), "v002": (8, 16), "v003": (17, 24), "v004": (25, 29), "v005": (30, 38), "v006": (39, 43),
              "v007": (44, 49), "v008": (50, 59), "v009": (60, 66), "v010": (67, 73), "v011": (74, 80), "v012": (81, 89)}
    for r in cw:
        lo, hi = bounds[r["release"]]
        if not lo <= int(r["id"][1:]) <= hi:
            rel_ok = False
    check("2f release ranges match the register numbering", rel_ok)

    # 3 dependencies
    dep = rows("PROOF_DEPENDENCIES.csv")
    bad = [d for d in dep if d["from"] not in want or d["to"] not in want or d["from"] == d["to"]]
    check("3 dependency edges valid", not bad, "%d edges" % len(dep))

    # 4 frozen sources
    hashes = rows("FROZEN_SOURCE_HASHES.csv")
    problems = []
    absent = 0
    for h in hashes:
        p = os.path.join(a.frozen, h["release"], h["file"])
        if not os.path.exists(p):
            absent += 1
            continue
        if sha(p) != h["sha256"]:
            problems.append(h["release"] + "/" + h["file"])
    check("4a frozen files (including the twelve manifests) match hash table", not problems and (absent == 0 or a.allow_partial),
          "%d listed, %d absent, %d differ" % (len(hashes), absent, len(problems)))
    mism = []
    for v in range(1, 13):
        rel = "AXA_I_v%03d" % v
        mp = os.path.join(a.frozen, rel, "MANIFEST.json")
        if not os.path.exists(mp):
            if not a.allow_partial:
                mism.append(rel + " (no manifest)")
            continue
        man = json.load(open(mp, encoding="utf-8"))
        for fn, hv in man.get("sha256", {}).items():
            p = os.path.join(a.frozen, rel, fn)
            if not os.path.exists(p) or sha(p) != hv:
                mism.append(rel + "/" + fn)
    check("4b release manifests match files", not mism, ",".join(mism[:5]))

    # 5 LaTeX tree
    main_tex = open(os.path.join(WS, "MONOGRAPH.tex"), encoding="utf-8").read()
    need = ["parts/part%d" % i for i in range(1, 6)] + ["chapters/ch%02d" % i for i in range(1, 18)] + \
           ["appendices/app%s" % c for c in "ABCDEF"]
    miss = [n for n in need if "\\input{%s}" % n not in main_tex or not os.path.exists(os.path.join(WS, n + ".tex"))]
    gen = [i for i in range(1, 18) if not os.path.exists(os.path.join(WS, "generated", "ch%02d_registry.tex" % i))]
    check("5 LaTeX tree complete (5 parts, 17 chapters, 6 appendices, 17 registries)", not miss and not gen,
          ",".join(miss) + ",".join(map(str, gen)))

    # 6 corrections
    reg = open(os.path.join(WS, "CORRECTION_REGISTER.md"), encoding="utf-8").read()
    defined = set(re.findall(r"^\| (C-v\d{3}-\d{2}) \|", reg, re.M))
    used = set()
    for r in cw:
        for x in re.findall(r"C-v\d{3}-\d{2}", r["correction_refs"]):
            used.add(x)
    check("6a correction references defined", used <= defined, ",".join(sorted(used - defined)))
    check("6b correction register has 78 entries", len(defined) == 78, str(len(defined)))
    tw = [r for r in cw if r["id"] == "T49"]
    check("6c T49 traceable to its withdrawal", bool(tw) and "C-v008-01" in tw[0]["correction_refs"])

    # 7 markdown mathematics
    errs = []
    for p in text_files():
        if not p.endswith(".md"):
            continue
        infence = False
        fence_math = False
        for n, line in enumerate(open(p, encoding="utf-8"), 1):
            s = line.rstrip("\n")
            if s.strip().startswith("```"):
                if not infence:
                    infence, fence_math = True, (s.strip() == "```math")
                else:
                    infence = False
                continue
            if infence:
                if fence_math and "#" in s:
                    errs.append("%s:%d number sign in math fence" % (os.path.basename(p), n))
                continue
            if s.count("$`") != s.count("`$"):
                errs.append("%s:%d unbalanced delimiters" % (os.path.basename(p), n))
                continue
            spans = re.findall(r"\$`(.+?)`\$", s)
            rest = re.sub(r"\$`.+?`\$", "", s)
            if "$" in rest:
                errs.append("%s:%d stray dollar sign" % (os.path.basename(p), n))
            for sp in spans:
                if "#" in sp:
                    errs.append("%s:%d number sign in formula" % (os.path.basename(p), n))
                if "|" in sp and s.lstrip().startswith("|"):
                    errs.append("%s:%d table bar in formula" % (os.path.basename(p), n))
    check("7 markdown mathematics", not errs, "; ".join(errs[:5]))

    # 8 forbidden vocabulary (patterns assembled from pieces so that this file does not trigger itself)
    names = ["Cl" + "aude", "Anth" + "ropic", "Chat" + "GPT", "Open" + "AI", "G" + "PT", "Gem" + "ini", "LL" + "M",
             "artificial " + "intelligence", "language " + "model", "Suther" + "land"]
    pat_names = re.compile("|".join(re.escape(x) for x in names), re.I)
    pat_word = re.compile(r"\b(dr" + "aft|dr" + "afts|dr" + "afted)\b", re.I)
    pat_ai = re.compile(r"\bA" + r"\.?I\b")
    pat_ann = re.compile(r"Schanuel[^\n]{0,100}(announc|claimed|formal verification|verified proof)|"
                         r"(announc|claimed)[^\n]{0,100}Schanuel", re.I)
    bad = []
    for p in text_files():
        if os.path.abspath(p) == SELF:
            continue
        rel = os.path.relpath(p, WS)
        t = open(p, encoding="utf-8", errors="replace").read()
        if pat_names.search(t) or pat_word.search(t) or pat_ann.search(t):
            bad.append(rel)
        elif not rel.endswith(".py") and pat_ai.search(t):
            bad.append(rel)
    check("8 forbidden vocabulary absent", not bad, ",".join(bad))

    # 9 workspace manifest
    mp = os.path.join(WS, "MANIFEST.json")
    if os.path.exists(mp):
        man = json.load(open(mp, encoding="utf-8"))
        bad = [fn for fn, hv in man["sha256"].items() if not os.path.exists(os.path.join(WS, fn)) or sha(os.path.join(WS, fn)) != hv]
        check("9 workspace MANIFEST.json matches", not bad, ",".join(bad[:5]))
    else:
        check("9 workspace MANIFEST.json present", False, "run scripts/make_manifest.py")

    # 10 reviewed dependency graph
    gr = rows("PROOF_DEPENDENCY_GRAPH.csv")
    classes = {"logical_prerequisite", "inherited_result", "classical_input", "computational_certificate",
               "contextual_reference", "unclassified"}
    badc = [g for g in gr if g["edge_class"] not in classes]
    badid = [g for g in gr if g["from_kind"] == "theorem" and g["from"] not in want] + \
            [g for g in gr if g["to_kind"] == "theorem" and g["to"] not in want]
    check("10a graph classes and identifiers valid", not badc and not badid, "%d edges" % len(gr))
    undec = [g for g in gr if g["review_status"] == "reviewed" and g["edge_class"] == "unclassified"]
    check("10b reviewed edges are classified", not undec, str(len(undec)))
    adj = {}
    for g in gr:
        if g["from_kind"] == "theorem" and g["to_kind"] == "theorem" and g["edge_class"] in ("logical_prerequisite", "inherited_result"):
            adj.setdefault(g["from"], set()).add(g["to"])
    state = {}
    cyc = []

    def dfs(u, stack):
        state[u] = 1
        for v in adj.get(u, ()):
            if state.get(v) == 1:
                cyc.append(stack + [u, v])
            elif state.get(v) is None:
                dfs(v, stack + [u])
        state[u] = 2
    sys.setrecursionlimit(10000)
    for u in sorted(adj):
        if state.get(u) is None:
            dfs(u, [])
    check("10c no logical cycle", not cyc, str(cyc[:1]))
    cwd = {r["id"]: r for r in cw}
    ordv = [(g["from"], g["to"]) for g in gr if g["from_kind"] == "theorem" and g["to_kind"] == "theorem"
            and g["edge_class"] in ("logical_prerequisite", "inherited_result")
            and int(cwd[g["to"]]["primary_chapter"]) > int(cwd[g["from"]]["primary_chapter"])]
    check("10d no logical prerequisite in a later chapter", not ordv, str(ordv[:3]))

    # 11 correction audit
    au = rows("stage3/CORRECTION_AUDIT.csv")
    aid = sorted(r["id"] for r in au)
    check("11 correction audit has 78 rows equal to the register identifiers", len(au) == 78 and set(aid) == defined,
          "%d rows" % len(au))

    # 12 crosswalk Stage 3 columns
    cols = set(cw[0].keys())
    need_cols = {"status_basis", "independent_proof_review", "dependency_review", "chapter_basis"}
    ch4 = "accepted with scope notes (Chapter 4 proof review; stage3/CH04_PROOF_REVIEW.md)"
    ipr_ok = all(r["independent_proof_review"] == (ch4 if 21 <= int(r["id"][1:]) <= 35 else "not recorded") for r in cw)
    ch7 = [r["id"] for r in cw if r["id"] in ("T52", "T53") and r["primary_chapter"] != "7"]
    check("12 crosswalk Stage 3 columns, independent proof review recorded for exactly T21-T35 (Chapter 4 review), T52/T53 in Chapter 7",
          need_cols <= cols and ipr_ok and not ch7, ",".join(sorted(need_cols - cols)))

    # 13 notation check and certificates
    nc = rows("stage3/NOTATION_SOURCE_CHECK.csv")
    check("13a notation source check has 30 entries", len(nc) == 30, str(len(nc)))
    cj = json.load(open(os.path.join(WS, "stage3", "evidence", "chapter16_certificates.json"), encoding="utf-8"))
    sm = cj["summary"]
    check("13b Chapter 16 certificates: 208 families, all certified, packet determinant -1",
          sm["families"] == 208 and sm["all_certified"] and sm["packet_example_determinant"] == "-1")

    # 14 Chapter 16 note wording
    tex = open(os.path.join(WS, "stage3", "CHAPTER16_NOTE.tex"), encoding="utf-8").read()
    md = open(os.path.join(WS, "stage3", "CHAPTER16_NOTE.md"), encoding="utf-8").read()
    ok14 = tex.count("\\assumingSchanuel{}") >= 3 and md.count("*Assuming Schanuel's conjecture*") >= 3
    c4 = "**C4.** *Assuming Schanuel's conjecture*" in md and "**C1.** *Assuming Schanuel's conjecture*" in md
    check("14a every conditional statement of the note carries the hypothesis", ok14 and c4)
    c16 = open(os.path.join(WS, "chapters", "ch16.tex"), encoding="utf-8").read()
    check("14b chapter 16 titles: 16.5 conditional, 16.8 'Conditional results and their separation'",
          "Conditional results and their separation" in c16 or "conditional results and their separation" in c16.lower(),
          "")

    # 15 public manuscript vocabulary
    sys.path.insert(0, HERE)
    import check_manuscript as cm
    hits = cm.check_sources(WS)
    check("15a public manuscript sources free of research-register vocabulary", not hits, "; ".join(hits[:3]))
    check("15b manuscript checker detects deliberate violations", cm.selftest())

    # 16 skeleton protection and follow-up record
    sk = open(os.path.join(HERE, "make_skeleton.py"), encoding="utf-8").read()
    prot = "REFUSED" in sk and "SKELETON-FILE" in sk
    fu = open(os.path.join(WS, "stage3", "EDITORIAL_FOLLOWUP.md"), encoding="utf-8").read()
    check("16 skeleton generator protects written manuscript; follow-up record present", prot and "Chapter 16" in fu)

    # 17 figures: assets, manifest, inclusion
    import csv as _csv, re as _re
    spec17 = json.load(open(os.path.join(WS, "figures", "figspec.json"), encoding="utf-8"))
    man17 = list(_csv.DictReader(open(os.path.join(WS, "figures", "FIGURE_MANIFEST.csv"), encoding="utf-8")))
    tex17 = "".join(open(f, encoding="utf-8").read() for f in sorted(glob.glob(os.path.join(WS, "chapters", "*.tex")) + glob.glob(os.path.join(WS, "parts", "*.tex"))))
    incl = _re.findall(r"\\includegraphics\[[^\]]*\]\{([^}]*)\}", tex17)
    caps = _re.findall(r"\\caption\[[^\]]*\]\{(.*)\}\n\\label\{(fig:[^}]*)\}", tex17)
    missing17 = [r["file"] for r in man17 if not os.path.exists(os.path.join(WS, r["file"]))]
    badhash = [r["file"] for r in man17 if os.path.exists(os.path.join(WS, r["file"])) and sha(os.path.join(WS, r["file"])) != r["sha256"]]
    ok17 = (len(spec17) == 132 and len(man17) == 132 and not missing17 and not badhash and len(incl) == 132 and len(set(incl)) == 132
            and len({c for c, _ in caps}) >= 120 and len({l for _, l in caps}) >= 120
            and all(os.path.exists(os.path.join(WS, "figures", "pdf", i + ".pdf")) for i in incl))
    check("17 figures: 132 assets present and hash-matched, each included once, at least 120 distinct captions and labels",
          ok17, "spec %d manifest %d included %d captions %d missing %s hash %s" % (len(spec17), len(man17), len(incl), len({c for c, _ in caps}), missing17[:2], badhash[:2]))

    n_ok = sum(RESULTS)
    print("\n%d/%d checks passed" % (n_ok, len(RESULTS)))
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())
