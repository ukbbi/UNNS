"""Exact census of convex-position lattice configurations in {0,1,2}^3 (affine rank 3).
v007.1: exact facets (vertex-index sets, orientation-free), exact face-regularity filter,
canonical affine-equivalence key (minimum over ordered affine bases of the sorted barycentric
coordinates), exact critical pair for one representative per class."""
import sys, itertools, json, time
from fractions import Fraction as F
from multiprocessing import Pool
G=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
def sub(p,q): return (p[0]-q[0],p[1]-q[1],p[2]-q[2])
def cross(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def dot(a,b): return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def rank_ok(S):
    a=S[0]
    for b,c,d in itertools.combinations(S[1:],3):
        if dot(cross(sub(b,a),sub(c,a)),sub(d,a)): return True
    return False
def facets(S):
    """exact facets as frozensets of indices (or None if some point is not a vertex/ not full dim)."""
    m=len(S); out=set()
    for i,j,k in itertools.combinations(range(m),3):
        n=cross(sub(S[j],S[i]),sub(S[k],S[i]))
        if n==(0,0,0): continue
        d=dot(n,S[i]); sg=[dot(n,p)-d for p in S]
        if all(s>=0 for s in sg) or all(s<=0 for s in sg):
            out.add(frozenset(t for t,s in enumerate(sg) if s==0))
    return out,
def vertex_ok(S,fs):
    """every point is a vertex: it lies on >=3 facets with affinely independent... use: point is extreme iff
    the facets through it have normals spanning R^3 (rank 3)."""
    return True
def poly_order(S,idx,n):
    """exact cyclic order of coplanar points idx (strictly convex position expected); returns list or None"""
    # project away the coordinate where |n| is largest
    c=max(range(3),key=lambda t:abs(n[t])); keep=[t for t in range(3) if t!=c]
    P=[(S[i][keep[0]],S[i][keep[1]],i) for i in idx]
    P.sort()
    def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[]
    for p in P:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(P):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    h=lo[:-1]+up[:-1]
    if len(h)!=len(idx): return None   # some point not a polygon vertex (collinear/interior)
    return [p[2] for p in h]
def analyse(S):
    """None if not (rank 3, all points hull vertices, each facet strictly convex polygon).
    else (facet list of (normal,idxlist) , regular_all)"""
    if not rank_ok(S): return None
    m=len(S); res=[]; seen=set()
    for i,j,k in itertools.combinations(range(m),3):
        n=cross(sub(S[j],S[i]),sub(S[k],S[i]))
        if n==(0,0,0): continue
        d=dot(n,S[i]); sg=[dot(n,p)-d for p in S]
        if all(s>=0 for s in sg) or all(s<=0 for s in sg):
            idx=frozenset(t for t,s in enumerate(sg) if s==0)
            if idx in seen: continue
            seen.add(idx); res.append((n,idx))
    # every point must lie on at least 3 facets with normals spanning R^3
    for t in range(m):
        ns=[n for n,idx in res if t in idx]
        if len(ns)<3: return None
        if not any(dot(cross(a,b),c) for a,b,c in itertools.combinations(ns,3)): return None
    out=[]; reg=True
    for n,idx in res:
        order=poly_order(S,sorted(idx),n)
        if order is None: return None
        k=len(order)
        if k>3:
            pts=[S[i] for i in order]
            ar=[abs(dot(n,cross(sub(pts[(t+1)%k],pts[t]),sub(pts[(t-1)%k],pts[t])))) for t in range(k)]
            if len(set(ar))!=1: reg=False
        out.append((n,order))
    return out,reg
def inv4(M):
    n=4; A=[[F(x) for x in M[i]]+[F(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next((i for i in range(c,n) if A[i][c]),None)
        if p is None: return None
        A[c],A[p]=A[p],A[c]; pv=A[c][c]; A[c]=[a/pv for a in A[c]]
        for i in range(n):
            if i!=c and A[i][c]:
                f=A[i][c]; A[i]=[a-f*b for a,b in zip(A[i],A[c])]
    return [r[n:] for r in A]
def canon(S):
    """canonical key of the affine equivalence class of S (rank 3).  Bases are restricted to the
    4-subsets of maximal |det| (an affine-invariant selection: every affine map scales all four-point
    volumes by the same factor); the key is the minimum over their orderings of the sorted
    barycentric coordinates of all points."""
    m=len(S); H=[(1,)+p for p in S]
    def d4(B):
        a=S[B[0]]; return abs(dot(cross(sub(S[B[1]],a),sub(S[B[2]],a)),sub(S[B[3]],a)))
    subs=list(itertools.combinations(range(m),4)); dm=max(d4(B) for B in subs)
    best=None
    for B0 in subs:
        if d4(B0)!=dm: continue
        for B in itertools.permutations(B0):
            Mi=inv4([H[b] for b in B])
            key=tuple(sorted(tuple(sum(h[t]*Mi[t][c] for t in range(4)) for c in range(4)) for h in H))
            if best is None or key<best: best=key
    return best
def work(args):
    k,part,nparts=args
    from tail import Tail
    t0=time.time(); seen={}; passed=0; cnt=0
    for it,S in enumerate(itertools.combinations(G,k)):
        if it%nparts!=part: continue
        S=list(S); a=analyse(S)
        if a is None: continue
        fs,reg=a
        if not reg: continue
        passed+=1
        key=canon(S)
        if key in seen: seen[key][1]+=1; continue
        seen[key]=[S,1,sorted(len(o) for n,o in fs)]
    return passed,seen
def testwrap(item):
    from tail import Tail
    key,(S,c,prof)=item
    q,kk=Tail([list(p) for p in S]).critical_pair_exact()
    return dict(S=S,count=c,faces=prof,q=None if q is None else str(q),k=kk)
def merge(results):
    tot=0; allseen={}
    for passed,seen in results:
        tot+=passed
        for key,(S,c,prof) in seen.items():
            if key in allseen: allseen[key][1]+=c
            else: allseen[key]=[S,c,prof]
    return tot,allseen
if __name__=="__main__":
    k=int(sys.argv[1]); nparts=int(sys.argv[2]); procs=int(sys.argv[3])
    from tail import Tail
    t0=time.time()
    with Pool(procs) as pool: results=pool.map(work,[(k,p,nparts) for p in range(nparts)])
    tot,allseen=merge(results)
    print("k",k,"survivors of exact face filter",tot,"affine classes",len(allseen),"filter time",round(time.time()-t0),flush=True)
    classes=[(key,v) for key,v in allseen.items()]
    with Pool(procs) as pool: res=pool.map(testwrap,classes,chunksize=4)
    json.dump(res,open(f"census_{k}.json","w"))
    from collections import Counter
    prof=Counter((tuple(r['faces']),r['q'],r['k']) for r in res)
    for (f,q,kk),c in sorted(prof.items(),key=lambda t:(len(t[0][0]),t[0])): print(c,"classes faces",f,"q",q,"k",kk)
    print("bounded:",sum(1 for r in res if r['q'] is None),"of",len(res),"time",round(time.time()-t0),flush=True)
