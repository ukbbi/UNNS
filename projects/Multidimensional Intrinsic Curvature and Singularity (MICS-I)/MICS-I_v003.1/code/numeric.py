"""Curvature from the definition in high precision (third cumulants), for any finite family."""
import itertools
from fractions import Fraction
from math import gcd
from mpmath import mp, mpf
from mics_core import law, moments, curvature_operator, opnorm

def Qnorm(W,kappa,theta):
    """operator norm of R - 1/4 in a g-orthonormal frame."""
    R,pairs,g=curvature_operator(W,law(W,kappa,theta))
    for i in range(R.rows): R[i,i]-=mpf(1)/4
    return opnorm(R)

def coordinates(W,kappa,theta):
    """metric g and the covariant tensor Q = R - (g^g)/4 on index pairs, in the coordinates theta."""
    r=len(W[0]); p=law(W,kappa,theta); g,T=moments(W,p); gi=g**-1
    pairs=list(itertools.combinations(range(r),2)); Q=mp.matrix(len(pairs),len(pairs))
    Rm=lambda a,b,c,d: -mp.fsum(gi[s,t]*(T[a,c,s]*T[b,d,t]-T[a,d,s]*T[b,c,t]) for s in range(r) for t in range(r))/4
    for I,(a,b) in enumerate(pairs):
        for J,(c,d) in enumerate(pairs):
            Q[I,J]=Rm(a,b,c,d)-(g[a,c]*g[b,d]-g[a,d]*g[b,c])/4
    return p,g,Q,pairs

def norm_in(g,Q,pairs):
    """operator norm of the pair-indexed form Q relative to the metric g."""
    G=mp.matrix(len(pairs),len(pairs))
    for I,(a,b) in enumerate(pairs):
        for J,(c,d) in enumerate(pairs): G[I,J]=g[a,c]*g[b,d]-g[a,d]*g[b,c]
    L=mp.cholesky(G); Li=L**-1; A=Li*Q*Li.T
    A=(A+A.T)/2
    return opnorm(A)

def primitive(u):
    den=1
    for x in u: den=den*x.denominator//gcd(den,x.denominator)
    v=[int(x*den) for x in u]; g=gcd(*[abs(x) for x in v])
    return [x//g for x in v]

def slope(W,kappa,u,z,t0=60,t1=72):
    """d log|R-1/4| / dt on the translated ray t u + z, u integral."""
    W=[[int(x) for x in w] for w in W]; k=[mpf(int(x.numerator))/int(x.denominator) for x in map(Fraction,kappa)]
    h=[sum(a*b for a,b in zip(w,u)) for w in W]
    old=mp.dps; mp.dps=int((max(h)-min(h))*t1*1.4)+80
    vals=[Qnorm(W,k,[t*u[i]+z[i] for i in range(len(u))]) for t in (t0,t1)]
    s=None if vals[0]<mpf(10)**(-mp.dps//2) else (mp.log(vals[1])-mp.log(vals[0]))/(t1-t0)
    s=None if s is None else float(s); mp.dps=old
    return s
