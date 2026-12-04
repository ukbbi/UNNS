"""Writes GENERAL_STRUCTURAL_REGISTER.md and .csv from one table (UTF-8 with BOM, CRLF for the CSV)."""
import csv, os

FIELDS = ["Identifier", "Title", "Mathematical object", "Access mechanism", "Additional construction",
          "Established property", "Invariance", "Dependence", "Correspondence", "Obstruction",
          "Foundational significance", "Source and status", "Claim class", "Evidence type", "Review state"]

P = "PENDING"
ENTRIES = [
 ["ISR-018", "Coincidence-free extreme step",
  "pairs of two-step histories of G_2 from one state", "common upper cover of two covers", "none",
  "the step x -> (x+1)^2 shares no common successor with an intermediate step", "-", "the law G_2",
  "settles the hypothesis recorded in v002", "for k >= 3 only finite searches",
  "an arithmetic fact that turns a local pattern into an identifier", "IAS-I v003 T1", "II",
  "exact proof; finite checks K01-K03", P],
 ["ISR-019", "Arithmetic maps in the bare order",
  "maps x -> 4x, x -> (x+1)^2, x -> 2x+1", "first-order formulas in the covering relation", "none",
  "each map is definable without parameters", "all order automorphisms", "ISR-018 and covering counts",
  "the translation of ISR-012, now first-order for k = 2", "successor, addition, multiplication not obtained",
  "operations, not only identities, expressed by the relations", "IAS-I v003 T2, T3", "II",
  "exact proof; finite checks K05-K07", P],
 ["ISR-020", "Dyadic residues",
  "residue classes modulo powers of 2", "formulas built from ISR-019", "induction on the exponent",
  "each class is definable; squares are definable", "all order automorphisms", "the maps of ISR-019",
  "partial recovery of 2-adic information", "no uniform formula; odd primes not treated",
  "first valuation information expressed by formulas", "IAS-I v003 C2.1, T4, C4.1", "II",
  "exact proof; finite checks K08, K09", P],
 ["ISR-021", "Pointwise definability",
  "individual integers as elements of the order", "formula describing a finite neighbourhood", "radius",
  "every integer is definable; the order is the prime model of its theory", "elementary equivalence",
  "rigidity, connectivity, local finiteness, definability of 1", "the principle G0 holds for any such graph",
  "no bound on formula size", "identity becomes expressible element by element",
  "IAS-I v003 G0, C9.5, C9.6; v002 T1, T9", "II", "exact proof", P],
 ["ISR-022", "Loss of local description for k >= 3",
  "cover graph of G_k", "finite neighbourhoods", "translation by an unused prime",
  "every non-empty definable set is infinite", "local isomorphism", "legality needs a (k-1)-th power",
  "contrasts with k = 2", "the full order is not covered",
  "rigidity does not imply local describability", "IAS-I v003 T6", "II", "exact proof with cited theorem; finite check K11", P],
 ["ISR-023", "Locality limit of the covering relation",
  "first-order definable injective functions", "formulas in the covering relation", "none",
  "bounded displacement; multiplication not definable (addition neither for k = 2)", "-",
  "local finiteness; v001 T7", "applies to every locally finite system as to displacement",
  "unbounded reachability is not covered", "confines the open problem to the role of unbounded history",
  "IAS-I v003 T7, P8", "II", "exact proof with cited theorems", P],
 ["ISR-024", "Sources of lost identity",
  "grammars with finitely many rules; the rule of G_2 over other domains", "automorphisms of the step graph", "none",
  "unused primes, units and ring automorphisms give symmetries", "the constructed maps", "choice of rules and domain",
  "complements the divisibility order", "sufficient conditions only; no criterion for rigidity",
  "identifies what a rigid grammar has to avoid", "IAS-I v003 B3, B4", "II", "exact proof; finite checks K13, K14", P],
]


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    with open(os.path.join(root, "GENERAL_STRUCTURAL_REGISTER.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        w.writerows(ENTRIES)
    out = ["# General Structural Register", "", "UNNS Research Collective. Entries added by IAS-I v003; ISR-001 to ISR-010 are in `../IAS-I_v001/`, ISR-011 to ISR-017 in `../IAS-I_v002/`. "
           "One entry per structure, with the ten register fields and three control fields. "
           "T, L, P and C numbers refer to `PROOFS.md`.", "",
           "Claim classes: I access-specific; II intrinsic within a stated domain; III cross-domain invariant; "
           "IV candidate foundational. No entry is assigned III or IV.", ""]
    for e in ENTRIES:
        assert len(e) == len(FIELDS)
        out += [f"## {e[0]} — {e[1]}", "", "| Field | Content |", "|---|---|"]
        out += [f"| {k} | {v.replace('|', '/')} |" for k, v in zip(FIELDS[2:], e[2:])]
        out.append("")
    with open(os.path.join(root, "GENERAL_STRUCTURAL_REGISTER.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print(len(ENTRIES), "entries")


if __name__ == "__main__":
    main()
