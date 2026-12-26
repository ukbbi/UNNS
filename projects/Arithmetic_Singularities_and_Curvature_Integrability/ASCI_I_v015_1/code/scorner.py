import json, numpy as np, sys, math
from math import gcd
from scipy.special import gammaln
from corner import *
def T_all(Dp,alpha,Smax=1500,chunk=50):
    s=np.arange(Smax)
    out=np.empty(len(Dp))
    # tail integral_{Smax-1/2}^inf prod (s+d_j+alpha/2)^(alpha-1) ds on a log grid
    ug=np.linspace(np.log(Smax-0.5),np.log(1e12),600); sg=np.exp(ug); du=ug[1]-ug[0]
    wts=np.full(len(ug),du); wts[0]*=0.5; wts[-1]*=0.5
    for i0 in range(0,len(Dp),chunk):
        d=Dp[i0:i0+chunk]
        n=d[:,:,None]+s[None,None,:]
        lp=(gammaln(n+alpha)-gammaln(n+1.0)).sum(1)
        main=np.exp(lp).sum(1)
        lt=((alpha-1)*np.log(d[:,:,None]+alpha/2+sg[None,None,:])).sum(1)+ug[None,:]
        out[i0:i0+chunk]=main+(np.exp(lt)*wts[None,:]).sum(1)
    return out
def tail_coeff(V,alpha,nth=3000,nsig=500):
    """K with tail_{w_a>W} sum T_a ~ K W^{7alpha-4}, continuum model T_a ~ rho^{7a-6} Theta(theta)"""
    V=np.array(V,float)
    th=(np.arange(nth)+0.5)*2*np.pi/nth
    ux=np.cos(th); uy=np.sin(th)
    pr=ux[:,None]*V[None,:,0]+uy[:,None]*V[None,:,1]
    delta=pr-pr.min(1)[:,None]; om=pr.max(1)-pr.min(1)
    # Theta = int_0^inf prod (delta_j+sigma)^(alpha-1) dsigma ; substitution sigma=exp(u)
    u=np.linspace(-30,np.log(1e3*om.max()+1)+30,nsig); sg=np.exp(u); du=u[1]-u[0]
    Th=np.empty(nth)
    for i0 in range(0,nth,200):
        d=delta[i0:i0+200]
        lp=((alpha-1)*np.log(d[:,:,None]+sg[None,None,:])).sum(1)+u[None,:]
        Th[i0:i0+200]=np.exp(lp).sum(1)*du
    e=4-7*alpha
    return (Th*om**(e)).sum()*(2*np.pi/nth)/e
def Sc(V,a_tuple,alpha,W=400,Smax=3000,tail=True):
    V,_=reduce_basis(V); R,Dp,w=rows(V,W)
    T=T_all(Dp,alpha,Smax)
    U=T.sum()
    # parallel part: group by primitive direction
    from collections import defaultdict
    G=defaultdict(float)
    for (x,y),t in zip(R,T):
        g=gcd(abs(int(x)),abs(int(y))); px,py=int(x)//g,int(y)//g
        if (px,py)<(0,0): px,py=-px,-py
        G[(px,py)]+=t
    Spar=sum(v*v for v in G.values())
    K=tail_coeff(V,alpha) if tail else 0.0
    Ut=U+K*W**(7*alpha-4)
    return (Ut*Ut-Spar)/aut_order(a_tuple),U,Ut,Spar,len(R),K
if __name__=="__main__":
    cl=load(); alpha=float(sys.argv[1]); idx=int(sys.argv[2])
    c=cl[idx]
    for W in (50,100,200,400):
        S,U,Ut,Sp,n,K=Sc(c['V'],c['a'],alpha,W)
        print(W,n,"U=%.6e U+tail=%.6e Spar=%.6e S=%.6e K=%.4e"%(U,Ut,Sp,S,K),flush=True)
