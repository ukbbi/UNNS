"""MICS-I version 011: the three-segment family Z=(1+c1 e^x)(1+c2 e^y)(1+c3 e^{ax+by}).
(1) algebraic identity for the curvature determinant;  (2) Gaussian curvature from the metric (Brioschi) against the closed formula |K|=ab ABC|uv-avw-buw|/(4D^2);
(3) the exponent minimisation over rays against Q(a,b);  (4) the integer block production over labels 1,3,5."""
import sys,itertools; sys.path.insert(0,'.')
from fractions import Fraction as F
import sympy as sp
import grammar as G, gen_check as GC, compose as K
def identity():
    A,B,C,u,v,w,a,b=sp.symbols('A B C u v w a b')
    M=sp.Matrix([[A+a**2*C,a*b*C,B+b**2*C],[A*u+a**3*C*w,a**2*b*C*w,a*b**2*C*w],[a**2*b*C*w,a*b**2*C*w,B*v+b**3*C*w]])
    return sp.simplify(M.det()-(-a*b)*A*B*C*(u*v-a*v*w-b*u*w))==0
def closed(a,b,x,y,c):
    import mpmath as mp
    et=[x+mp.log(c[0]),y+mp.log(c[1]),a*x+b*y+mp.log(c[2])]
    p=[mp.exp(e)/(1+mp.exp(e)) for e in et]; h=[q*(1-q) for q in p]; s=[1-2*q for q in p]
    A,B,C=h; u,v,w=s; D=A*B+b**2*A*C+a**2*B*C
    return a*b*A*B*C*(u*v-a*v*w-b*u*w)/(4*D**2)
def curvature_check(cases=((1,1),(2,3),(5,2),(3,3),(1,2)),pts=((0.7,-1.3),(-2.1,0.4),(1.9,-0.8))):
    """|K| from the closed formula against the curvature operator of the eight-point weighted support computed from the cumulants (curvmp)"""
    import mpmath as mp, curvmp as CM; mp.mp.dps=30; worst=0
    for (a,b) in cases:
        for c in ((1,1,1),(2,3,5)):
            A=K.three_segment(a,b,tuple(F(t) for t in c)); P=sorted(A); wt=[A[p] for p in P]
            for (x,y) in pts:
                ev,_=CM.curv_eigs(P,wt,[mp.mpf(x),mp.mpf(y)]); k1=ev[0]
                k2=closed(a,b,mp.mpf(x),mp.mpf(y),[mp.mpf(t) for t in c])
                worst=max(worst,abs(abs(k1)-abs(k2))/max(1,abs(k1)))
    return float(worst)
def sector_min(a,b,N=4000):
    """minimum of V/rho0 over rays x=1,y=-t (sector a-bt>0 and a-bt<0) and the sign-symmetric ones, over a fine rational grid plus break points"""
    best=None
    def val(levels,C0):
        S=sum(levels); M=max(levels)
        rho=S-2*M
        if rho<=0 or C0==0: return None
        l=sorted(levels); V=F(l[0]+l[1],2); return V/rho
    ts=set(F(i,N)*(max(a,b)+2) for i in range(1,N+1))
    cand=[F(a-1,b),F(a,b+1),F(a-1,b+1),F(a+1,b+1),F(a,b),F(1),F(a+1,b)]+([F(a,b-1)] if b>1 else [])
    for q in cand:
        if q>0: ts.add(q); ts.add(q*F(1001,1000)); ts.add(q*F(999,1000))
    for t in ts:
        e3=1 if a-b*t>0 else (-1 if a-b*t<0 else 0)
        if e3==0: continue
        C0=-1+(a-b)*e3
        r=val([F(1),t,abs(a-b*t)],C0)
        if r is not None and (best is None or r<best): best=r
    return best
def integer_production(a,b,L=(1,3,5)):
    L0,L1,L2=L; words=[]
    for o1 in (0,1):
        for o2 in (0,1):
            for o3 in (0,1):
                w=[L1 if o1 else L0,L2 if o2 else L0]+([L1]*a+[L2]*b if o3 else [L0]*(a+b))
                words.append(tuple(w))
    return words
def counts(words,L=(1,3,5)):
    from collections import Counter
    C=Counter()
    for wd in words: C[(wd.count(L[1]),wd.count(L[2]))]+=1
    return dict(C)
def production_check(a,b):
    ws=integer_production(a,b); C=counts(ws); A=K.three_segment(a,b)
    return {k:int(v) for k,v in C.items()}=={k:int(v) for k,v in A.items()}, G.affinely_independent([1,3,5]), len(ws[0])==a+b+2
if __name__=="__main__":
    print('identity',identity()); print('curvature deviation',curvature_check())
    for a in range(1,9):
        for b in range(1,9):
            m=sector_min(a,b); f=K.Qformula(a,b)
            if (m is None)!=(f is None) or (m is not None and (m<f or m>f*F(1001,1000)+F(1,1000))): print('DIFF',a,b,m,f)
    print('scan done')
