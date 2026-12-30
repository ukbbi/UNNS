"""MICS-I version 011: curvature operator of a finite exponential family in multiprecision (mpmath), from the cumulants.
Convention of version 009.1: R_{ijkl}=-1/4 (g^{mn}T_{ikm}T_{jln}-g^{mn}T_{ilm}T_{jkn}); on orthonormal bivectors its eigenvalues are 1/4 for a simplex."""
import itertools
from fractions import Fraction as _Fr
from mpmath import mp, mpf, matrix, exp, eigsy, cholesky, inverse, log
def _m(x):
    return mpf(x.numerator)/x.denominator if isinstance(x,_Fr) else mpf(x)
def cumulants(W,wts,theta):
    r=len(W[0]); a=[sum(_m(t)*_m(x) for t,x in zip(theta,w))+log(_m(k)) for w,k in zip(W,wts)]
    m=max(a); p=[exp(x-m) for x in a]; s=sum(p); p=[x/s for x in p]
    mu=[sum(pi*_m(w[i]) for pi,w in zip(p,W)) for i in range(r)]
    X=[[_m(w[i])-mu[i] for i in range(r)] for w in W]
    g=matrix(r,r)
    for i in range(r):
        for j in range(r): g[i,j]=sum(pi*x[i]*x[j] for pi,x in zip(p,X))
    T=[[[sum(pi*x[i]*x[j]*x[k] for pi,x in zip(p,X)) for k in range(r)] for j in range(r)] for i in range(r)]
    return p,g,T
def curv_eigs(W,wts,theta):
    r=len(W[0]); p,g,T=cumulants(W,wts,theta); gi=inverse(g)
    def Rt(i,j,k,l):
        return -mpf(1)/4*(sum(gi[m,n]*T[i][k][m]*T[j][l][n] for m in range(r) for n in range(r))-sum(gi[m,n]*T[i][l][m]*T[j][k][n] for m in range(r) for n in range(r)))
    Lc=cholesky(g); E=inverse(Lc).T          # columns: orthonormal frame
    pairs=list(itertools.combinations(range(r),2))
    # R in the frame: contract four times
    R=[[[[Rt(i,j,k,l) for l in range(r)] for k in range(r)] for j in range(r)] for i in range(r)]
    def frame(idx):
        return [[E[i,a] for i in range(r)] for a in range(r)]
    Ef=[[E[i,a] for i in range(r)] for a in range(r)]   # Ef[a][i]
    def contract(a,b,c,d):
        s=mpf(0)
        for i in range(r):
            for j in range(r):
                for k in range(r):
                    for l in range(r):
                        s+=R[i][j][k][l]*Ef[a][i]*Ef[b][j]*Ef[c][k]*Ef[d][l]
        return s
    M=matrix(len(pairs),len(pairs))
    for u,(a,b) in enumerate(pairs):
        for v,(c,d) in enumerate(pairs): M[u,v]=contract(a,b,c,d)
    M=(M+M.T)/2
    E_,_=eigsy(M); return [E_[i] for i in range(len(pairs))], g
def excess(W,wts,theta):
    ev,g=curv_eigs(W,wts,theta); return max(abs(x-mpf(1)/4) for x in ev)
