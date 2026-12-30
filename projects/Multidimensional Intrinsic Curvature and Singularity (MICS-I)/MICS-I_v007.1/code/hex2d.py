"""Exact planar census: convex lattice hexagons in {0..n-1}^2 whose six consecutive vertex triangles have equal area,
up to affine equivalence (canonical key over maximal-area triangles), with exact central-symmetry test and exact (q,k)."""
import itertools, sys
from fractions import Fraction as F
from tail import Tail
n=int(sys.argv[1])
G=[(x,y) for x in range(n) for y in range(n)]
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull(P):
    P=sorted(P); lo=[]
    for p in P:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(P):
        while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
def canon(h):
    m=len(h); tri=lambda t:abs(cross(h[t[0]],h[t[1]],h[t[2]]))
    ts=list(itertools.combinations(range(m),3)); mx=max(map(tri,ts)); best=None
    for t in ts:
        if tri(t)!=mx: continue
        for B in itertools.permutations(t):
            o,a,b=h[B[0]],h[B[1]],h[B[2]]; D=cross(o,a,b)
            key=tuple(sorted((F(cross(o,p,b),D),F(cross(o,a,p),D)) for p in h))
            if best is None or key<best: best=key
    return best
seen={}
for S in itertools.combinations(G,6):
    if hull(list(S))!=None:
        h=hull(list(S))
        if len(h)!=6: continue
        ar=[abs(cross(h[i],h[(i-1)%6],h[(i+1)%6])) for i in range(6)]
        if len(set(ar))!=1: continue
        key=canon(h)
        if key not in seen: seen[key]=h
print("grid",n,"hexagons with equal consecutive triangles, affine classes:",len(seen))
for key,h in sorted(seen.items(),key=lambda t:max(max(p) for p in t[1])):
    s=tuple(sum(p[i] for p in h) for i in (0,1))   # 6*centroid
    sym=all((s[0]-6*p[0]+... if False else 1) for p in h)
    c2=(F(s[0],3),F(s[1],3))  # 2*centroid
    sym=all((int(c2[0]-p[0]) if c2[0]-p[0]==int(c2[0]-p[0]) else None, int(c2[1]-p[1]) if c2[1]-p[1]==int(c2[1]-p[1]) else None) in [(q[0],q[1]) for q in h] for p in h)
    q,k=Tail([list(p) for p in h]).critical_pair_exact()
    print(h,"symmetric" if sym else "not symmetric","bounded" if q is None else (str(q),k))
