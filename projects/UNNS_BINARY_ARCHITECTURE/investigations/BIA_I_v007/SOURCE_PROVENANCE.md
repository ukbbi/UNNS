# BIA-I v007 — Source provenance

Authorship: UNNS Research Collective. Reference repository ukbbi/UNNS at commit
1b732b25ad0e939e9e444a68e273368023f1b157 (read-only):
https://github.com/ukbbi/UNNS/tree/1b732b25ad0e939e9e444a68e273368023f1b157

Internal inputs (frozen):

- BIA_I_v005/results/ancestry_polynomials.csv: exact layers $`A_{k,\ell}, k \le 64`$. V1
  checks its SHA-256 against the v005 manifest.
- BIA_I_v006/results/spectrum_bounds.csv: v006 spectrum envelopes, compared in
  results/endpoint_spectrum.csv.
- BIA_I_v004/scripts/bia4_common.py: odd square roots (through the v005 and v006
  modules).
- v006 BIA-42 to BIA-45 and v005 BIA-34 $`(h_{\mathrm{BIA}} \le 1.547)`$.

Independent computation in this release:

- A pruned recursion counts histories of fixed length directly from the predecessor
  rule, without the odd-core polynomial code. It agrees with the v005 table at all
  near-maximal depths tested.

Classical tools:

- $`R`$. A. Rankin, The difference between consecutive prime numbers, $`J`$. London Math.
  Soc. 13 (1938) 242–247 (the exponential-weight counting trick used in BIA-52).
- Binary entropy bounds for binomial coefficients: $`C(n, m) \le 2^{n H_{2}(m/n)}`$; see
  $`T`$. $`M`$. Cover and $`J`$. A. Thomas, Elements of Information Theory, 2nd ed., Wiley 2006,
  Ch. 11.
- Fuss–Catalan numbers and ballot sequences: $`R`$. $`L`$. Graham, $`D`$. $`E`$. Knuth and
  $`O`$. Patashnik, Concrete Mathematics, 2nd ed., Addison-Wesley 1994, Section 7.5.
- $`T`$. $`M`$. Cover, Enumerative source encoding, IEEE Trans. Inform. Theory 19 (1973)
  73–77 (BIA-57).
- $`C`$. $`E`$. Shannon (1948), as in v006, for the conditional-entropy identities.

Arithmetic: exact integers and fractions. Logarithms and series are computed in
decimal at 40–50 digits with correctly rounded ln and exp, and series tails are
bounded by integrals. Literature priority of BIA-48 to BIA-57 has not been
investigated.
