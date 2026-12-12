# Corrections to frozen releases

v001 and v002 are frozen. The corrections below change wording and notation only.
No value, measure, count or proof step changes. The v001 correction recorded in
v002 CORRECTIONS.md stands.

## 1. BIA-I v002, BIA-14 — statement of the diameter

Frozen text: "The directed diameter of $`\bar{E}_{O}`$ restricted to nonzero states is exactly
2." The same wording appears in v002 README.md and RELEASE_NOTES.md (P6) and in the
project README ("joined in exactly two steps").

Corrected reading: every ordered pair of nonzero states is joined by a route of
at most two steps, through some nonzero $`z`$ with $`x \to z \to y`$. Some pairs need two
steps: $`(1, 1)`$ is not an edge in $`\mathbb{Z}_{2}`$ or $`\mathbb{Z}_{3}`$. Many pairs are joined in one step.
"Diameter 2" means exactly this. It does not mean that every pair needs two steps,
which is how "joined in exactly two steps" reads.

## 2. BIA-I v002, BIA-14 — final paragraph

Frozen text: "The equal-valuation band is the only obstruction to direct edges
between generic states. Every route passes through a state of strictly larger
valuation …"

Corrected reading: the equal-valuation band is not the only obstruction. Every
pair with $`v(y) - v(x)`$ odd and positive is a non-edge, and so is every pair with an
even positive gap whose unit condition fails. The exact criterion is v003 BIA-21:
$`y(y - 4x)`$ must be a square in $`K`$. The second sentence should read "The constructed
route passes through a state of strictly larger valuation …". Other two-step
routes need not.

## 3. BIA-I v002, BIA-15 — density

Frozen text: "The ICA-I elementary relation … is dense in $`\mathbb{Z}_{2}[i] \times \mathbb{Z}_{2}[i]."`$

Corrected reading: the parameter set (Z[i] $`\setminus \{0\}) \times (Z[i] \setminus \{0, -1\}`$) is dense in
$`\mathbb{Z}_{2}[i] \times \mathbb{Z}_{2}[i]`$. Since $`\Phi`$ is continuous and $`\mathbb{Z}_{2}[i]^{2}`$ is compact, the image of the
relation is dense in $`\bar{E}_{\mathbb{Z}_2[i]} = \Phi (\mathbb{Z}_{2}[i]^{2})`$. It is not dense in the ambient
pair space. The same reading applies to the analogous sentence in the v002
REGISTER setting paragraph.

## 4. BIA-I v002, results/residue_images_local_fields.csv — the $`e`$ column

For the rings $`\mathbb{Z}_{3}, \mathbb{Z}_{5}`$ and $`\mathbb{Z}_{7}`$ the column $`e`$ holds the ramification index over $`\mathbb{Q}_{p}`$
$`(= 1)`$. It does not hold $`v(2)`$, which is 0 for these rings. In v002 formulas
(BIA-13) and throughout v003, $`e`$ denotes $`v(2)`$. The v003 verifier reads these rows
with $`e = 0 (V1)`$. The dyadic rows are unaffected, because there the two meanings
coincide.

Source: UNNS Research Collective review of v002 (2026-12-11).
