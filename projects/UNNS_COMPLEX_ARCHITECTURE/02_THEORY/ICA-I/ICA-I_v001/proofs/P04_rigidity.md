# P04 — The automorphism group and structural identity

UNNS Research Collective · ICA-I v001 · WP05. Architecture D with $k=2$; $U = \lbrace 1,i,-1,-i\rbrace$, $\pi=1+i$.

Theorems T16, T17 and T18 rest on exact finite computations (checks V08–V10 of `src/verify.py`) together with the proofs below.

## T14. Unique common predecessor of $w$ and $iw$

*For every $w$, the only state with edges to both $w$ and $iw$ is $\pi w$.*

Proof. $\pi w \to w$ (label $-1-i$) and $\pi w \to iw$ (label $-1+i$). If $y \to w$ with label $N$ and $y \to iw$ with label $M$, then $(M+1)^2 N = i (N+1)^2 M$. Coprimality gives $M \mid N$ and $N \mid M$, so $M = \epsilon N$ and $(\epsilon N+1)^2 = i\epsilon (N+1)^2$. Thus $i\epsilon$ is a square of a unit, $\epsilon = \mp i$. For $\epsilon=-i$ the only admissible solution is $N=-1-i$; for $\epsilon=i$ there is no Gaussian solution. Hence $y = \pi w$. ∎

## T15. Common predecessor theorem

*For every non-unit $w \ne 0$, with $v_e = \bar e (w+e)^2$ $(e \in U)$: the only common predecessor of the four $v_e$ is $w$.*

$w$ is a common predecessor (label $\bar e w$ from $w$ gives $v_e$).

**Large range, $R = \lvert w \rvert \ge 100$.** Let $y \to v_e$ for all $e$. By T01 there are $d_e \ne 0,1$ with $d_e \mid w+e$ and, writing $w+e = k_e d_e$,

$$ y = \bar e\, k_e^2 (d_e - 1). \qquad (1) $$

*Divisibility.* $\gcd(w+e, w+f)$ divides $e-f$. So an odd prime divides at most one $w+e$; for $\pi$, if $e^{\ast}$ has the largest exponent, every other $w+f$ has $\pi$-exponent at most that of $f - e^{\ast}$, namely $1,1,2$. Since each $k_e^2$ divides $y$,

$$ \prod_e \lvert k_e\rvert^2 \le 16\, \lvert y\rvert. \qquad (2) $$

*Size.* From (1), $\lvert y\rvert = \lvert k_e\rvert^2\lvert d_e-1\rvert \le \lvert k_e\rvert (R+1) + \lvert k_e\rvert^2$. With $\kappa = \min_e \lvert k_e\rvert$, (2) gives $\kappa^7 \le 16(R+1+\kappa)$. This forces $\kappa < R/30$ and then $\kappa \le (16.7R)^{1/7}$, with $\lvert y \rvert \le \kappa(R+1+\kappa)$. Also $\lvert d_e - 1\rvert \ge \max(1, \lvert d_e\rvert - 1)$ gives $\lvert y\rvert \ge \lvert k_e\rvert(R-1) - \lvert k_e\rvert^2$ and $\lvert k_e\rvert^2 \le \lvert y\rvert$, hence

$$ \lvert k_e\rvert \le K := \frac{2\kappa(R+1+\kappa)}{R-1}. $$

At $R=100$, $\kappa \le 2.89$, $K \le 6.1$ and $2K(K+1) < R$; the ratio $2K(K+1)/R$ decreases with $R$.

*Conclusion.* Put $\kappa_e = \bar e k_e$. Then (1) reads $y = \kappa_e w - e\,\kappa_e(\kappa_e - 1)$, so

$$ (\kappa_e - \kappa_f)\, w = e\kappa_e(\kappa_e-1) - f\kappa_f(\kappa_f-1). $$

The right side has modulus at most $2K(K+1) < R$, so $\kappa_e = \kappa_f =: \kappa$. Then $(e-f)\kappa(\kappa-1)=0$, so $\kappa=1$ and $y=w$.

**Remaining range, $N(w) < 10^4$.** Checked exhaustively (V09), one representative per symmetry class: the configuration is $D_4$-equivariant. ∎

## T16. Common successor theorem

*For every non-unit $w\ne0$, with $y_e = e(w-e)$: the only common successor of the four $y_e$ is $w^2$.*

$w^2$ is a common successor ($y_e$ is the predecessor of $w^2$ given by $d = \bar e w$).

**Large range, $R \ge 300$.** Let $x$ be a common successor, $X = \lvert x\rvert$, $Y_e = \lvert y_e \rvert \in [R-1, R+1]$. There are $N_e$ with $y_e = \gamma_e N_e$ and $x = \gamma_e (N_e+1)^2$.

*Step 1.* $\lvert N+1\rvert^2/\lvert N\rvert \ge 1/2$ and $\ge \lvert N\rvert - 2$ for all admissible $N$. So $X \ge (R-1)/2$ and $\lvert\gamma_e\rvert \ge Y_e^2/(X + 2Y_e) \ge (R-1)^2/(X+2R-2)$. Each $\gamma_e$ divides $x$ and divides $y_e$; the same gcd analysis gives $\prod_e \lvert \gamma_e \rvert \le 4X$. Hence $\left((R-1)^2/(X+2R-2)\right)^4 \le 4X$. If $X < R^{8/5}/2$ the left side exceeds $2R^{8/5}$, which is impossible. So $X \ge R^{8/5}/2 \ge 6(R+1)$.

*Step 2.* Also $\lvert N+1\rvert^2/\lvert N\rvert \le \lvert N\rvert + 3$, so $\lvert N_e\rvert \ge X/Y_e - 3$ and

$$ \lvert\gamma_e\rvert \le \frac{(R+1)^2}{X - 3(R+1)}. $$

*Step 3.* $x\gamma_e = (y_e+\gamma_e)^2$ is a square. Write $x = g t^2$ with $g$ squarefree; then $\gamma_e = g s_e^2$ and, choosing the sign of $s_e$, $y_e + \gamma_e = g t s_e$. With $\sigma_e = \bar e s_e$,

$$ w = e + g\,\sigma_e (t - e\sigma_e), \qquad \gamma_e = g\, e^2 \sigma_e^2. $$

Subtracting two of these,

$$ g t (\sigma_e - \sigma_f) = g(e\sigma_e^2 - f\sigma_f^2) - (e-f). $$

If $\sigma_e \ne \sigma_f$ the left side has modulus at least $\lvert gt\rvert \ge \sqrt X$, while the right side is at most $\lvert\gamma_e\rvert+\lvert\gamma_f\rvert+2$. Since $\sqrt X > 2(R+1)^2/(X-3(R+1)) + 2$ for $X \ge R^{8/5}/2$ and $R \ge 300$, we get $\sigma_e=\sigma_f=:\sigma$. (The inequality holds at $R=300$ with $X = R^{8/5}/2$; the left side grows like $R^{4/5}$ and the right side like $R^{2/5}$, and it only improves as $R$ or $X$ increases.) Then $(e-f)(1-g\sigma^2)=0$, so $g\sigma^2=1$, $w = g\sigma t$ and $x = g t^2 = w^2$.

**Remaining range, $N(w) < 9\cdot 10^4$.** Checked exhaustively (V10); the configuration is equivariant under $D_4$ up to the automorphism $z \mapsto -z$. ∎

## T17. The automorphism group is dihedral

$$ \mathrm{Aut}\, G_2(\mathbb Z[i]^{\ne0}) \cong D_4. $$

Proof. Let $\varphi$ be an automorphism.

**Normalisation.** $\varphi$ preserves $U$ and the relation $y=-x$ on $U$ (T11). The permutations of $U$ commuting with negation are exactly the eight restrictions of $D_4$. Composing with an element of $D_4$, assume $\varphi$ fixes $U$ pointwise.

**Claim $P(w)$:** $\varphi$ fixes $\varepsilon w$ and $\varepsilon w^2$ for all $\varepsilon\in U$. Induction on $N(w)$.

- $N(w)=1$: all these states are units.
- $w$ even, $w=\pi\beta$: by $P(\beta)$ and T14, $\varepsilon\pi\beta = \varepsilon w$ is fixed; applying T14 twice to $\beta^2$, so is $\varepsilon \pi^2 \beta^2 = \varepsilon' w^2$ for all units.
- $N(w)=5$: a finite certificate of 64 forced vertices (`outputs/rigidity_base_certificate.json`, check V08). A vertex $z$ is forced when $z$ is the only candidate image: an automorphism preserves degrees and edges to fixed vertices, and by injectivity cannot send $z$ to another fixed vertex.
- $w$ odd, $N(w)\ge 9$: for each $e$, $w + e = \pi\beta_e$ with $N(\beta_e) < N(w)$. By $P(\beta_e)$ and T14 all associates of $w+e$ and of $(w+e)^2$ are fixed. Hence $\varphi$ fixes every $\varepsilon v_e$ and every $\varepsilon y_e$. By T15, scaled by the unit $\varepsilon$, $\varepsilon w$ is the only common predecessor of the $\varepsilon v_e$; so $\varphi(\varepsilon w) = \varepsilon w$. By T16, scaled likewise, $\varepsilon w^2$ is the only common successor of the $\varepsilon y_e$; so $\varphi(\varepsilon w^2)=\varepsilon w^2$. ∎

**Consequence.** Two Gaussian integers have the same structural identity if and only if they are associates or conjugate associates. Orbits have size 4 on the axes and diagonals and size 8 elsewhere.

## T18. Definability

1. *Every $D_4$ orbit of states, and of finite tuples of states, is first-order definable without parameters.*
2. *With the parameters $1, i$, every Gaussian integer is first-order definable.*
3. *Every $D_4$-invariant relation is definable by a countable disjunction of first-order formulas. This includes the norm classes $N(z)=n$, divisibility, association and coprimality.*
4. *With the parameter $1$, the graphs of multiplication and of addition on nonzero Gaussian integers are definable in $L_{\omega_1\omega}$.*

Proof. Let $B_n$ be the set of states reachable from a unit in at most $n$ steps. It is first-order definable (T11), finite (local finiteness), and $\bigcup_n B_n$ is everything (T07). Suppose tuples $\bar a, \bar b$ in $B_m$ satisfy the same first-order formulas. For each $n \ge m$ consider the finite structure $(B_n, \to, U, \bar a)$, with the units marked by a predicate. Since $U$ is first-order definable in the whole graph, one formula expresses the isomorphism type of this structure, so $(B_n,U,\bar a)\cong(B_n,U,\bar b)$. These isomorphisms preserve $U$, and a path of length at most $j$ from a unit lies in $B_j$; hence an isomorphism of level $n+1$ restricts to one of level $n$. By König's lemma there is a compatible family, that is, an automorphism taking $\bar a$ to $\bar b$. So within the finite definable set of tuples over $B_m$ different orbits have different types, and finitely many formulas isolate each orbit. This proves (1) with T17. (2) follows since only the identity fixes $1$ and $i$. (3) is the union of (1) over the orbits in the relation. (4): the stabiliser of $1$ is $\lbrace \mathrm{id}, \text{conjugation}\rbrace$, under which both graphs are invariant. ∎

Individual states remain undefinable without parameters, since $z \mapsto iz$ moves every one of them.
