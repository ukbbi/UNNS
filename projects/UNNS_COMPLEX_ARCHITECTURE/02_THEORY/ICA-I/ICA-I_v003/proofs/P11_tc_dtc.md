# P11 — Transitive-closure logics (T43, T44)

$\mathrm{FO}{+}\mathrm{TC}$: first-order logic with $[\mathrm{tc}_{\bar u,\bar v}\,\psi(\bar u,\bar v)](\bar s,\bar t)$, the reflexive-transitive closure of a definable relation on tuples. $\mathrm{FO}{+}\mathrm{DTC}$: the same when $\psi$ is a partial function (deterministic).

## T43 — dyadic component membership (FO+TC)
**Statement.** $\mathrm{Comp}(x,y)\iff[\mathrm{tc}_{u,v}\,E_3(u,v)](x,y)\wedge[\mathrm{tc}_{u,v}\,E_3(u,v)](y,x)$, where $E_3(u,v)\iff u\to v\wedge\exists t(v\to t\wedge t\to u)$.

*Proof.* $E_3$ defines the edge set $T$ of $G_\triangle$ (P09). Mutual reachability in $(D,T)$ is the strong-component relation, which by T36 is "same odd core up to units". ∎

By E01 (P10), transitive closure is necessary: $\mathrm{Comp}$ is not first-order.

## T44 — uniform valuation comparison (FO+DTC)
**Statement.** $\mathrm{Cmp}(x,y)\iff v_\pi(x)\le v_\pi(y)$ is definable in $\mathrm{FO}{+}\mathrm{DTC}$.

*Formulas.* Let $H(a,b)\iff a=2b$ (T30, first-order, a partial function $a\mapsto b$ since $2b=a$ determines $b$). Define on pairs
$$\Theta(a_1,a_2;b_1,b_2)\iff H(a_1,b_1)\wedge H(a_2,b_2),$$
a partial function $(a_1,a_2)\mapsto(b_1,b_2)$. Let $\mathrm{Stop}(a_1,a_2)\iff\neg\exists b_1H(a_1,b_1)\vee\neg\exists b_2H(a_2,b_2)$ and
$$\mathrm{Fin}(x,y;x',y')\iff[\mathrm{dtc}\,\Theta](x,y;x',y')\wedge\mathrm{Stop}(x',y').$$
Let $\mathrm{cl}_0(a)\iff c(a)=3$, $\mathrm{cl}_1(a)\iff c(a)=5$, $\mathrm{cl}_2(a)\iff c(a)\ge8$ (T25; counting formulas), representing $v(a)=0$, $v(a)=1$, $v(a)\ge2$. Then
$$\mathrm{Cmp}(x,y)\iff\exists x'y'\bigl(\mathrm{Fin}(x,y;x',y')\wedge\mathrm{le}(x',y')\bigr),\quad\mathrm{le}(a,b)\iff\bigvee_{i\le j}\mathrm{cl}_i(a)\wedge\mathrm{cl}_j(b)\ \text{with }i\le j\text{ read as the order }0<1<2.$$

*Proof.* $2=-i\pi^2$, so halving lowers both valuations by 2. The descent applies $\Theta$ exactly $m=\lfloor\min(v(x),v(y))/2\rfloor$ times and stops at $(x',y')$ with valuations $(v(x)-2m,v(y)-2m)$, of which at least one is $\le1$ (halving requires $v\ge2$). Subtracting a common amount preserves the order, and with one value in $\{0,1\}$ the classes $0<1<2$ (meaning $\ge2$) decide it: if the other value is $\ge2$ it is larger; if both are in $\{0,1\}$ they are compared exactly. If $v(x)=v(y)$, both end with the same remainder, so equality is read correctly. DTC applies because $\Theta$ is a partial function. ∎

By T40 this cannot be done in plain FO; T44 places the definability exactly one step up, at the cost of quantifying over unboundedly long halving chains.

## Computed evidence
`src/verify.py` X09 evaluates the descent by graph lookups only (1,936 ordered pairs over four cores with valuations $0..10$) and compares with the true valuations.
