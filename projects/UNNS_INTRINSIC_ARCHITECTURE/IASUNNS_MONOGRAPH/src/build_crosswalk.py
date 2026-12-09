"""Builds MANUSCRIPT_CROSSWALK.csv from the pinned review registers and the manuscript labels.
Usage: python3 build_crosswalk.py <path to IAS-I at the pinned commit> <monograph folder>
Standard library only."""
import csv, hashlib, re, sys
from pathlib import Path

SHA = "d4c598b8f7c5b671c7e44cd1605c8d262d033a34"
ROOT = "projects/UNNS_INTRINSIC_ARCHITECTURE/IAS-I"
ias, out = Path(sys.argv[1]), Path(sys.argv[2])


def ids(v, s):
    return [f"v00{v} {x}" for x in s.split()]


PART = {}
for part, v, s in [
    ("I", 1, "T1 C1.1 C1.2 T2 C2.1 T3 C3.1 C3.2 Lemma_4.1 T4 C4.1 T5 C5.1 T6 C6.1 T7 C7.1 C7.2 C7.3 C7.4 T8 C8.1 T9"),
    ("I", 2, "T1 L2 L3 T4 C4.1 C4.2 T5"),
    ("II", 2, "L6 L7 L8 T9 C9.1 C9.2 C9.3 C9.4 P10"),
    ("II", 4, "L0 T1"),
    ("III", 2, "P11 P12 Conj._C P13"),
    ("III", 3, "T1 L1 T2 C2.1 G0 C9.5 C9.6 T6 P9 $C_k$ B1 B2"),
    ("III", 4, "T2 C2.1 C2.3 P2.4 T7 P8 T9 C9.1 P10"),
    ("IV", 3, "T3 T4 C4.1 T7 P8 B3 B4"),
    ("IV", 4, "P2.5 T3 C3.1 L4 T5 C5.1 R5.2 T6"),
    ("IV", 5, "T14 C14.1 T15"),
    ("V", 4, "C2.2"),
    ("V", 5, "L1 T2 T3 T4 T5 P6 T7 C7.1 P10 T11 C11.1 T12 P13 P15 P16"),
    ("VI", 5, "T8 P9"),
    ("VI", 6, "P1 T2 T3 T4 C2.1 C3.1 L5 L6 T7 T8 L9 T10 C10.1 T11 C11.1 C11.2 C11.3 C11.4 F12"),
]:
    for i in ids(v, s):
        i = i.replace("Conj._C", "Conj. C").replace("Lemma_4.1", "Lemma 4.1")
        assert i not in PART, i
        PART[i] = part

register = list(csv.DictReader(open(ias / "IAS-I_REVIEW/THEOREM_REGISTER.csv", encoding="utf-8")))
reg_ids = [r["Register ID"] for r in register]
assert len(reg_ids) == 121
assert set(reg_ids) == set(PART), (set(reg_ids) ^ set(PART))

edges = list(csv.DictReader(open(ias / "IAS-I_REVIEW/DEPENDENCY_EDGES.csv", encoding="utf-8")))
declared = {}
for e in edges:
    declared.setdefault(e["Statement"], []).append(e["Depends on"])

# manuscript numbers: read from the .aux file; labels have the form v1:T1
number = {}
aux = out / "manuscript/iasunns.aux"
if aux.exists():
    for m in re.finditer(r"\\newlabel\{src:v(\d):([^}@]+)\}\{\{([^}]*)\}", aux.read_text(encoding="utf-8", errors="replace")):
        number[f"v00{m[1]} " + {"Lemma_4.1": "Lemma 4.1", "ConjC": "Conj. C", "Ck": "$C_k$"}.get(m[2], m[2])] = m[3]

revs = {}
for v in range(1, 7):
    f = ias / f"IAS-I_v00{v}/REVISIONS.md"
    revs[v] = len(re.findall(r"^## Revision \d", f.read_text(encoding="utf-8"), re.M)) if f.exists() else 0

# statements whose proof or statement in the manuscript differs from the release
MOD = {
    "v001 T2": "restated without labelled-system citations; A_P = A_P' proved directly",
    "v001 C2.1": "restated for Prim, Cl, M and the core map; ancestry-set relations given as a remark",
    "v001 T4": "dependence on ANS-I and ANS-II written as a hypothesis of the theorem",
    "v001 C4.1": "dependence on ANS-I and ANS-II written as a hypothesis of the corollary",
    "v001 T6": "presented as the case k=2 of the theorem sourced from v002 T1",
    "v001 C6.1": "stated for every k>=2, using v002 T1",
    "v001 C5.1": "given as a remark",
    "v001 C8.1": "given as a remark",
    "v001 C3.1": "adds the stated consequence: covering pairs are exactly the legal single steps",
}
MOD.update({
    "v002 C9.3": "finding the reference state kept; the rest of the proof taken from the reconstruction theorem from one known coordinate",
    "v002 P12": "contained in v003 T1 and T2; recorded in a remark",
    "v002 Conj. C": "settled by v003 T1; recorded in a remark",
    "v002 P13": "contained in v003 T2; recorded in a remark",
    "v003 G0": "given as a remark; implication also proved as part of v004 T2",
    "v003 $C_k$": "stated as an open hypothesis; no proof",
    "v003 B1": "combined with B2 in one proposition",
    "v003 B2": "combined with B1 in one proposition",
    "v004 R5.2": "given as a remark",
    "v005 T15": "followed by a new theorem on generic words (new:generic)",
    "v004 C2.2": "stated with connectivity for the two regimes; followed by new:five and new:completion",
    "v005 P6": "neighbour count stated for every k after the proof",
    "v005 C7.1": "computable finitary definition of the second form taken from the radius bound v004 P2.4",
    "v005 P10": "self-embeddings obtained from the ratio condition; open conjecture referred to in the text",
    "v005 T3": "levels defined over finitary quantifier-free formulas",
})
MOD.update({
    "v005 T8": "limit graph written G_k^Q; followed by the comparison with the completion (new:placement, new:stable, new:escape)",
    "v006 T2": "proof written out directly instead of as the case L={1} of v006 T3; reachability remark taken from open problem OP27",
    "v006 F12": "presented as a finite certificate of the source release, in a remark with the table as a figure",
    "v006 C11.4": "step using v002 T4 written out",
    "v006 C2.1": "followed by new:descending",
})
REMARK = {"v006 F12", "v001 C5.1", "v001 C8.1", "v002 P12", "v002 Conj. C", "v002 P13", "v003 G0"}
# statements absorbed into a numbered statement or remark
ALIAS = {"v001 C5.1": "rem", "v001 C8.1": "rem"}

# statements referred to by each Part I proof, read from the \ref commands of the manuscript
used = {}
tex = "".join((out / f"manuscript/{n}.tex").read_text(encoding="utf-8") for n in ("part1", "part2", "part2_reconstruction", "part3", "part4", "part5", "part6", "part7"))
lab = lambda v, x: f"v00{v} " + x.replace("Lemma_4.1", "Lemma 4.1")
for m in re.finditer(r"\\src\{(\d)\}\{[^}]*\}\{([^}]*)\}(.*?)\\end\{(?:proof|remark)\}", tex, re.S):
    used[lab(m[1], m[2])] = sorted({lab(a, b) for a, b in re.findall(r"\\ref\{src:v(\d):([^}]*)\}", m[3])} - {lab(m[1], m[2])})

# states assigned by the UNNS Research Collective review of version 0.9 (review/R10)
def review_state(i, evidence):
    if i == "v003 $C_k$":
        return "OPEN HYPOTHESIS"
    if i == "v006 F12":
        return "FINITE CERTIFICATE REPRODUCED"
    if i == "v004 R5.2":
        return "VERIFIED (identity); SURVEY REPRODUCED (finite observation)"
    if i in ("v001 T4", "v001 C4.1", "v003 P9"):
        return "VERIFIED AS CONDITIONAL"
    if i in ("v005 P10", "v006 C11.3"):
        return "VERIFIED; CONDITIONAL PART AS STATED"
    if "cited" in evidence or evidence == "classical":
        return "VERIFIED, USING CITED RESULTS"
    return "VERIFIED"


rows = []
for r in register:
    i = r["Register ID"]
    v = int(i[3])
    if PART[i] in ("I", "II", "III", "IV", "V", "VI"):
        status = "in manuscript with proof"
        if i in REMARK:
            status = "in manuscript as a remark"
        if i == "v006 F12":
            status = "in manuscript as a finite certificate"
        if i == "v004 R5.2":
            status = "in manuscript as a remark"
        if i == "v003 $C_k$":
            status = "in manuscript as an open hypothesis"
            number.setdefault(i, "7.3")
        assert not aux.exists() or i in number or i in MOD, f"missing from manuscript: {i}"
    else:
        status = "assigned to part"
    path = f"{ROOT}/IAS-I_v00{v}/PROOFS.md"
    h = hashlib.sha256((ias / f"IAS-I_v00{v}/PROOFS.md").read_bytes()).hexdigest()
    rows.append({
        "Part": PART[i],
        "Manuscript number": number.get(i, ""),
        "Original source": i,
        "Citation key": f"IAS-v00{v}",
        "Statement": r["Statement"],
        "Scope": r["Domain"],
        "Evidence as stated": r["Evidence as stated"],
        "Declared dependencies": "; ".join(declared.get(i, [])),
        "Source path": path,
        "Commit": SHA,
        "Release revision": revs[v],
        "SHA-256 of source file": h,
        "Dependencies used in manuscript proof": "; ".join(used.get(i, [])),
        "Change from original": MOD.get(i, "none" if PART[i] == "I" else "restated for the monograph; same assertion"),
        "Manuscript status": status,
        "Review state": review_state(i, r["Evidence as stated"]),
    })
order = ["I", "II", "III", "IV", "V", "VI"]
rows.sort(key=lambda x: order.index(x["Part"]))
with open(out / "registers/MANUSCRIPT_CROSSWALK.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)

# no statement may depend on a later part
# register edges read from a textual mention, not used by the proof (checked against PROOFS.md)
MENTION = {("v004 C2.3", "v004 T6"), ("v005 C14.1", "v005 P15")}
bad = [(e["Statement"], PART[e["Statement"]], e["Depends on"], PART[e["Depends on"]])
       for e in edges if e["Depends on"] in PART and e["Statement"] in PART
       and order.index(PART[e["Depends on"]]) > order.index(PART[e["Statement"]])
       and (e["Statement"], e["Depends on"]) not in MENTION]
assert not bad, bad
skipped = [e for e in edges if e["Depends on"] not in PART]
print("rows", len(rows), {p: sum(x["Part"] == p for x in rows) for p in order})
print("edges", len(edges), "to a later part:", len(bad), "not statement-level:", len(skipped))
for b in bad:
    print("  ", b)
for s in skipped:
    print("   unlisted", s["Statement"], "->", s["Depends on"])
