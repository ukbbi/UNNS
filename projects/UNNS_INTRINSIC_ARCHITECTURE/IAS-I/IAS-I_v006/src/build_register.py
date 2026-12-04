"""Writes GENERAL_STRUCTURAL_REGISTER.md and .csv from one table (UTF-8 with BOM, CRLF for the CSV)."""
import csv, os

FIELDS = ["Identifier", "Title", "Mathematical object", "Access mechanism", "Additional construction",
          "Established property", "Invariance", "Dependence", "Correspondence", "Obstruction",
          "Foundational significance", "Source and status", "Claim class", "Evidence type", "Review state"]

P = "PENDING"
ENTRIES = [
 ["ISR-041", "Reduction of the scaling question",
  "cover graphs of G_k", "self-embeddings", "the scale copy of f(1)",
  "a self-embedding is the scaling by f(1) iff its image lies in f(1)Z", "all k >= 2", "ISR-033, ISR-034",
  "proposed in the UNNS Research Collective review of IAS-I v005", "needs rigidity",
  "reduces the question to whether the scale copy can be left", "IAS-I v006 P1", "II", "exact proof", P],
 ["ISR-042", "A root outside the scale copy",
  "cover graphs of G_k", "induced self-embeddings", "multiplication by q^k off the root",
  "1 -> (2q-1)^(k-1), x -> q^k x is a self-embedding and not a scaling", "all k >= 2, q >= 3", "ISR-041",
  "induced self-embedding of the arithmetic graph of UNNS-SCALE for k = 2", "-",
  "self-similarity of the architecture is not exhausted by scale", "IAS-I v006 T2", "II",
  "exact proof; counterexample; finite check K01", P],
 ["ISR-043", "Free leaves",
  "cover graphs of G_k, k >= 3", "induced self-embeddings", "independent relocation of squarefree leaves",
  "continuum many self-embeddings; x is taken to (2x-1)^(k-1) for squarefree x >= 3", "all k >= 3", "ISR-042",
  "-", "states divisible by a (k-1)-th power not classified",
  "the embedding order is strictly larger than divisibility", "IAS-I v006 T3, T4", "II",
  "exact proof; counterexample; finite checks K02, K03", P],
 ["ISR-044", "Propagation of a translation step",
  "upper-injective cover morphisms of G_2", "the step x -> 4x", "quotient semigroup of the other steps",
  "the translation is preserved at every x >= 2 or at none", "k = 2; propagation for all k >= 2", "v002 L2",
  "-", "connectivity without the translation not proved for k >= 3",
  "a single edge carries global information", "IAS-I v006 L5, L6, T7", "II", "exact proof; finite checks K04, K05", P],
 ["ISR-045", "A coincidence theorem for step ratios",
  "the ratios r_n for k = 2", "products of two ratios", "labels p and p(p-2)",
  "r_l r_{p(p-2)} = r_m r_p has only l = p, m = p(p-2) for odd p >= 5", "k = 2", "-", "-",
  "no analogue proved for k >= 3", "forces the image of the label p", "IAS-I v006 T8", "II",
  "exact proof; finite checks K06, K07", P],
 ["ISR-046", "Core rigidity and classification",
  "cover morphisms and self-embeddings of G_2", "one preserved translation edge", "none",
  "f(x) = cx for x >= 2; translation-preserving self-embeddings are the maps f_{c,d}; monoid over (Z_{>0}, x)",
  "k = 2", "ISR-044, ISR-045", "extends the scale-copy description of UNNS-SCALE",
  "maps preserving no translation step not excluded", "scale is determined locally; only the root has a choice",
  "IAS-I v006 L9, T10, T11", "II", "exact proof; finite checks K08-K12", P],
 ["ISR-047", "Algebra of nesting",
  "monoid of self-embeddings of G_k", "composition", "scalings and the maps of T2, T3",
  "left cancellative, not right cancellative, not commutative; for k >= 3 the image of 1 and of all non-leaf states leave 2^aleph0 self-embeddings",
  "all k >= 2; k >= 3 for the fibre statement", "ISR-042, ISR-043", "arithmetic multiplication is commutative and cancellative",
  "-", "two nested copies can agree after restriction to a deeper copy", "IAS-I v006 C2.1, C3.1", "II",
  "corollary; finite checks K15, K16", P],
 ["ISR-048", "Finite exclusions for the remaining case",
  "the cover graph of G_2", "balls of radius at most 4", "exhaustive search",
  "105 of 107 pairs x not dividing y on 2 <= x <= 6, y <= 30 admit no self-embedding x -> y", "stated range",
  "ISR-046", "-", "pairs (2, 27) and (5, 8) undecided", "evidence on the embedding order for k = 2",
  "IAS-I v006 F12", "II", "finite certificate; check K13", P],
]


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    with open(os.path.join(root, "GENERAL_STRUCTURAL_REGISTER.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        w.writerows(ENTRIES)
    out = ["# General Structural Register", "", "UNNS Research Collective. Entries added by IAS-I v006; ISR-001 to ISR-040 are in `../IAS-I_v001/` to `../IAS-I_v005/`. "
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
