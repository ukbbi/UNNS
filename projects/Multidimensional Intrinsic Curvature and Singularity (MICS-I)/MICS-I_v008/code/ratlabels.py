"""MICS-I v008: rational nesting labels q=m/n (gcd(m,n)=1, m>=n>=1): r_q=(q+1)^2/q=(m+n)^2/(mn).
Search for bounded asymmetric hexagons (pair-of-pairs reduction) and centrally symmetric ones among labels with m<=M."""
import sys, itertools
from math import gcd
from collections import defaultdict
from sympy import factorint
M=int(sys.argv[1])
fac=[None]+[factorint(i) for i in range(1,2*M+1)]
labs=[(m,n) for m in range(1,M+1) for n in range(1,m+1) if gcd(m,n)==1]
def wv(m,n):
    d=defaultdict(int)
    for p,e in fac[m+n].items(): d[p]+=2*e
    for p,e in fac[m].items(): d[p]-=e
    for p,e in fac[n].items(): d[p]-=e
    return tuple(sorted((p,e) for p,e in d.items() if e))
W={l:wv(*l) for l in labs}
byvec={v:l for l,v in W.items()}
assert len(byvec)==len(labs)
def D(v):  return dict(v)
def sub(u,v):
    d=dict(u)
    for p,e in v: d[p]=d.get(p,0)-e
    return {p:e for p,e in d.items() if e}
def addv(u,v,c): 
    d=dict(u)
    for p,e in v.items(): d[p]=d.get(p,0)+c*e
    return {p:e for p,e in d.items() if e}
def key(d): return tuple(sorted(d.items()))
def cont(d):
    g=0
    for e in d.values(): g=gcd(g,abs(e))
    return g
print("labels",len(labs))
byd=defaultdict(list); npairs=0
for a,b in itertools.permutations(labs,2):
    d=sub(W[b],W[a])
    # r_b > r_a only (orientation fixed by ratio>1)
    num=1.0
    from math import log
    s=sum(e*log(p) for p,e in d.items())
    if s<=0: continue
    g=cont(d)
    if g>=2:
        npairs+=1
        byd[key({p:e//g for p,e in d.items()})].append((g,a,b))
print("pairs with content>=2:",npairs)
found=[]; cands=0
for k,L in byd.items():
    for (g,A,F),(h,B,E) in itertools.permutations(L,2):
        if not g<h<2*g: continue
        cands+=1
        if len({A,F,B,E})<4: continue
        c=gcd(g,h);P=g//c;Q=(h-g)//c
        Vv=sub(W[F],W[A]); V={p:e//P for p,e in Vv.items()}
        d=sub(W[B],W[A])
        if any(e%Q for e in d.values()): continue
        U={p:e//Q for p,e in d.items()}
        if addv(addv(dict(W[A]),U,Q),V,P+Q)!=dict(W[E]): continue
        C=addv(addv(dict(W[A]),U,P+Q),V,P); Dd=addv(addv(dict(W[A]),U,P+Q),V,P+Q)
        if key(C) in byvec and key(Dd) in byvec:
            found.append((byvec[key(dict(W[A]))] if False else A,B,byvec[key(C)],byvec[key(Dd)],E,F,P,Q))
print("candidates",cands,"hexagons",len(found))
for f in found[:40]: print(f)
