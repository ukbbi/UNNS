# P05 — Structural regimes

UNNS Research Collective · ICA-I v001 · WP07, WP08. States $\mathbb Z[i]^{\ne0}$, any $k\ge2$, labels restricted; $\pi=1+i$. The **odd part** of $z$ is $z$ with all factors $\pi$ removed, taken up to units.

The unrestricted label set (universal regime, one class, T07) is the reference.

## T19. Valuation descent — acyclic

*Fix a Gaussian prime $\rho$ and allow labels divisible by $\rho$. Reachability on non-empty histories is a strict partial order; a history from $z$ has length at most $v_\rho(z)/(k-1)$.*

Mechanism: $\rho \nmid N+1$, so $v_\rho(z\perp_k N) = v_\rho(z) - (k-1)v_\rho(N)$. ∎

## T20. Right half-plane — acyclic with unbounded histories

*Allow labels with $\mathrm{Re}\,N \ge 0$. Reachability is a strict partial order, and from every state there are arbitrarily long histories.*

Mechanism: $\lvert N+1\rvert \ge \lvert N\rvert$ and $\lvert N+1\rvert \ge \sqrt2$, so the multiplier has modulus at least $\lvert N+1\rvert \ge \sqrt2$. The label $1$ is always admissible. ∎

## T21. Dyadic grammar — recurrent and fragmented

*Allow the five labels $1, \pm i, -1\pm i$. The recurrence classes are $\lbrace c\,\varepsilon\,\pi^n : n \ge 0 \rbrace$, one for each odd $c$ up to units, and no history joins different classes.*

Proof. Every multiplier is a unit times a power of $\pi$, so the odd part is invariant. Put $E = -i$ (multiplier $-i\pi^k$) and $A = -1+i$ (multiplier $i\pi^{1-k}$). By T07, $E^{k-1}A^k$ gives $1 \rightsquigarrow i$, hence all units. $EA$ reaches an associate of $\pi$ from $1$, hence by scaling every $\varepsilon\pi^n$. From $\pi$, $E^{k-2}$ followed by $A^{k-1}$ reaches a unit. Scaling by $c$ completes the class. ∎

## T22. Two-power labels — hierarchical

*Allow all labels $N = \varepsilon\pi^m$ $(m\ge0)$, $N\ne-1$. The recurrence classes are again indexed by the odd part, and they are strictly ordered: the class of $c$ reaches the class of $c'$ exactly when $c'/c$ lies in the multiplicative monoid generated, up to units, by the odd parts of $(N+1)^k$.*

Proof. $N$ contributes no odd factor, so the odd part is multiplied by that of $(N+1)^k$: it can only grow in divisibility. The dyadic labels are included, so each class is strongly connected (T21), and within a class the $\pi$-exponent can be raised until any label of the set is admissible. The label $1+i$ multiplies the odd part by $(2+i)^k$, so the order is non-trivial. ∎

## Summary

| Labels | Regime | Responsible mechanism |
|---|---|---|
| all Gaussian | universal | unit history $1 \rightsquigarrow i$ and descent on the norm |
| $\rho \mid N$ | acyclic | strictly decreasing $\rho$-valuation |
| $\mathrm{Re}\,N\ge0$ | acyclic, unbounded | strictly increasing modulus |
| positive integers | acyclic, one copy of A per direction | phase preservation |
| five dyadic labels | recurrent, fragmented, unordered classes | conserved odd part |
| two-power labels | hierarchical | odd part non-decreasing in divisibility |
