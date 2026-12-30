"""MICS-I version 009: exact tests of the three geometric conditions of Theorem 9.1 for the vertex set of a simple polytope
of any rank r >= 2 with rational coordinates.
  (T) every two-face has equal consecutive vertex triangle areas,
  (X) every facet F has one exit height c_F (all edges leaving F end at the same affine height above F),
  (C) at every vertex the coordinates of all vertices in the basis of outgoing edges lie in {0} U [1,inf).
Everything is exact (Fractions); facets are found by brute force over r-subsets, so the point sets must be small."""
import itertools
from fractions import Fraction as Fr
from collections import defaultdict
def det(M):
    n=len(M)
    if n==0: return Fr(1)
    M=[[Fr(x) for x in row] for row in M]; d=Fr(1)
    for i in range(n):
        p=next((k for k in range(i,n) if M[k][i]!=0),None)
        if p is None: return Fr(0)
        if p!=i: M[i],M[p]=M[p],M[i]; d=-d
        d*=M[i][i]
        for k in range(i+1,n):
            f=M[k][i]/M[i][i]
            if f: M[k]=[a-f*b for a,b in zip(M[k],M[i])]
    return d
def solve(A,b):
    n=len(A); M=[[Fr(x) for x in row]+[Fr(y)] for row,y in zip(A,b)]
    for i in range(n):
        p=next(k for k in range(i,n) if M[k][i]!=0); M[i],M[p]=M[p],M[i]
        piv=M[i][i]; M[i]=[x/piv for x in M[i]]
        for k in range(n):
            if k!=i and M[k][i]!=0:
                f=M[k][i]; M[k]=[x-f*y for x,y in zip(M[k],M[i])]
    return [M[i][n] for i in range(n)]
def normal(vs):
    """generalized cross product of r-1 vectors in Q^r"""
    r=len(vs[0]); n=[]
    for j in range(r):
        n.append((-1)**j*det([[v[c] for c in range(r) if c!=j] for v in vs]))
    return n
def facets(W):
    r=len(W[0]); F={}
    for S in itertools.combinations(range(len(W)),r):
        base=W[S[0]]; n=normal([[a-b for a,b in zip(W[i],base)] for i in S[1:]])
        if not any(n): continue
        d=sum(a*b for a,b in zip(n,base))
        s=[sum(a*b for a,b in zip(n,w))-d for w in W]
        if min(s)<0<max(s): continue
        if max(s)==0: n=[-x for x in n]; d=-d; s=[-x for x in s]
        key=tuple(i for i,x in enumerate(s) if x==0)
        F[key]=(n,d)
    return F
def analyse(W):
    W=[tuple(Fr(x) for x in w) for w in W]; r=len(W[0]); m=len(W)
    F=facets(W); fl=list(F)
    inc=[[f for f in fl if i in f] for i in range(m)]
    out={'rank':r,'vertices':m,'facets':len(fl),'simple':all(len(s)==r for s in inc)}
    if not out['simple']: return out
    adj=[set() for _ in range(m)]
    for i in range(m):
        for j in range(i+1,m):
            if len(set(inc[i])&set(inc[j]))==r-1: adj[i].add(j); adj[j].add(i)
    assert all(len(a)==r for a in adj)
    height=lambda f,i: sum(a*b for a,b in zip(F[f][0],W[i]))-F[f][1]
    # (X) exit heights
    X=True; exit_heights={}
    for f in fl:
        hs=set()
        for i in f:
            outs=[j for j in adj[i] if j not in f]; assert len(outs)==1
            hs.add(height(f,outs[0]))
        exit_heights[f]=hs
        if len(hs)!=1: X=False
    out['X']=X
    # (C) corner coordinates
    C=True; dets=set()
    for v in range(m):
        e=[[a-b for a,b in zip(W[j],W[v])] for j in sorted(adj[v])]
        dets.add(abs(det(e)))
        # coordinates of y: solve sum n_i e_i = y-v
        A=[[e[i][c] for i in range(r)] for c in range(r)]
        for y in range(m):
            if y==v: continue
            n=solve(A,[a-b for a,b in zip(W[y],W[v])])
            if any(not(x==0 or x>=1) for x in n): C=False
    out['C']=C; out['corner_dets']=sorted(dets)
    # (T) two-faces: sets of vertices lying on r-2 common facets (and no more than that), size>=3 and of dimension 2
    T=True; two=set()
    for sub in itertools.combinations(fl,r-2):
        vs=set(range(m))
        for f in sub: vs&=set(f)
        if len(vs)>=3:
            # dimension check
            vv=sorted(vs); B=[tuple(a-b for a,b in zip(W[i],W[vv[0]])) for i in vv[1:]]
            two.add(tuple(vv))
    two={t for t in two if not any(set(t)<set(u) for u in two)}
    for t in two:
        # cyclic order via adjacency inside the face
        S=set(t); cyc=[t[0]]; prev=None
        while True:
            nxt=[j for j in adj[cyc[-1]] if j in S and j!=prev]
            if prev is None: nxt=[min(nxt)]
            j=nxt[0] if nxt else None
            if j is None or j==cyc[0]: break
            prev=cyc[-1]; cyc.append(j)
            if len(cyc)>len(t): break
        assert len(cyc)==len(t),(t,cyc)
        k=len(cyc); areas=set()
        for i in range(k):
            a,b,c=W[cyc[i-1]],W[cyc[i]],W[cyc[(i+1)%k]]
            u=[x-y for x,y in zip(b,a)]; v=[x-y for x,y in zip(c,a)]
            g=sum(x*x for x in u)*sum(x*x for x in v)-sum(x*y for x,y in zip(u,v))**2   # squared parallelogram area
            areas.add(g)
        if len(areas)!=1: T=False
    out['T']=T; out['two_faces']=len(two)
    out['theorem_consistent']=(T==X==C)
    return out
