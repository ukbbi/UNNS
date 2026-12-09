# P07 — Exact form of the analytic estimates in T15, T16, and the precise statement of T13

UNNS Research Collective · ICA-I v002

The statements and proofs of T15 and T16 are those of ICA-I v001 (P04). This record replaces their decimal threshold checks by rational inequalities (checks W06, W07).

## T15 at $R=\lvert w\rvert\ge100$

From $\kappa^7\le16(R+1+\kappa)$ and $\kappa<R/30$:

1. $16(R+1+R/30)\le16.7R$, because $16\le R/6$ for $R\ge96$. So $\kappa^7\le16.7R\le\frac{3^7}{100}R$, since $1670<2187$. Hence $\kappa\le3s$ with $s=(R/100)^{1/7}\ge1$.
2. $K=2\kappa(R+1+\kappa)/(R-1)\le2\kappa\left(1+\frac{2+R/30}{R-1}\right)$. The bracket is decreasing in $R$, and at $R=100$ it is $1+\frac{2+10/3}{99}<1.054$. So $K\le6\cdot1.054\,s<6.4s$.
3. $2K(K+1)\le2(6.4s)(6.4s+1)\le2\cdot6.4\cdot7.4\,s^2=94.72\,s^2$, and $94.72\,s^2<100s^7=R$ because $s\ge1$.

No irrational threshold is evaluated.

## T16 at $R\ge300$

Write $u=R^{1/5}$, so $u\ge u_0=3.12$ ($u_0^5<300$), $X_0=R^{8/5}/2=u^8/2$.

1. *The set $X<X_0$ is excluded.* The inequality to exclude is $(R-1)^8>2R^{8/5}(X_0+2R)^4$. Its ratio is $8(1-1/R)^8/(1+4R^{-3/5})^4$, increasing in $R$; at $u_0$ it exceeds $4.7>1$.
2. $X_0\ge6(R+1)$: $u^3\ge12.04$ holds since $u_0^3>30$.
3. $X_0-3(R+1)\ge0.8\,X_0$: $6(R+1)/u^8\le6.02/u^3\le0.2$.
4. $2(R+1)^2/(X_0-3(R+1))+2\le5.04\,u^2+2$ as $5(301/300)^2<5.04$.
5. $\sqrt{X_0}=u^4/\sqrt2>5.04u^2+2$: equivalent to $u^4\ge7.13u^2+2.83$ (as $2\cdot5.04^2\le7.13^2$ and $8\le2.83^2$), true at $u_0$ and increasing beyond.

## T13, precise statement

*For every $k\ge2$ the reachability relation on the Gaussian architecture is the universal relation. Its automorphisms are all permutations of the domain. The parameter-free definable sets of states in the structure (domain, reachability) are $\emptyset$ and the domain; for tuples, the definable relations are those determined by equality patterns. The elementary graph is not definable from reachability.*

(ICA-I v001 wrote that no predicate other than $\emptyset$ and the domain survives; that is correct for unary predicates and was imprecise for relations on tuples.)

## T08(3)

Already stated in v001 in its repaired form: units are joined by histories of length at most $3$ ($1\to2\to-1$ in two steps, $i$ and $-i$ in three), and the construction ends at the exact target $w$ after the unit rotation. No change.
