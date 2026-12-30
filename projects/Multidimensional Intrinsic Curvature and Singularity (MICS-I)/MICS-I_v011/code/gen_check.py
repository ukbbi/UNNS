"""MICS-I version 010: generation of geometry by block grammars of integer nesting labels, with exact checks.
Families: simplex, prism, hypercube, truncated simplex, products of simplices; singular grammars: pyramids.  The geometric test of Theorem 9.1
((T),(X),(C), exact in Q) is applied to the endpoint configuration; facets are proposed by a floating hull and verified exactly."""
import sys, itertools, json, time, math
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import numpy as np, sympy as sp
from scipy.spatial import ConvexHull
import grammar as G, simplereg as SR
def facets_fast(W):
    W=[tuple(Fr(x) for x in w) for w in W]; r=len(W[0]); A=np.array([[float(x) for x in w] for w in W])
    H=ConvexHull(A); groups={}
    for eq in H.equations:
        key=tuple(np.round(eq/np.abs(eq[:-1]).max(),7)); groups[key]=eq
    F={}
    for eq in groups.values():
        zero=[i for i in range(len(W)) if abs(A[i]@eq[:-1]+eq[-1])<1e-7*max(1,np.abs(A[i]).max())]
        # exact: normal from r affinely independent points of the zero set
        pts=[W[i] for i in zero]; M=sp.Matrix([[a-b for a,b in zip(p,pts[0])] for p in pts[1:]])
        ns=M.nullspace(); assert len(ns)==1
        n=[Fr(int(x.p),int(x.q)) for x in ns[0]]; d=sum(a*b for a,b in zip(n,pts[0]))
        s=[sum(a*b for a,b in zip(n,w))-d for w in W]
        assert not (min(s)<0<max(s)), "not a facet"
        if max(s)==0: n=[-x for x in n]; d=-d; s=[-x for x in s]
        F[tuple(i for i,x in enumerate(s) if x==0)]=(n,d)
    return F
SR.facets=facets_fast
def affine_coords(words,letters):
    """multiplicity coordinates of the endpoints (drop the coordinate of the first letter), distinct points"""
    idx={n:i for i,n in enumerate(letters)}; pts=set()
    for wd in words:
        c=[0]*len(letters)
        for n in wd: c[idx[n]]+=1
        pts.add(tuple(c[1:]))
    return sorted(pts)
def sum_vectors(words,letters):
    ps=G.primes_of(letters); return G.endpoints(words,ps)
def report(name,words,letters,B,exact_curv=False,weights=None):
    t=time.time(); P=affine_coords(words,letters); Ev=sum_vectors(words,letters)
    assert len(P)==len(Ev)                                  # the exponent vectors and the multiplicity coordinates are in bijection
    r=G.rank_affine(P); assert r==G.rank_affine(Ev)                 # affine rank of the endpoints equals that of the exponent vectors
    ambient=len(P[0])                                              # ambient dimension (letters minus one); r<=ambient, equality is checked separately by the caller
    o=SR.analyse(P)
    row=dict(name=name,block=B,words=len(words),endpoints=len(P),rank=r,ambient=ambient,simple=o['simple'],regular=bool(o.get('T') and o.get('X') and o.get('C')) if o['simple'] else False)
    if exact_curv:
        import mics2_core as M
        C=M.Config(P,weights); mx=None; q=None
        for u in C.rays():
            rho=C.rho(u)
            if rho is None: continue
            if mx is None or rho>mx: mx=rho
            if rho>0:
                v=C.V(u)/rho; q=v if q is None or v<q else q
        row.update(max_rho=str(mx),q_star=None if q is None else str(q))
    row['seconds']=round(time.time()-t,1); print(json.dumps(row),flush=True); return row
def fresh_letters(r): return G.independent_labels(r)
def simplex_words(r): L=fresh_letters(r); return [(n,) for n in L],L,1
def product_words_dims(dims):
    r=sum(dims); L=fresh_letters(r); S=[]; pos=1
    for d in dims: S.append([L[0]]+L[pos:pos+d]); pos+=d
    return G.product_words(S),L,len(dims)
def prism_words(r): return product_words_dims([r-1,1])
def cube_words(r): return product_words_dims([1]*r)
def trunc_words(r,a,b):
    L=fresh_letters(r); ws=[]
    for i in range(r+1):
        for j in range(r+1):
            if i!=j: ws+=G.multiset_words({L[i]:b,L[j]:a})
    return ws,L,a+b
def pyramid_words(dims):
    """apex word + base product of simplices (the apex is the word (n0,...,n0)): a pyramid over the product"""
    ws,L,B=product_words_dims(dims); r=sum(dims)+1
    L=G.independent_labels(r)       # one more letter, the apex letter
    S=[]; pos=1
    for d in dims: S.append([L[0]]+L[pos:pos+d]); pos+=d
    base=G.product_words(S); apex=tuple([L[-1]]*B)
    return base+[apex],L,B
if __name__=="__main__":
    rows=[]
    for r in range(2,7): rows.append(report("simplex r=%d"%r,*simplex_words(r),exact_curv=(r<=4)))
    for r in range(2,7): rows.append(report("prism over simplex r=%d"%r,*prism_words(r),exact_curv=(r<=4)))
    for r in range(2,7): rows.append(report("hypercube r=%d"%r,*cube_words(r),exact_curv=(r<=4)))
    for dims in ([2,2],[3,2],[2,1,1],[3,3],[2,2,1]): rows.append(report("product of simplices dims=%s"%(dims,),*product_words_dims(dims),exact_curv=(sum(dims)<=4)))
    for (a,b) in ((1,2),(1,3),(2,3)):
        for r in range(2,6 if (a,b)==(1,2) else 4):
            rows.append(report("truncated simplex r=%d a=%d b=%d"%(r,a,b),*trunc_words(r,a,b),exact_curv=(r==2 or (r==3 and (a,b)==(1,2)))))
    rows.append(report("truncated simplex r=6 a=1 b=2",*trunc_words(6,1,2)))
    for dims in ([1,1],[2,1],[2,2]): rows.append(report("pyramid over product dims=%s"%(dims,),*pyramid_words(dims),exact_curv=(sum(dims)<=3)))
    json.dump(rows,open('../data/gen_check_out.json','w'),indent=1)
