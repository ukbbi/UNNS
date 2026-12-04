"""Writes GENERAL_STRUCTURAL_REGISTER.md and .csv from one table (UTF-8 with BOM, CRLF for the CSV)."""
import csv, os

FIELDS = ["Identifier", "Title", "Mathematical object", "Access mechanism", "Additional construction",
          "Established property", "Invariance", "Dependence", "Correspondence", "Obstruction",
          "Foundational significance", "Source and status", "Claim class", "Evidence type", "Review state"]

P = "PENDING"
ENTRIES = [
 ["ISR-001", "Ratio set and one-step relation",
  "Relation A_P on the positive integers", "single admissible step", "labels of the maps",
  "A_P and A_P' coincide iff P = P'", "labels may be renamed", "the generating ratios",
  "the all-branch graph is the undirected form for G_2", "different presentations of one order give different A_P",
  "finest level of identity", "Induced Structures, Thm 42.6(ii) (recorded)", "II", "recorded theorem", "source status"],
 ["ISR-002", "Reachability order and canonical interval",
  "strict dilation-invariant order on the positive integers", "non-empty histories", "none beyond composition",
  "the grammars generating one order are exactly those between Prim and Cl", "all grammars in the interval",
  "none within the class", "transitive reduction; restricted-domain criterion for composites",
  "a composite not legal from its denominator adds new pairs (x24)", "separates generators from generated architecture",
  "IAS-I T1, C1.1, C1.2", "II", "exact proof; finite check K03-K06", P],
 ["ISR-003", "Ancestry cores",
  "map rho and the divisibility order of cores", "ancestry sets W(y)", "lcm of least endpoints",
  "rho depends only on the reachability order", "re-presentation; transported by prime permutations",
  "determines inclusion of ancestry sets but not their sizes", "history-induced reduct of Induced Structures",
  "equal cores do not imply equal order ({2,3} and {2,3,3/2})", "a strictly coarser identity than reachability",
  "Induced Structures Thm 40.3, 40.8 (recorded); IAS-I T2", "II", "exact proof; finite check K07, K18", P],
 ["ISR-004", "Value monoid and atoms",
  "multiplicative monoid M(P) and its atoms", "products of ratios", "legality forgotten",
  "for G_k (k >= 2) the atoms are exactly the ratios r_N, which are also the primitive ratios",
  "M depends only on the order", "the form of the law: fails for k = 1",
  "least grammar of the order; unique history N^(k-1) -> (N+1)^k", "equal M does not imply equal order or cores",
  "on integer states, the nesting grammar is recoverable from its own order", "IAS-I T3, C3.1, C3.2", "II",
  "exact proof; finite check K01, K02, K17", P],
 ["ISR-005", "Labelled history system",
  "words, sources, mergers, swap graphs, complexes", "labelled histories", "cell structure or information functional",
  "carried isomorphically by prime permutations to a history system, which need not be an integral-image grammar", "arithmetic transport",
  "the presentation: counts change under re-presentation (72: 4 to 5)", "GIG pieces",
  "not a function of the reachability order", "geometry of histories belongs to the presentation",
  "GIG-I (recorded); IAS-I T2, T8", "I", "exact proof; finite check K07, K15", P],
 ["ISR-006", "Common refinement",
  "factorisations in M(G_k)", "pairs of factorisations of one value", "refinement matrix with entries in M",
  "refinement exists iff equal content", "any two histories with common source and endpoint",
  "atom theorem", "GIG pieces; different-content mergers",
  "r2^(k(k-1)) r3^(k^2) = r1^(k^2+2k-1)", "equality of values does not give equality of factor structure",
  "IAS-I T5, C5.1; Common Refinement (definitions)", "II", "exact proof; finite check K10, K11", P],
 ["ISR-007", "Critical exponent",
  "abscissa of the series over words of E^(-s)", "Dirichlet evaluation", "analytic variable and magnitude of states",
  "every composite (not already a generator) adjoined to G_2 strictly raises it; G_2 is the unique minimum in its reachability class",
  "none under re-presentation", "presentation and magnitudes",
  "analytic extension theory", "differs between {2,3} and {2,5}",
  "an analytic invariant that is not an invariant of the order", "IAS-I Lemma 4.1, T4, C4.1; ANS-I v001, ANS-II v001",
  "I", "conditional theorem (cited analytic results); floating-point check K08", P],
 ["ISR-008", "Arithmetic reconstructed from relations",
  "structures (Z>0; multiplication, X)", "first-order definability", "multiplication on states",
  "X = reachability, value relation, one-step or undirected one-step relation of G_k defines addition",
  "four choices of X", "multiplication on the states; k >= 2; grammar-dependent quantities also need the presentation",
  "Robinson 1949; Skolem arithmetic", "k = 1: only multiplication is obtained; open without multiplication",
  "generative and relational descriptions are interdefinable here", "IAS-I T7, C7.1-C7.4, T9", "II",
  "exact proof using a cited identity; finite check K12-K14, K16", P],
 ["ISR-009", "Reversible closure",
  "equivalence relation generated by the moves", "two-sided connectivity", "inverse moves",
  "for G_2 it relates all integers", "-", "-", "connectivity of the all-branch graph",
  "carries no information about the law", "symmetrising and closing can erase the architecture",
  "Intrinsic-Selected Hierarchy (recorded); IAS-I T6", "II", "exact proof; finite check K09", P],
 ["ISR-010", "Intrinsic and selected evolution",
  "selected orbits inside the admissible relation", "selector", "priority rule",
  "distinct selectors give distinct dynamics on one relation", "-", "the selector",
  "prime-priority and four-prime selectors", "selected dynamics is not determined by the relation",
  "separates architecture from a chosen mode of access", "Intrinsic-Selected Hierarchy v1.4; IA-001",
  "I", "recorded theorems", "source status"],
]


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    with open(os.path.join(root, "GENERAL_STRUCTURAL_REGISTER.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        w.writerows(ENTRIES)
    out = ["# General Structural Register", "", "UNNS Research Collective. Opened with IAS-I v001. "
           "One entry per structure, with the ten register fields and three control fields. "
           "T and C numbers refer to `PROOFS.md`.", "",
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
