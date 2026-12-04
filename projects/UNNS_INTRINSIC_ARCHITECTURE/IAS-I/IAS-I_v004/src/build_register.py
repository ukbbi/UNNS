"""Writes GENERAL_STRUCTURAL_REGISTER.md and .csv from one table (UTF-8 with BOM, CRLF for the CSV)."""
import csv, os

FIELDS = ["Identifier", "Title", "Mathematical object", "Access mechanism", "Additional construction",
          "Established property", "Invariance", "Dependence", "Correspondence", "Obstruction",
          "Foundational significance", "Source and status", "Claim class", "Evidence type", "Review state"]

P = "PENDING"
ENTRIES = [
 ["ISR-025", "Separation by finite neighbourhoods",
  "elements of a locally finite rigid structure", "pointed balls", "none",
  "distinct elements have distinct balls at some radius, hence distinct types", "-", "local finiteness, rigidity",
  "extends ISR-017 beyond the nesting family", "no uniform radius in general",
  "identity is complete even where no formula holds it", "IAS-I v004 T1", "II", "exact proof; finite check K01", P],
 ["ISR-026", "Two regimes of identity",
  "connected, locally finite, rigid structures", "formulas and pointed balls", "none",
  "all elements definable, or none; equivalently one radius separates an element from all others, or none does",
  "isomorphism", "ISR-025", "extends the one-definable-vertex principle of IAS-I v003 G0; G_2 and G_k (k >= 3) realise the two; so do one- and two-sided words",
  "needs connectivity and local finiteness", "a structural criterion for where identity is held",
  "IAS-I v004 T2, C2.1-C2.3, T9", "II", "exact proof with cited theorems; finite checks K02, K03, K12", P],
 ["ISR-027", "Hypotheses of the identity theorems",
  "countermodels", "types of elements", "none",
  "without local finiteness types may coincide; without connectivity the regimes mix; without rigidity identity fails",
  "-", "classical locality", "delimits ISR-025 and ISR-026", "sufficiency of other hypotheses not studied",
  "shows each hypothesis carries weight", "IAS-I v004 P10", "II", "exact proof (counterexamples)", P],
 ["ISR-028", "No definable order from local relations",
  "infinite sets in locally finite structures", "first-order formulas with parameters", "none",
  "no formula strictly orders an infinite set; reachability and numerical order not definable from covers",
  "-", "local finiteness", "classical locality of first-order logic", "says nothing about closure operators",
  "separates elementary relations from unbounded history", "IAS-I v004 T3, C3.1", "II", "exact proof with cited theorems", P],
 ["ISR-029", "Arithmetic through paired iteration",
  "cover graph of G_2", "first-order logic with deterministic transitive closure on pairs", "index copy on the powers of 4",
  "the definable relations are exactly the arithmetical ones", "all order automorphisms",
  "ISR-019 and the dyadic map", "completes ISR-023 from the other side", "not shown for the first-order order or for k >= 3",
  "identifies a resource that turns determination into computation", "IAS-I v004 L4, T5, C5.1", "II",
  "exact proof; finite checks K04-K08", P],
 ["ISR-030", "Ladder of languages on one architecture",
  "states of G_k", "first-order, closure, computable infinitary and infinitary logics", "none",
  "distinct sets of definable relations on the same structure with the same symmetries", "automorphisms",
  "ISR-025, ISR-028, ISR-029", "makes accessibility a function of structure and language",
  "the position of the first-order order inside arithmetic is open",
  "what is accessible depends on the language as well as the architecture", "IAS-I v004 T6", "II",
  "exact proof with cited theorems", P],
 ["ISR-031", "Common refinement and interchangeable atoms",
  "atomic cancellative reduced commutative monoids", "divisibility order", "none",
  "common refinement forces freeness and the full symmetric group on atoms", "permutations of atoms",
  "primality of atoms", "refinement property of the Common Refinement investigation; monoid counterpart of ISR-024", "failure of refinement is not sufficient for rigidity",
  "route closure leaves atom identities undetermined", "IAS-I v004 T7", "II", "exact proof (classical core); finite check K11", P],
 ["ISR-032", "A distinguished origin excludes distributed identity",
  "finitely generated cancellative reduced commutative monoids", "covering graph", "none",
  "either a symmetry exists or every element is definable", "monoid cover graph", "ISR-026",
  "also the one-sided word", "does not decide rigidity", "an origin turns determination into description",
  "IAS-I v004 P8, C9.1", "II", "exact proof", P],
]


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    with open(os.path.join(root, "GENERAL_STRUCTURAL_REGISTER.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        w.writerows(ENTRIES)
    out = ["# General Structural Register", "", "UNNS Research Collective. Entries added by IAS-I v004; ISR-001 to ISR-010 are in `../IAS-I_v001/`, ISR-011 to ISR-017 in `../IAS-I_v002/`, ISR-018 to ISR-024 in `../IAS-I_v003/`. "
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
