"""Independent re-implementation (v008) of the exhaustive search for bounded integer hexagons with all labels <= N.
Input: pairs_N.txt from pairs.cpp (all pairs with content >= 2).  Exact integer arithmetic throughout."""
import sys, itertools, math, json
from math import gcd
from collections import defaultdict, Counter
N=int(sys.argv[1]); fn=sys.argv[2]
spf=list(range(N+3))
for p in range(2,int((N+2)**.5)+1):
    if spf[p]==p:
        for q in range(p*p,N+3,p):
            if spf[q]==q: spf[q]=p
def fac(m,sign):
    d={}
    while m>1:
        p=spf[m]; d[p]=d.get(p,0)+sign
        m//=p
    return d
def wvec(n):
    d={}
    m=n
    while m>1:
        p=spf[m]; d[p]=d.get(p,0)-1; m//=p
    m=n+1
    while m>1:
        p=spf[m]; d[p]=d.get(p,0)+2; m//=p
    return {p:e for p,e in d.items() if e}
W=[None]+[wvec(n) for n in range(1,N+1)]
def sub(u,v):
    d=dict(u)
    for p,e in v.items():
        d[p]=d.get(p,0)-e
    return {p:e for p,e in d.items() if e}
def add(u,v,c=1):
    d=dict(u)
    for p,e in v.items(): d[p]=d.get(p,0)+c*e
    return {p:e for p,e in d.items() if e}
def scal(u,c): return {p:e*c for p,e in u.items()}
def content(u):
    g=0
    for e in u.values(): g=gcd(g,abs(e))
    return g
def key(u): return tuple(sorted(u.items()))
def inverse_label(v):
    """integer n with w(n)=v exactly (global, no height bound) or None"""
    if any(e>0 and e%2 for e in v.values()): return None
    a=1;b=1
    for p,e in v.items():
        if e<0: a*=p**(-e)
        else: b*=p**(e//2)
    return a if b==a+1 else None
pairs=set()
for line in open(fn):
    x,y,l=line.split(); x=int(x);y=int(y)
    pairs.add((x,y))
print("pairs with content>=2:",len(pairs))
D=defaultdict(list)
for x,y in pairs:
    d=sub(W[y],W[x]); g=content(d); assert g>=2
    D[key(scal({p:e//g for p,e in d.items()},1))].append((g,x,y))
print("primitive direction classes:",len(D)," sizes:",Counter(len(v) for v in D.values()))
cands=0; found=[]; details=[]
for k,L in D.items():
    if len(L)<2: continue
    for (g,a,f),(h,b,e) in itertools.permutations(L,2):
        if not (g<h<2*g): continue
        c=gcd(g,h); P=g//c; Q=(h-g)//c
        cands+=1
        if len({a,f,b,e})<4: details.append((g,h,a,f,b,e,"overlap")); continue
        for (A,F,B,E) in ((a,f,b,e),(f,a,e,b)):
            Vv=sub(W[F],W[A]); assert all(x%P==0 for x in Vv.values())
            V={p:x//P for p,x in Vv.items()}
            d=sub(W[B],W[A])
            if any(x%Q for x in d.values()): details.append((g,h,A,F,B,E,"Q-divisibility")); continue
            U={p:x//Q for p,x in d.items()}
            # rank two: U,V independent
            ps=set(U)|set(V); indep=any(U.get(p,0)*V.get(q,0)!=U.get(q,0)*V.get(p,0) for p in ps for q in ps)
            if not indep: details.append((g,h,A,F,B,E,"rank")); continue
            assert add(add(W[A],U,Q),V,P+Q)==W[E]
            C=add(add(W[A],U,P+Q),V,P); Dd=add(add(W[A],U,P+Q),V,P+Q)
            nc,nd=inverse_label(C),inverse_label(Dd)
            details.append((g,h,A,F,B,E,"C=%s D=%s"%(nc,nd)))
            if nc and nd: found.append((A,B,nc,nd,E,F,P,Q))
print("candidate ordered pairs-of-pairs with g<h<2g:",cands)
for d in details: print(d)
print("bounded asymmetric integer hexagons found:",len(found),found)
# symmetric case: three disjoint even-content pairs with common vector sum
S=defaultdict(list)
for x,y in pairs:
    if content(sub(W[y],W[x]))%2==0: S[key(add(W[x],W[y]))].append((x,y))
big=[L for L in S.values() if len(L)>=2]
print("midpoint classes with >=2 pairs:",len(big),"max size",max(len(L) for L in S.values()))
three=[L for L in S.values() if len(L)>=3]
print("midpoint classes with >=3 pairs:",len(three))
sol=[]
for L in three:
    for I in itertools.combinations(L,3):
        if len({v for ab in I for v in ab})==6: sol.append(I)
print("centrally symmetric integer hexagon candidates:",len(sol))
json.dump(dict(N=N,pairs=len(pairs),candidates=cands,hexagons=found,symmetric=sol),open(f"hexsearch_{N}.json","w"))
