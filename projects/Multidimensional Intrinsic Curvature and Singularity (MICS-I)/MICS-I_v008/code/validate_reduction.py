"""MICS-I v008: validation of the pair-of-pairs reduction on synthetic point sets in Z^3.
Brute force over all 6-subsets (coplanar, convex position, six equal consecutive vertex triangles) versus the
reduction (content >=2, same primitive direction, g<h<2g, P=g/gcd, Q=(h-g)/gcd, both orientations)."""
import itertools, random, sys
from math import gcd
from fractions import Fraction
def sub(u,v): return tuple(a-b for a,b in zip(u,v))
def add(u,v,c=1): return tuple(a+c*b for a,b in zip(u,v))
def cross(u,v): return (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
def dot(u,v): return sum(a*b for a,b in zip(u,v))
def cont(u):
    g=0
    for a in u: g=gcd(g,abs(a))
    return g
def brute(S):
    out=set()
    for T in itertools.combinations(S,6):
        o=T[0]; n=None
        for i in range(1,6):
            for j in range(i+1,6):
                c=cross(sub(T[i],o),sub(T[j],o))
                if c!=(0,0,0): n=c;break
            if n: break
        if n is None: continue
        if any(dot(n,sub(p,o))!=0 for p in T): continue
        # project to plane: use drop coordinate of largest |n|
        k=max(range(3),key=lambda i:abs(n[i])); keep=[i for i in range(3) if i!=k]
        pts=[(p[keep[0]],p[keep[1]]) for p in T]
        # convex position & cyclic order via monotone chain
        P=sorted(pts)
        def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
        lo=[]
        for p in P:
            while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
            lo.append(p)
        up=[]
        for p in reversed(P):
            while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
            up.append(p)
        H=lo[:-1]+up[:-1]
        if len(H)!=6: continue
        ar=[abs(cr(H[i-1],H[i],H[(i+1)%6])) for i in range(6)]
        if len(set(ar))==1 and ar[0]>0:
            out.add(frozenset(T))
    return out
def reduction(S):
    Sset=set(S); out=set()
    pairs=[(a,b) for a in S for b in S if a!=b and cont(sub(b,a))>=2]
    from collections import defaultdict
    byd=defaultdict(list)
    for a,f in pairs:
        d=sub(f,a); g=cont(d); byd[tuple(x//g for x in d)].append((g,a,f))
    for k,L in byd.items():
        for (g,A,F),(h,B,E) in itertools.permutations(L,2):
            if not g<h<2*g: continue
            c=gcd(g,h); P=g//c; Q=(h-g)//c
            if len({A,F,B,E})<4: continue
            V=tuple(x//P for x in sub(F,A)); d=sub(B,A)
            if any(x%Q for x in d): continue
            U=tuple(x//Q for x in d)
            if add(add(A,U,Q),V,P+Q)!=E: continue
            if cont(cross(U,V))==0 and cross(U,V)==(0,0,0): continue
            C=add(add(A,U,P+Q),V,P); D=add(add(A,U,P+Q),V,P+Q)
            if C in Sset and D in Sset: out.add(frozenset([A,B,C,D,E,F]))
    return out
random.seed(int(sys.argv[1]))
tot_b=tot_r=0; bad=0
for trial in range(int(sys.argv[2])):
    S=set()
    for _ in range(random.randint(1,3)):
        P_,Q_=random.choice([(2,1),(3,1),(3,2),(4,1),(5,2),(5,3),(4,3),(1,1)])
        A=tuple(random.randint(0,3) for _ in range(3))
        U=tuple(random.randint(-1,1) for _ in range(3)); V=tuple(random.randint(-1,1) for _ in range(3))
        if cross(U,V)==(0,0,0): continue
        pts=[A,add(A,U,Q_),add(add(A,U,P_+Q_),V,P_),add(add(A,U,P_+Q_),V,P_+Q_),add(add(A,U,Q_),V,P_+Q_),add(A,V,P_)]
        S|=set(pts)
    while len(S)<26: S.add(tuple(random.randint(-3,6) for _ in range(3)))
    S=sorted(S)[:30] if len(S)>30 else sorted(S)
    b=brute(S); r=reduction(S)
    # brute includes t=1 (centrally symmetric) hexagons: compare after removing t=1 ones
    def is_sym(T):
        s=[sum(c) for c in zip(*T)]
        return any(all(tuple(s_i-6*0 for s_i in [0])) for _ in [0]) 
    b_asym=set()
    for T in b:
        L=sorted(T); cen=tuple(sum(p[i] for p in L) for i in range(3))  # 6*centroid
        sym=all(tuple(cen[i]-6*p[i] for i in range(3)) and any(all(cen[i]==3*(p[i]+q[i]) for i in range(3)) for q in L if q!=p) for p in L)
        if not sym: b_asym.add(T)
    tot_b+=len(b_asym); tot_r+=len(r)
    if b_asym!=r: bad+=1; print("MISMATCH trial",trial,len(b_asym),len(r),sorted(map(sorted,b_asym-r))[:2],sorted(map(sorted,r-b_asym))[:2]); 
print("brute asymmetric hexagons:",tot_b,"reduction:",tot_r,"mismatching trials:",bad)
sys.exit(1 if bad else 0)
