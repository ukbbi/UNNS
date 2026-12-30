"""MICS-I version 011: natural weighted composition.  A weighted support is a dict {point: weight}; concatenation of independent blocks convolves the
weighted supports (weights multiply, coincident endpoints merge by adding).  q_star() evaluates the exact exponent with the frozen circuit evaluator."""
import sys, itertools
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,'.')
import mics2_core as MC
def conv(A,B):
    R=Counter()
    for p,x in A.items():
        for q,y in B.items(): R[tuple(a+b for a,b in zip(p,q))]+=x*y
    return dict(R)
def power(A,m):
    R={tuple([0]*len(next(iter(A)))):1}
    for _ in range(m): R=conv(R,A)
    return R
def seg(v,c=1,dim=None):
    d=dim or len(v); return {tuple([0]*d):F(1),tuple(v):F(c)}
def three_segment(a,b,c=(1,1,1)):
    return conv(conv(seg((1,0),c[0]),seg((0,1),c[1])),seg((a,b),c[2]))
def q_star(A):
    """exact min V/rho over positive critical rays; None if bounded (no positive ray).  Also returns the list of positive rays with their ratios."""
    pts=sorted(A); C=MC.Config(pts,[F(A[p]) for p in pts]); best=None; pos=[]
    for u in C.rays():
        rho=C.rho(u)
        if rho is None or rho<=0: continue
        v=C.V(u)/rho; pos.append((u,rho,v))
        if best is None or v<best: best=v
    return best,pos
def Q(a,b):
    if a==1 or a==b+1: return None
    return (1+F(b,a-1))/2 if a<=b+1 else (1+F(a,b+1))/2
def Qformula(a,b):
    v=[x for x in (Q(a,b),Q(b,a)) if x is not None]
    return min(v) if v else None
