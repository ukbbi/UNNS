"""Census of convex-position lattice configurations in {0,1,2}^3 (rank 3): face regularity filter then exact tail test."""
import sys, os, itertools, time, json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.spatial import ConvexHull
from fractions import Fraction as F
G=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
def det3(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def sub(p,q): return (p[0]-q[0],p[1]-q[1],p[2]-q[2])
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def faces(S):
    """return list of facets (tuples of indices) or None if not full-dim / not all vertices"""
    P=np.array(S,float)
    try: h=ConvexHull(P)
    except Exception: return None
    if len(set(h.vertices))!=len(S): return None
    fs={}
    for sm in h.simplices:
        a,b,c=[S[i] for i in sm]
        n=cross(sub(b,a),sub(c,a))
        g=0
        from math import gcd
        for t in n: g=gcd(g,abs(t))
        n=tuple(t//g for t in n); d=dot(n,a)
        # orient outward: centroid inside
        fs[(n,d)]=1
    out=[]
    for (n,d) in fs:
        idx=[i for i,p in enumerate(S) if dot(n,p)==d]
        out.append((n,d,idx))
    return out
def regular_polygon(S,n,idx):
    k=len(idx)
    if k==3: return True
    pts=[S[i] for i in idx]
    # no three collinear => ensured by convex position check later; order by angle
    c=[sum(p[i] for p in pts)/k for i in range(3)]
    # basis in plane
    e1=sub(pts[0],pts[1]); e2=cross(n,e1)
    import math
    ang=sorted(range(k),key=lambda i: math.atan2(dot(sub(pts[i],c),e2),dot(sub(pts[i],c),e1)))
    ar=[abs(dot(n,cross(sub(pts[ang[(j+1)%k]],pts[ang[j]]),sub(pts[ang[(j-1)%k]],pts[ang[j]])))) for j in range(k)]
    return len(set(ar))==1
def invariant(S):
    return tuple(sorted(abs(det3(sub(b,a),sub(c,a),sub(d,a))) for a,b,c,d in itertools.combinations(S,4)))
if __name__=="__main__":
    k=int(sys.argv[1]); part=int(sys.argv[2]); nparts=int(sys.argv[3])
    from tail import Tail
    seen={}; res=[]
    t0=time.time(); cnt=0; passed=0
    for it,S in enumerate(itertools.combinations(G,k)):
        if it%nparts!=part: continue
        fs=faces(list(S))
        if fs is None: continue
        S=list(S)
        # no 3 collinear within faces => points in strictly convex position of face? check
        ok=True
        for n,d,idx in fs:
            if not regular_polygon(S,n,idx): ok=False;break
        if not ok: continue
        cnt+=1
        inv=invariant(S)
        if inv in seen: continue
        seen[inv]=1
        deg=None
        T=Tail([list(p) for p in S]); q,kk=T.critical_pair_exact()
        sizes=sorted(len(idx) for n,d,idx in fs)
        res.append(dict(S=S,q=None if q is None else str(q),k=kk,faces=sizes))
        if q is None: print("BOUNDED",S,sizes,flush=True)
    print("k",k,"passed filter",cnt,"distinct tested",len(res),"time",round(time.time()-t0),flush=True)
    json.dump(res,open(f"poly_{k}_{part}.json","w"))
