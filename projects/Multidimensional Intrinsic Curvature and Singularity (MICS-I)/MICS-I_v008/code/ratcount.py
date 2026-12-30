import itertools, json
from math import gcd
from collections import defaultdict
from sympy import factorint
out={}
for M in (10,20,30,40,50,60,70):
    fac=[None]+[factorint(i) for i in range(1,2*M+1)]
    labs=[(m,n) for m in range(1,M+1) for n in range(1,m+1) if gcd(m,n)==1]
    W={}
    for m,n in labs:
        d=defaultdict(int)
        for p,e in fac[m+n].items(): d[p]+=2*e
        for p,e in fac[m].items(): d[p]-=e
        for p,e in fac[n].items(): d[p]-=e
        W[(m,n)]=d
    S=defaultdict(set)
    for a,b in itertools.combinations(labs,2):
        d=dict(W[a])
        for p,e in W[b].items(): d[p]=d.get(p,0)+e
        S[tuple(sorted((p,e) for p,e in d.items() if e))].add((a,b))
    pars=set()
    for L in S.values():
        L=sorted(L)
        for (a,b),(c,d) in itertools.combinations(L,2):
            if len({a,b,c,d})==4: pars.add(frozenset([a,b,c,d]))
    out[M]=(len(labs),len(pars)); print(M,out[M],flush=True)
json.dump(out,open('ratcount.json','w'))
