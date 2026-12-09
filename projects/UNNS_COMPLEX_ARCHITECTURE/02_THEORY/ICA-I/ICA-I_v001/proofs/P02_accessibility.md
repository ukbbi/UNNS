# P02 — Universal accessibility, history bounds, recurrence

UNNS Research Collective · ICA-I v001 · WP03, WP08. Architecture D; $\pi = 1+i$, $N(z)=z\bar z$.

## T07. Universal accessibility for every exponent

*For every $k \ge 2$ and all $z, w \in \mathbb Z[i]^{\ne0}$: $z \rightsquigarrow w$.*

Proof.

**Units.** Apply from $1$ the label $-i$ $(k-1)$ times and then the label $-1+i$ $k$ times. The multipliers are

$$ \frac{(1-i)^k}{(-i)^{k-1}} = -i\,\pi^{k}, \qquad \frac{i^k}{(-1+i)^{k-1}} = i\,\pi^{1-k}. $$

The first label is a unit, always admissible. Before each application of $-1+i$ the $\pi$-exponent of the state is at least $k-1$. The final state is $(-i)^{k-1} i^{k} = i$. So $1 \rightsquigarrow i$ in $2k-1$ steps, and by T02 all units are mutually accessible, as are all associates of any state.

**Induction on $N(z)$.** Let $z$ be a non-unit and $a$ an associate with $\mathrm{Re}\,a \ge 1$. Then $N(a-1) < N(a)$ and $a \ne 1$, so $b = a-1$ is mutually accessible with $1$; by scaling, so is every power of $b$. Two exact nestings are

$$ b^{k-1} \perp_k b = a^k, \qquad a^{k-1} \perp_k (-a) = \pm\, b^{k}. $$

The first gives $1 \rightsquigarrow b^{k-1} \to a^k$. The second gives $a^{k-1} \rightsquigarrow 1$ (using associates), hence, scaling by $a$, $a^{k} \rightsquigarrow a$. Therefore $1 \rightsquigarrow a$. Scaling this by $a, a^2, \dots$ gives $a \rightsquigarrow a^2 \rightsquigarrow \dots \rightsquigarrow a^{k-1} \rightsquigarrow 1$. ∎

*Corollary.* The reachability quotient of architecture D has one element for every $k \ge 2$.

## T08. Linear history bounds ($k=2$)

*Let $z$ be nonzero.*
1. *Some unit is reachable from $z$ in at most $N(z)-1$ steps.*
2. *From $1$ some associate of $z$ is reachable in at most $3N(z)$ steps.*
3. *$z \rightsquigarrow w$ in at most $N(z) + 3N(w) + 3$ steps.*
4. *The history in (1) can be chosen with every intermediate norm at most $N(z)^{(\log_2 N(z) + 3)/2}$.*

Proof. By T02 a history from a factor $q$ to a unit, applied to $cq$, ends at an associate of $c$; so lengths add over prime factors.

**(1)** We show $D(z) \le N(z)-1$ for the constructed length $D$. Units need no step. For $q$ associated with $\pi$, the label $-1-i$ has multiplier $1/\pi$, so $D(q)=1=N(q)-1$. For an odd prime $\rho = x+yi$ choose the unit $e$ minimising $N(\rho+e)$. Then $N(\rho+e) = N(\rho)+1-2\max(\lvert x\rvert, \lvert y\rvert)$ and $\rho+e = \pi\beta$ with $N(\beta) < N(\rho)/2$. The label $\bar e \rho$ gives $\rho \to \bar e(\rho+e)^2$, a unit times $\pi^2 \beta^2$. Two steps remove $\pi^2$ and then each prime of $\beta$ is removed twice, so $D(\rho) = 3 + 2D(\beta) \le 2N(\beta)+1$ by induction. If $N(\rho)=5$ then $\beta$ is a unit and $D(\rho)=3$. If $N(\rho)\ge9$ then $\max(\lvert x\rvert,\lvert y\rvert)\ge2$, so $N(\beta) \le (N(\rho)-3)/2$ and $D(\rho) \le N(\rho)-2$. For products, $\sum (N(q)-1) \le \prod N(q) - 1$.

**(2)** $1 \to 2$ (label $i$) $\to$ associate of $\pi$ (label $-1+i$): two steps. For an odd prime $\rho$ put $b=\rho+e=\pi\beta$. Reach an associate of $b$ (lengths add over factors), apply the label $-\bar e\, b$, obtaining a unit multiple of $\rho^2$, then apply the descent of $\rho$ scaled by $\rho$. Writing $A(\cdot)$ for the length of this ascent, $A(\rho) \le A(\pi) + A(\beta) + 1 + D(\rho) \le 3 + N(\rho) + 3N(\beta) \le 3N(\rho)$ because $N(\beta) \le (N(\rho)-1)/2$ and $N(\rho) \ge 5$. For composite states $A$ adds over prime factors and $\sum 3N(q) \le 3\prod N(q)$.

**(3)** Units are joined by histories of length at most $3$: $1\to2\to-1$ has length $2$, the unit history of T07 reaches $i$ in $3$ steps, and its conjugate reaches $-i$ in $3$ steps. Concatenate (1), such a rotation, and (2); the total is at most $N(z)+3N(w)+3$.

**(4)** Write $L = \log_2 N(z)$; we show $\log_2 N(\text{state}) \le L(L+3)/2$ by induction on $N(z)$. Remove one prime at a time. For composite $z=cq$, while $q$ is being removed the states are $c$ times states of the descent of $q$, so with $s=\log_2 N(q) < L$ their $\log_2$ norm is at most $(L-s) + s(s+3)/2 \le L(L+3)/2$; after $q$ is gone the state is smaller than $z$ and induction applies. For $z$ associated with $\pi$ the claim is clear. For $z$ an odd prime, the first image has $\log_2$ norm at most $2L \le L(L+3)/2$, the two steps removing $\pi^2$ decrease it, and the primes of $\beta$ (each with $s \le L-1$) are then removed from states of exponent at most $2(L-1)$, giving at most $(2L-2-s) + s(s+3)/2 \le (L-1)(L+4)/2 \le L(L+3)/2$. ∎

**Lower bound.** Every multiplier has modulus at least $1/2$, so a history from $z$ to a unit has length at least $\tfrac12 \log_2 N(z)$.

The recursion obtained directly from the identities of T07 doubles the history at every unit descent of the argument; the factorisation route above replaces it by a bound linear in the norm.

## T09. Shortest recurrence is three ($k=2$)

*Architecture D has no closed history of length 1 or 2, and every state lies on a closed history of length 3.*

Proof. $1 \to 2 \to 1+i \to 1$, and scaling gives a 3-cycle through every $z$. A loop needs $(N+1)^2 = N$, with no Gaussian root. A 2-cycle needs $(N+1)^2(M+1)^2 = NM$. Put $a = (N+1)(M+1)$. Then $NM = a^2$ and $N+M = a - a^2 - 1$, so $N, M$ are roots of $t^2-(a-a^2-1)t+a^2$ and its discriminant

$$ y^2 = (a^2-3a+1)(a^2+a+1) = q^2 - 4a, \qquad q = a^2-a-1, $$

must be a Gaussian square. If $\lvert a\rvert \ge 6$ then $\lvert q\rvert > 4\lvert a\rvert$; one of $\lvert y-q\rvert, \lvert y+q\rvert$ is at least $\lvert q\rvert$, so the other is below $1$, forcing $y = \mp q$ and $a=0$, a contradiction. The finitely many $\lvert a\rvert < 6$ are checked exactly (`recurrence.two_cycle_certificate`): only $a=0$ gives a square, and it yields no admissible labels. ∎
