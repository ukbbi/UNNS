"""MICS-I version 008.1: exact construction of a simple lattice polytope of type (3^6,7^6) and the regularity obstruction
for truncated parallelepipeds.  Exact integer arithmetic; no floating point in any decision."""
import itertools, sys
from math import gcd
from fractions import Fraction
def sub(u,v): return tuple(a-b for a,b in zip(u,v))
def cross(u,v): return (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
def dot(u,v): return sum(a*b for a,b in zip(u,v))
def build():
    V=set()
    corners=list(itertools.product((0,3),repeat=3))
    keep={(0,0,0),(3,3,3)}
    for c in corners:
        if c in keep: V.add(c); continue
        for i in range(3):                      # unit step along each of the three edges at the corner
            p=list(c); p[i]+= 1 if c[i]==0 else -1; V.add(tuple(p))
    return sorted(V)
def facets(V):
    F={}
    for T in itertools.combinations(V,3):
        n=cross(sub(T[1],T[0]),sub(T[2],T[0]))
        if n==(0,0,0): continue
        g=gcd(gcd(abs(n[0]),abs(n[1])),abs(n[2])); n=tuple(x//g for x in n); d=dot(n,T[0])
        s=[dot(n,v)-d for v in V]
        if all(x<=0 for x in s): key=(n,d)
        elif all(x>=0 for x in s): key=(tuple(-x for x in n),-d)
        else: continue
        F[key]=[v for v in V if dot(key[0],v)==key[1]]
    return F
def cyclic(face,n):
    """order the vertices of a planar convex face counter-clockwise (exact, by angle via cross products)"""
    c=tuple(sum(v[i] for v in face) for i in range(3)); m=len(face)
    pts=[tuple(m*x-cx for x,cx in zip(v,c)) for v in face]      # centroid at origin, scaled by m
    ref=pts[0]
    def half(p):
        s=dot(n:=n0,cross(ref,p)); return 0 if (s>0 or (s==0 and dot(ref,p)>0)) else 1
    n0=n
    import functools
    def cmp(p,q):
        hp,hq=half(p),half(q)
        if hp!=hq: return hp-hq
        s=dot(n0,cross(p,q)); return -1 if s>0 else (1 if s<0 else 0)
    order=sorted(range(m),key=functools.cmp_to_key(lambda i,j:cmp(pts[i],pts[j])))
    return [face[i] for i in order]
def twice_areas(poly,n):
    k=len(poly); out=[]
    for i in range(k):
        a,b,c=poly[i-1],poly[i],poly[(i+1)%k]
        out.append(abs(dot(n,cross(sub(b,a),sub(c,a)))))
    return out
if __name__=="__main__":
    V=build(); F=facets(V)
    sizes=sorted(len(f) for f in F.values())
    inc={v:sum(1 for f in F.values() if v in f) for v in V}
    E=sum(len(f) for f in F.values())//2
    print("V",len(V),"F",len(F),"E",E,"face sizes",sizes,"vertex degrees (facets per vertex):",sorted(set(inc.values())))
    assert len(V)==20 and len(F)==12 and E==30 and sizes==[3]*6+[7]*6 and set(inc.values())=={3}
    ntri=0
    for (n,d),f in F.items():
        if len(f)==7:
            nn=n
            poly=cyclic(f,nn)
            print("heptagon twice-areas (consecutive vertex triangles) scaled by |n|:",[x//1 for x in twice_areas(poly,nn)],"with |n|^2=",dot(nn,nn))
            break
    # obstruction for truncated parallelograms: equal consecutive triangle areas force d=e
    import sympy as sp
    a,b,c,d,e,f=sp.symbols('a b c d e f',positive=True)
    O=(0,0);A=(a,0);B=(1,b);C=(1,c);D=(d,1);E=(e,1);Fv=(0,f)
    P=[O,A,B,C,D,E,Fv]
    def tw(p,q,r): return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    ar=[sp.expand(tw(P[i-1],P[i],P[(i+1)%7])) for i in range(7)]
    print("twice areas:",ar)
    eqs=[sp.Eq(ar[0],ar[i]) for i in range(1,7)]
    sol=sp.solve(eqs,[b,c,d,e,f],dict=True)
    print("solutions of the six equal-area equations:",sol)
    # every solution must violate the vertex ordering 0<e<d<1 and 0<b<c<1
    ok=True
    for s in sol:
        dd=s.get(d,d); ee=s.get(e,e); cc=s.get(c,c); bb=s.get(b,b)
        ok&=not sp.simplify(dd-ee)!=0
    print("every solution has d = e (impossible for distinct vertices):",ok)
    assert ok
    print("ALL OK")
