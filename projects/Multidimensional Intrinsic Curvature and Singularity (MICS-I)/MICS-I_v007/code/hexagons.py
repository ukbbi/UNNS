import itertools, sys, math
sys.path.insert(0,'.')
from tail import Tail
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull(P):
    P=sorted(P)
    lo=[]
    for p in P:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(P):
        while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
G=[(x,y) for x in range(7) for y in range(7)]
seen=set(); res=[]
for S in itertools.combinations(G,6):
    if S[0]!=min(S): pass
    h=hull(list(S))
    if len(h)!=6: continue
    ar=[abs(cross(h[i],h[(i-1)%6],h[(i+1)%6])) for i in range(6)]
    if len(set(ar))!=1: continue
    # affine invariant: area of hull and ar
    key=(ar[0],abs(sum(h[i][0]*h[(i+1)%6][1]-h[(i+1)%6][0]*h[i][1] for i in range(6))))
    # tail only once per (invariant of all triangle areas multiset)
    inv=tuple(sorted(abs(cross(a,b,c)) for a,b,c in itertools.combinations(h,3)))
    if inv in seen: continue
    seen.add(inv)
    T=Tail([list(p) for p in h]); q,k=T.critical_pair_exact()
    res.append((h,ar[0],inv[-1],q,k))
print(len(res))
for h,a,m,q,k in res: print(h,"vertex-triangle area",a,"bounded" if q is None else (q,k))
