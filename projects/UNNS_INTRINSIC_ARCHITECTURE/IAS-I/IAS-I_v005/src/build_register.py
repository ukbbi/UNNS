"""Writes GENERAL_STRUCTURAL_REGISTER.md and .csv from one table (UTF-8 with BOM, CRLF for the CSV)."""
import csv, os

FIELDS = ["Identifier", "Title", "Mathematical object", "Access mechanism", "Additional construction",
          "Established property", "Invariance", "Dependence", "Correspondence", "Obstruction",
          "Foundational significance", "Source and status", "Claim class", "Evidence type", "Review state"]

P = "PENDING"
ENTRIES = [
 ["ISR-033", "The embedding order and the levels of identity",
  "connected, locally finite, rigid structures", "universal, existential and infinitary formulas", "self-embeddings",
  "self-embeddings order the elements; universally definable means minimal; one minimal element makes every element Sigma_2; d-Sigma_2 Scott sentence",
  "isomorphism", "ISR-025", "analogue of the Scott sentence theory of finitely generated structures",
  "needs local finiteness; levels without a minimal element not settled beyond Pi_2",
  "relates the complexity of identity to the self-similarity of the architecture", "IAS-I v005 L1, T2-T5", "II",
  "exact proof with cited theorems; finite check K01", P],
 ["ISR-034", "Identity profile of the nesting laws",
  "cover graphs of G_k", "computable infinitary formulas", "scaling x -> cx",
  "1 is universally definable and not existentially; every other state is Sigma_2 and Pi_2 and neither lower; Scott complexity d-Sigma_2",
  "all k >= 2", "ISR-033, scale copies", "scale-copy theorem of UNNS-SCALE-I for k = 2; sharpens IAS-I v004 T6",
  "finitary formulas attain the levels only for k = 2", "the same infinitary complexity in both regimes",
  "IAS-I v005 P6, T7, C7.1", "II", "exact proof; finite checks K02-K06", P],
 ["ISR-035", "Scaling limit and dependence on presentation",
  "cover graphs, their limit and the reachability order", "multiplication of states", "union of enlargements",
  "the limit is vertex-transitive and satisfies every Pi_2 sentence of G_k; scaling by 2 does not reflect reachability",
  "-", "ISR-034", "parallel to metric non-expansion in UNNS-SCALE-I", "self-embeddings of the order not determined",
  "a property of one presentation need not hold in another with the same symmetries", "IAS-I v005 T8, P9", "II",
  "exact proof; finite checks K07, K08", P],
 ["ISR-036", "Observation geometry",
  "cover graphs of G_k and distributed structures", "pointed balls, first-order formulas", "observation ultrametric",
  "null and elementary scalings characterised; definable maps in distributed structures stay close and are Lipschitz",
  "-", "ISR-025, ISR-026", "UNNS-SCALE-I boundary law covers k = 2", "no statistical family attached",
  "finite observation cannot move far in a distributed architecture", "IAS-I v005 T11, C11.1, T12", "II",
  "exact proof with cited theorems; finite checks K10, K11", P],
 ["ISR-037", "Vanishing average uncertainty",
  "rigid locally finite structures with a probability", "pointed balls", "probability of finite entropy",
  "conditional entropy given the radius-R ball tends to zero in both regimes", "-", "ISR-025",
  "same formal quantity as in Generative Information Geometry", "no rate",
  "the regimes differ pointwise and not on average", "IAS-I v005 P13", "II", "exact proof", P],
 ["ISR-038", "Reconstruction through a definable orbit",
  "any structure with a definable origin and step", "transitive closure on pairs", "none",
  "addition and multiplication on the orbit; exactly the arithmetical relations in three architectures",
  "choice of architecture among those listed", "ISR-029", "classical transitive-closure logic",
  "transport to all elements needs a definable numbering", "isolates the resource behind arithmetic reconstruction",
  "IAS-I v005 T14, C14.1", "II", "exact proof; finite checks K12, K13, K16", P],
 ["ISR-039", "Distributed identity relative to the means of access",
  "a two-sided Fibonacci word with a centre of symmetry", "first-order logic against paired closure", "none",
  "no position is first-order definable; every position is definable with transitive closure on pairs",
  "-", "ISR-038", "completes the word example of ISR-032", "words without a centre not treated",
  "whether identity is distributed depends on the logical means", "IAS-I v005 T15", "II",
  "exact proof; finite check K17", P],
 ["ISR-040", "Two independent features of identity",
  "monoid, word and arithmetic architectures", "self-embeddings and finite formulas", "none",
  "rooted or not and definable or distributed occur in all four combinations", "-", "ISR-026, ISR-033",
  "extends the independent doors of IAS-I v004", "five examples; no general classification",
  "separates self-similarity from locality of identity", "IAS-I v005 T7, P15, P16", "II", "exact proof; finite checks K14, K15", P],
]


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    with open(os.path.join(root, "GENERAL_STRUCTURAL_REGISTER.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        w.writerows(ENTRIES)
    out = ["# General Structural Register", "", "UNNS Research Collective. Entries added by IAS-I v005; ISR-001 to ISR-032 are in `../IAS-I_v001/` to `../IAS-I_v004/`. "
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
