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
    return {p:e for p,e in d.items() if e}
W={l:wv(*l) for l in labs}
S=defaultdict(list)
for a,b in itertools.combinations(labs,2):
    d=dict(W[a])
    for p,e in W[b].items(): d[p]=d.get(p,0)+e
    S[tuple(sorted((p,e) for p,e in d.items() if e))].append((a,b))
pars=[]
for k,L in S.items():
    for (a,b),(c,d) in itertools.combinations(L,2):
        if len({a,b,c,d})==4: pars.append(frozenset([a,b,c,d]))
pars=set(pars)
print("labels",len(labs),"parallelograms",len(pars))
integer=[p for p in pars if all(l[1]==1 for l in p)]
print("with all labels integers (n=m/1):",len(integer))
big=defaultdict(int)
for p in pars:
    for l in p: big[l]+=1
print("max parallelograms through a label:",max(big.values()))
# centrally symmetric hexagons: three disjoint pairs with equal vector sum whose difference vectors satisfy d3 = +-d1 +- d2
def vsub(u,v):
    d=dict(u)
    for p,e in v.items(): d[p]=d.get(p,0)-e
    return {p:e for p,e in d.items() if e}
def vadd(u,v,c=1):
    d=dict(u)
    for p,e in v.items(): d[p]=d.get(p,0)+c*e
    return {p:e for p,e in d.items() if e}
cnt3=0; sym=[]
for k,L in S.items():
    if len(L)<3: continue
    cnt3+=1
    for T in itertools.combinations(L,3):
        if len({x for pr in T for x in pr})<6: continue
        dv=[vsub(W[b],W[a]) for a,b in T]
        for i in range(3):
            j,k2=[x for x in range(3) if x!=i]
            for s1 in (1,-1):
                for s2 in (1,-1):
                    t=vadd(vadd({},dv[j],s1),dv[k2],s2)
                    if t==dv[i]: sym.append(T)
print("sum classes with >=3 pairs:",cnt3,"centrally symmetric affine-regular hexagons:",len(set(sym)))
for T in list(set(sym))[:10]: print(T)
