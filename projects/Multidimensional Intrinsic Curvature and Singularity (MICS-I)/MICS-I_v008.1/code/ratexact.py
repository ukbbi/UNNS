"""MICS-I version 008.1: exact search for bounded hexagons among rational labels q=m/n>=1 (m<=M, gcd(m,n)=1).
All comparisons are exact: labels are ordered by exact fractions, rank is tested with exact minors, and a missing vertex is
recovered by the global inverse  R -> q = (R-2+sqrt(R(R-4)))/2  (R=r_q a rational >=4 with R(R-4) a rational square).
Both orientations of every pair of pairs are tested.  Usage: python3 ratexact.py M"""
import sys, itertools, math
from fractions import Fraction as Fr
from math import gcd, isqrt
from collections import defaultdict
from functools import lru_cache
@lru_cache(None)
def fac(n):
    a={}; p=2
    while p*p<=n:
        while n%p==0: a[p]=a.get(p,0)+1; n//=p
        p+=1 if p==2 else 2
    if n>1: a[n]=a.get(n,0)+1
    return a
def wvec(m,n):
    d={}
    for p,e in fac(m+n).items(): d[p]=d.get(p,0)+2*e
    for p,e in fac(m).items(): d[p]=d.get(p,0)-e
    for p,e in fac(n).items(): d[p]=d.get(p,0)-e
    return {p:e for p,e in d.items() if e}
def rv(d):
    num=den=1
    for p,e in d.items():
        if e>0: num*=p**e
        else: den*=p**(-e)
    return Fr(num,den)
def inverse(vec):
    """label q=m/n>=1 with w_q = vec, or None (exact)"""
    R=rv(vec); disc=R*(R-4)
    if R<4 or disc<0: return None
    u,v=isqrt(disc.numerator),isqrt(disc.denominator)
    if u*u!=disc.numerator or v*v!=disc.denominator: return None
    q=(R-2+Fr(u,v))/2
    if q<1 or (q+1)**2/q!=R: return None
    return q
def sub(a,b):
    d=dict(a)
    for p,e in b.items(): d[p]=d.get(p,0)-e
    return {p:e for p,e in d.items() if e}
def add(a,b,c=1):
    d=dict(a)
    for p,e in b.items(): d[p]=d.get(p,0)+c*e
    return {p:e for p,e in d.items() if e}
def scal(a,c): return {p:e*c for p,e in a.items()}
def content(v):
    g=0
    for e in v.values(): g=gcd(g,abs(e))
    return g
def rank2(U,V):
    ps=sorted(set(U)|set(V))
    return any(U.get(p,0)*V.get(q,0)-U.get(q,0)*V.get(p,0) for p,q in itertools.combinations(ps,2))
def key(d): return tuple(sorted(d.items()))
def run(M):
    labels=sorted({Fr(m,n) for m in range(1,M+1) for n in range(1,m+1) if gcd(m,n)==1})
    W={q:wvec(q.numerator,q.denominator) for q in labels}
    L=len(labels); assert len({key(w) for w in W.values()})==L
    primes=sorted({p for w in W.values() for p in w})
    # pairs of content >= 2: group by residues mod l for each prime l <= bound
    maxc=2*int(math.log2(2*M))+int(math.log2(M))+2
    pairs=set()
    for l in [x for x in range(2,maxc+1) if all(x%y for y in range(2,x))]:
        groups=defaultdict(list)
        for q in labels: groups[tuple(sorted((p,e%l) for p,e in W[q].items() if e%l))].append(q)
        for g in groups.values():
            for a,b in itertools.combinations(g,2): pairs.add((a,b))
    P={}
    for a,b in pairs:
        d=sub(W[b],W[a]); c=content(d); assert c>=2
        P[(a,b)]=(c,{p:e//c for p,e in d.items()})
    bydir=defaultdict(list)
    for (a,b),(c,D) in P.items(): bydir[key(D)].append((a,b,c))
    cand=0; disj=0; orient=0; asym=[]; glob=0
    for k,lst in bydir.items():
        for (a,f,g) in lst:
            for (b,e,h) in lst:
                if not g<h<2*g: continue
                cand+=1
                if len({a,f,b,e})<4: continue
                disj+=1
                cc=gcd(g,h); Pp=g//cc; Qq=(h-g)//cc
                for (A,F,B,E) in ((a,f,b,e),(f,a,e,b)):
                    wa,wf,wb,we=W[A],W[F],W[B],W[E]
                    Vv=sub(wf,wa); u=sub(wb,wa)
                    if any(x%Pp for x in Vv.values()) or any(x%Qq for x in u.values()): continue
                    V={p:x//Pp for p,x in Vv.items()}; U={p:x//Qq for p,x in u.items()}
                    if not rank2(U,V): continue
                    orient+=1
                    assert add(add(wa,U,Qq),V,Pp+Qq)==we
                    C=add(add(wa,U,Pp+Qq),V,Pp); D=add(add(wa,U,Pp+Qq),V,Pp+Qq)
                    qc,qd=inverse(C),inverse(D)
                    if qc is not None and qd is not None: asym.append((A,B,qc,qd,E,F))
    # centrally symmetric case (t=1): even-content pairs with a common vector sum; the third pair is M +- (u -+ v) with half-differences u,v
    sums=defaultdict(list)
    for (a,b),(c,D) in P.items():
        if c%2==0: sums[key(add(W[a],W[b]))].append((a,b))
    classes3=0; classes2=0; symh=[]
    for k,lst in sums.items():
        if len(lst)>=3: classes3+=1
        if len(lst)>=2: classes2+=1
        S=dict(k)
        for (a,b),(c_,d_) in itertools.combinations(lst,2):
            if len({a,b,c_,d_})<4: continue
            u={p:x//2 for p,x in sub(W[b],W[a]).items()}; v={p:x//2 for p,x in sub(W[d_],W[c_]).items()}
            if not rank2(u,v): continue
            for s1 in (1,-1):
                t=add(u,v,s1)           # third half-difference is u+v or u-v
                # centre = S/2, the two missing vertices are centre -+ t = (S -+ 2t)/2
                lo={p:(x-2*t.get(p,0)) for p,x in S.items()}; hi={p:(x+2*t.get(p,0)) for p,x in S.items()}
                for p in set(t)-set(S): lo[p]=-2*t[p]; hi[p]=2*t[p]
                if any(x%2 for x in lo.values()) or any(x%2 for x in hi.values()): continue
                ql=inverse({p:x//2 for p,x in lo.items() if x}); qh=inverse({p:x//2 for p,x in hi.items() if x})
                if ql is not None and qh is not None: symh.append((a,b,c_,d_,ql,qh))
    return dict(M=M,labels=L,power_pairs=len(P),candidates=cand,disjoint=disj,orientations=orient,asymmetric_hexagons=len(asym),
                sum_classes_ge2=classes2,sum_classes_ge3=classes3,symmetric_hexagons=len(symh),
                hexagons=[[str(x) for x in h] for h in asym],symmetric=[[str(x) for x in h] for h in symh])
if __name__=="__main__":
    import json
    print(json.dumps(run(int(sys.argv[1]))))
