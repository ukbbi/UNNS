# P16 — Quantifier rank of the fixed-valuation formulas (T56)

UNNS Research Collective. Notation: $M_4(x,y)$ and $M_2(x,y)$ denote the direct formulas of T29, T30 for $y=4x$, $y=2x$; $F_m$ below is the composed formula for $y=2^mx$ (so $F_1$ is the composed version of $M_2$ and its rank bound is not optimal). For $m\ge0$ let $F_m(x,y)$ define $y=2^mx$ ($F_0$ is $x=y$, $F_1$ is $M_2$ of T30).

## T56
**Statement.** There are formulas $F_m$ with $\mathrm{qr}(F_m)=21+\lceil\log_2m\rceil$ for $m\ge1$, and formulas $V_n(x)\iff v_{1+i}(x)=n$ with $\mathrm{qr}(V_n)\le23+\lceil\log_2(n+1)\rceil=O(\log(n+1))$. The sizes of these constructed formulas grow linearly in $m$, $n$ (a property of this construction, not a lower bound on formula size). The bound is loose by a constant: the needed $m$ is $\lfloor(n+1)/2\rfloor$.

*Proof.* *Base.* The formula for $4x$ (T29) is $n_x(y)=1\wedge c(y)=9$. Written without abbreviations: $n_x(y)=1$ is $\exists z\,\mathrm{Cyc}(x,y,z)\wedge\neg\exists z_1z_2(z_1\ne z_2\wedge\mathrm{Cyc}(x,y,z_1)\wedge\mathrm{Cyc}(x,y,z_2))$, rank 2; "$c(y)=9$" is "at least 9 distinct pairs $(a,b)$ with $y\to a\to b\to y$" and not "at least 10", rank $2\cdot10=20$. So $\mathrm{qr}(F_4)=20$. With $E_3(a,b)=\exists t(\dots)$ of rank 1, $F_2(x,y)=E_3(x,y)\wedge\exists w(F_4(x,w)\wedge E_3(y,w))$ has rank $1+20=21$.
*Composition.* $F_{m+n}(x,y)\iff\exists z(F_m(x,z)\wedge F_n(z,y))$ is valid because $y\mapsto2y$ is a function; variables are reused after scope closes, so $\mathrm{qr}(F_{m+n})=1+\max(\mathrm{qr}F_m,\mathrm{qr}F_n)$. Splitting $m$ into $\lfloor m/2\rfloor$ and $\lceil m/2\rceil$ gives $\mathrm{qr}(F_m)=21+\lceil\log_2m\rceil$; the left-nested chain gives $20+m$.
*Valuation classes.* $v(x)\ge2m\iff\exists y\,F_m(y,x)$ (rank $\mathrm{qr}F_m+1$); $v(x)\ge2m+1\iff\exists y(F_m(y,x)\wedge c(y)\ge5)$, with "$c(y)\ge5$" of rank 10; $V_n=\mathrm{GE}_n\wedge\neg\mathrm{GE}_{n+1}$. So $\mathrm{qr}(V_n)\le1+\max(21+\lceil\log_2\lceil(n+1)/2\rceil\rceil,10)\le23+\lceil\log_2(n+1)\rceil$.
*Size.* The balanced recursion has size $S(m)=2S(m/2)+O(1)=\Theta(m)$. ∎

The bound is an upper bound on the rank of these formulas. No lower bound is claimed: that $\mathrm{qr}(V_n)$ must grow at all with $n$ is open (T40 shows only that no single formula serves all $n$ in the form $\mathrm{Cmp}$). The constants 20, 21 are those of the explicit formulas of T29, T30, not optimal.

Computed (`src/formulas.py`, verify X11): the syntax trees reproduce $\mathrm{qr}(F_4)=20$, $\mathrm{qr}(F_2)=21$, $\mathrm{qr}(F_m)=21+\lceil\log_2m\rceil$ for $m\in\{1,2,3,4,5,8,13,16,32,64\}$, chain rank $20+m$, size growing linearly ($478$ at $m=1$, $30{,}718$ at $m=64$), $\mathrm{qr}(V_n)$ between 10 and 28 for $n\le100$; and $F_m$ composed from the graph lookups equals $x\mapsto2^mx$ for $m\le10$ on three base states. Semantic equivalence of the syntax trees with the lookup implementation of T29, T30 is by inspection of the definitions; a full model checker was not built.
