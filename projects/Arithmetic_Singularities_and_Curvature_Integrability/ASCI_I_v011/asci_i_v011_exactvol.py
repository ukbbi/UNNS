import sys, math, itertools, time
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from fractions import Fraction as F
import numpy as np
from asci_i_v010_lib import *
import cdd
def class_E(D):
    L=[l.split() for l in open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"logs",f"sol_{D}.txt")) if l.startswith("SOL")]
    c=canon([F(x) for x in L[0][2:]]); E,I=L_coordinates(edges_from_coeffs(c)); return c,E
def halfspaces(V):
    rows=[]   # b + A.z >=0 ; z=(a1,a2,t1,b1,b2,t2), B=1
    for (x,y) in V:
        rows.append([0,x,y,1,0,0,0]); rows.append([0,0,0,0,x,y,1]); rows.append([1,-x,-y,-1,-x,-y,-1])
    return rows
def solve_exact(A,b):
    n=len(A); M=[[F(x) for x in A[i]]+[F(b[i])] for i in range(n)]
    for c in range(n):
        p=None
        for i in range(c,n):
            if M[i][c]!=0: p=i;break
        if p is None: return None
        M[c],M[p]=M[p],M[c]
        pv=M[c][c]; M[c]=[x/pv for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]!=0:
                f=M[i][c]; M[i]=[M[i][k]-f*M[c][k] for k in range(n+1)]
    return [M[i][n] for i in range(n)]
def vertices_exact(rows):
    mat=cdd.matrix_from_array([[float(x) for x in r] for r in rows],rep_type=cdd.RepType.INEQUALITY); poly=cdd.polyhedron_from_matrix(mat)
    g=cdd.copy_generators(poly); out=[]
    for r in g.array:
        if r[0]!=1: continue
        xf=[float(x) for x in r[1:]]
        tight=[i for i in range(len(rows)) if abs(rows[i][0]+sum(rows[i][1+j]*xf[j] for j in range(6)))<1e-7]
        sol=None
        # choose 6 independent tight rows
        for comb in itertools.combinations(tight,6):
            A=[rows[i][1:] for i in comb]; b=[-rows[i][0] for i in comb]
            sol=solve_exact(A,b)
            if sol is not None: break
        assert sol is not None
        assert all(rows[i][0]+sum(rows[i][1+j]*sol[j] for j in range(6))>=0 for i in range(len(rows)))
        out.append(sol)
    return out
def rank_aff(pts):
    if len(pts)<=1: return 0
    base=pts[0]; M=[[p[i]-base[i] for i in range(len(base))] for p in pts[1:]]
    r=0; M=[row[:] for row in M]; ncol=len(M[0])
    for c in range(ncol):
        piv=None
        for i in range(r,len(M)):
            if M[i][c]!=0: piv=i;break
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]
        for i in range(r+1,len(M)):
            f=M[i][c]/M[r][c]
            if f!=0: M[i]=[M[i][k]-f*M[r][k] for k in range(ncol)]
        r+=1
    return r
def det_exact(M):
    n=len(M); M=[r[:] for r in M]; d=F(1)
    for c in range(n):
        p=None
        for i in range(c,n):
            if M[i][c]!=0: p=i;break
        if p is None: return F(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            f=M[i][c]/M[c][c]
            if f!=0: M[i]=[M[i][k]-f*M[c][k] for k in range(n)]
    return d
def volume(rows):
    X=vertices_exact(rows); n=len(X); 
    # incidence: halfspace i tight at vertex k
    tight=[frozenset(k for k in range(n) if rows[i][0]+sum(rows[i][1+j]*X[k][j] for j in range(6))==0) for i in range(len(rows))]
    facets=set(t for t in tight if len(t)>=6 and rank_aff([X[k] for k in t])==5)
    allf=list(facets)
    cache={}
    def dim(S): return rank_aff([X[k] for k in sorted(S)])
    def subfacets(S,d):
        # facets of face S (dim d): maximal intersections with the facets of P that have dim d-1
        cands=set()
        for f in allf:
            T=S&f
            if T!=S and len(T)>=d and dim(T)==d-1: cands.add(T)
        return [T for T in cands if not any(T<U for U in cands)]
    def tri(S,d):
        key=S
        if key in cache: return cache[key]
        if d==0: res=[tuple(S)]
        else:
            v=min(S); res=[]
            for T in subfacets(S,d):
                if v in T: continue
                for s in tri(T,d-1): res.append((v,)+s)
        cache[key]=res; return res
    c=[sum(X[k][j] for k in range(n))/n for j in range(6)]
    vol=F(0); cnt=0
    for f in facets:
        for s in tri(f,5):
            M=[[X[k][j]-c[j] for j in range(6)] for k in s]; vol+=abs(det_exact(M)); cnt+=1
    return vol/720, n, len(facets), cnt
if __name__=="__main__":
    tot=F(0)
    for D in [int(x) for x in sys.argv[1:]]:
        c,E=class_E(D); V=vertices(E); t0=time.time(); vol,n,nf,cnt=volume(halfspaces(V)); tot+=vol
        # float cross-check
        print(D,"vol_exact=",vol,"=",float(vol),"vertices",n,"facets",nf,"simplices",cnt,round(time.time()-t0,1),flush=True)
    print("sum",float(tot))
