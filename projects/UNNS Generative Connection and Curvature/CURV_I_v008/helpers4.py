# CURV-I v004 verification: holonomy polynomials, ideals, quadratic moments, cohomology.
# Holonomies are composed from explicit sign sets (lost divisors); closed forms are only compared against.
import json, random, sys, time
from math import gcd
from functools import lru_cache
from collections import deque
sys.setrecursionlimit(10000)
random.seed(20261219)

@lru_cache(None)
def divisors(n):
    ds=[];i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i!=n//i: ds.append(n//i)
        i+=1
    return tuple(sorted(ds))
@lru_cache(None)
def factor(n):
    f={};p=2;m=n
    while p*p<=m:
        while m%p==0: f[p]=f.get(p,0)+1; m//=p
        p+=1 if p==2 else 2
    if m>1: f[m]=f.get(m,0)+1
    return tuple(sorted(f.items()))
def vp(n,p):
    e=0
    while n%p==0: n//=p; e+=1
    return e

# ---- sign configurations: finite sets of directions d (F2-vectors in the e_d basis)
def lost(x,y): return frozenset(d for d in divisors(x) if y%d)        # R(x,y): divisors of x not dividing y
def Q(s,t):                                                          # traversal s->t (either orientation) = Q_{u->v}, u smaller
    u,v=(s,t) if s<t else (t,s)
    return lost(u,v)
def hol(path):
    h=set()
    for s,t in zip(path,path[1:]): h^=Q(s,t)
    return frozenset(h)
def B(n): return frozenset(divisors(n))
def to_poly(v):                                                      # e_d-vector -> set of monomials [n] (triangular peel)
    v=set(v);poly=set()
    while v:
        d=max(v); poly^={d}; v^=set(divisors(d))
    return frozenset(poly)
def from_poly(P):
    v=set()
    for n in P: v^=set(divisors(n))
    return frozenset(v)
def padd(*Ps):
    r=set()
    for P in Ps: r^=P
    return frozenset(r)
def pmul(P,Q_):
    r=set()
    for a in P:
        for b in Q_: r^={a*b}
    return frozenset(r)
ONE=frozenset({1})
def mon(n): return frozenset({n})
def ppow2(P): return pmul(P,P)
def to_u(P):                                                         # [n] -> sum over j<=e (Lucas) prod u_p^j ; returns set of exponent tuples
    out=set()
    for n in P:
        terms=[()]
        for p,e in factor(n):
            js=[j for j in range(e+1) if j&e==j]
            terms=[t+((p,j),) if j else t for t in terms for j in js]
        for t in terms: out^={tuple(sorted(t))}
    return out
def udeg(m): return sum(j for _,j in m)
def mindeg(U): return min((udeg(m) for m in U),default=None)
def deg_part(U,d): return {m for m in U if udeg(m)==d}

