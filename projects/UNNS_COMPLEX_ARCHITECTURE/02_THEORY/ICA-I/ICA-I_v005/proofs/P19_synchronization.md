# P19 — Synchronisation and multiplication (T60, T65, T66)

UNNS Research Collective. $\mathrm{Sync}(x,y,u,v)\iff E(x,y)\wedge E(u,v)\wedge y/x=v/u$. FO+TC is first-order logic with transitive closure on tuples. Inputs: T07 (every state reaches every state), unit and scalar structure of edges: **(S)** if $x\to y$ with label $N$ and $a\ne0$ then $ax\to ay$ with the same label.

*Proof of (S).* $N\mid x\Rightarrow N\mid ax$, and $ay=ax\,r_N$. ∎

## T60 — synchronisation and multiplication
**Statement.** (i) $\mathrm{Sync}(x,y,u,v)\iff E(x,y)\wedge E(u,v)\wedge\exists w\,(\mathrm{Mult}(y,u,w)\wedge\mathrm{Mult}(x,v,w))$, so Sync is first-order definable from Mult (with the same parameters). (ii) With the parameter $1$,
$$\mathrm{Mult}(a,b,c)\iff[\mathrm{tc}^*\,\mathrm{Sync}_{\mathrm{pair}}]\bigl((1,a),(b,c)\bigr),$$
where $\mathrm{Sync}_{\mathrm{pair}}((p,q),(p',q'))\iff\mathrm{Sync}(p,p',q,q')$ is a relation on pairs. Hence multiplication is FO+TC-definable with parameter $1$ iff Sync is, and then divisibility $x\mid y\iff\exists t\,\mathrm{Mult}(x,t,y)$ is too.

*Proof.* (i) $y/x=v/u\iff yu=xv$ in $\mathbb Q(i)$. (ii) Every pair reachable from $(1,a)$ satisfies $q=ap$: this holds at $(1,a)$ and $q'/q=p'/p$ preserves $q/p$. Conversely let $b$ be arbitrary. By T07 there is a history $1=x_0\to\cdots\to x_m=b$; by (S) $ax_j\to ax_{j+1}$ with the same ratios, so each step $(x_j,ax_j)\to(x_{j+1},ax_{j+1})$ is a $\mathrm{Sync}_{\mathrm{pair}}$ step, and $(b,ab)$ is reachable. So the reachable pairs are exactly $\{(b,ab)\}$. ∎

*Computed* (X06): for $a\in\{1,2,1+i,3,2+i,1+2i,i\}$ the closure from $(1,a)$ over states of norm $\le60{,}000$ reaches $(b,ab)$ for every $b$ of norm $\le20$ (and all four unit multiples), and no step ever left $q=ap$.

## T65 — synchronisation of the triangular edges is FO+TC-definable
Let $\mathrm{Sync}_\triangle$ be Sync restricted to $T\times T$.

**Statement.** (a) $\mathrm{Sync}_\triangle$ is definable in FO+TC without parameters. (b) Synchronisation of non-triangular edges is open (OP24).

*Proof of (a).* A triangular edge has one of the ratios $4,2,-\tfrac12,\tfrac{1\pm i}2$ (T57), and the classes are FO-definable: ratio 4: $y\in F_4(x)$ (T29); ratio 2: $y\in F_2(x)$ (T30); ratio $-\tfrac12$: $x\in F_{-2}(y)$ (T31); ratio in $\{\tfrac{1\pm i}2\}$: $F_2(y)\cap P(x)\ne\emptyset$ (T30, T32), which holds for no other triangular ratio since $2y\in\{(1\pm i)x\}$ would need the multiplier $\tfrac18,\tfrac14$ or $-1$ for the ratios $4,2,-\tfrac12$, and none of these is a multiplier. Edges of different classes have different ratios. Edges of the first three classes of the same class are synchronised. For the fourth class write $w=2y\in\{(1\pm i)x\}$ and let $\Pi(w)$ be the set of triangular successors $t$ of $w$ with $2t\in P(w)$. Then $\Pi(w)=\{x,\varepsilon ix\}$, where $\varepsilon=+1$ iff $y=\tfrac{1+i}2x$ (for $w=\pi x$: $\tfrac\pi2w=ix$, $\tfrac{\bar\pi}2w=x$; for $w=\bar\pi x$: $\tfrac\pi2w=x$, $\tfrac{\bar\pi}2w=-ix$). So $z(e)=\Pi(w)\setminus\{x\}$ is first-order definable and $(x,z(e))\in O$ is an orientation pair with sign $\varepsilon(e)$. Two edges $e,e'$ of this class are synchronised iff $\varepsilon(e)=\varepsilon(e')$ iff $\mathrm{Ori}((x,z),(u,z'))$ (v004, T53(a), parameter-free FO+TC). ∎

*Computed* (X09): all $10{,}816$ ordered pairs of the 104 triangular edges from states of norm $\le14$ are decided correctly; the sheet relation is T52 (v004).

**What remains (b).** For two non-triangular edges the ratio determines the label up to $\pm i$, hence $(k,\ell,d,c)$, the valuation shift and the vector $(v_p(y)-v_p(x))_p$. Equality of ratios implies all of these, so they are consequences of Sync, not a route to it: recognising from the graph that two unrelated edges change the odd prime content in the same way is the missing relational step. See OPEN_PROBLEMS.md.

## T66 — multiplication and divisibility (conditional)
**Statement.** If Sync is FO+TC-definable then Mult and divisibility are FO+TC-definable with the parameter $1$; if Mult is FO+TC-definable then so is Sync. Statuses: CONDITIONAL (no unconditional claim). Proof: T60. ∎

Addition is not covered: the reduction produces Mult, not $+$; addition requires a separate mechanism (T42, T49(c) show it is not first-order definable even with parameters).
