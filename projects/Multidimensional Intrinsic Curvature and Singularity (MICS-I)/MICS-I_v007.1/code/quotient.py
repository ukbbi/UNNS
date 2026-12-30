"""Rank-three alphabets with labels <= N containing a given integer parallelogram (exact quotient-line grouping)."""
import sys, json
from fractions import Fraction as F
from math import gcd
from collections import defaultdict
def spf_sieve(M):
    spf=list(range(M+1))
    for i in range(2,int(M**0.5)+1):
        if spf[i]==i:
            for j in range(i*i,M+1,i):
                if spf[j]==j: spf[j]=i
    return spf
def fac(n,spf):
    f={}
    while n>1:
        p=spf[n]; f[p]=f.get(p,0)+1; n//=p
    return f
def wvec(n,spf):
    w={}
    for p,e in fac(n+1,spf).items(): w[p]=w.get(p,0)+2*e
    for p,e in fac(n,spf).items(): w[p]=w.get(p,0)-e
    return {p:c for p,c in w.items() if c}
def sub(a,b):
    d=dict(a)
    for p,c in b.items():
        d[p]=d.get(p,0)-c
        if d[p]==0: del d[p]
    return d
def quotient_groups(P,N,spf):
    a,b,c,d=P
    W={n:wvec(n,spf) for n in range(1,N+1)}
    o=P[0]
    # choose two independent plane differences among the base
    diffs=[sub(W[x],W[o]) for x in P[1:]]
    e=diffs[0]; f=None
    for g in diffs[1:]:
        # independent?
        ps=sorted(set(e)|set(g))
        found=False
        for i in range(len(ps)):
            for j in range(i+1,len(ps)):
                if e.get(ps[i],0)*g.get(ps[j],0)-e.get(ps[j],0)*g.get(ps[i],0)!=0:
                    found=True; piv=(ps[i],ps[j]); break
            if found: break
        if found: f=g; break
    assert f is not None
    p1,p2=piv
    det=e.get(p1,0)*f.get(p2,0)-e.get(p2,0)*f.get(p1,0)
    groups=defaultdict(list); plane=[]
    for n in range(1,N+1):
        v=sub(W[n],W[o])
        # solve alpha e + beta f matches v on pivots
        v1,v2=v.get(p1,0),v.get(p2,0)
        al=F(v1*f.get(p2,0)-v2*f.get(p1,0),det); be=F(e.get(p1,0)*v2-e.get(p2,0)*v1,det)
        q={}
        for p in set(v)|set(e)|set(f):
            val=v.get(p,0)-al*e.get(p,0)-be*f.get(p,0)
            if val: q[p]=val
        if not q: plane.append(n); continue
        den=1
        for val in q.values(): den=den*val.denominator//gcd(den,val.denominator)
        iv={p:int(val*den) for p,val in q.items()}
        g=0
        for val in iv.values(): g=gcd(g,abs(val))
        iv={p:val//g for p,val in iv.items()}
        first=min(iv); s=1 if iv[first]>0 else -1
        groups[tuple(sorted((p,s*val) for p,val in iv.items()))].append(n)
    return plane,groups
if __name__=="__main__":
    N=int(sys.argv[1]); P=tuple(int(t) for t in sys.argv[2].split(','))
    spf=spf_sieve(N+1)
    plane,groups=quotient_groups(P,N,spf)
    from collections import Counter
    c=Counter(len(v) for v in groups.values())
    print(P,"plane labels",plane,"groups",len(groups),"sizes",dict(c))
    for key,v in groups.items():
        if len(v)>=2: print("  group>=2:",v)
