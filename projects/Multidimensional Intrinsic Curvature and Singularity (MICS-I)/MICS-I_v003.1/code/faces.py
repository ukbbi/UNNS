from fractions import Fraction as F
import itertools
from mics2_core import Config, rank
from labels import points
c=Config(points([1,2,3,4,5,8])); labs=[1,2,3,4,5,8]
fac=c.facets()
aff=lambda S: rank([[1]+c.W[i] for i in S])-1
edges=set()
for A,B in itertools.combinations(fac,2):
    S=A&B
    if len(S)>=2 and aff(S)==1: edges.add(S)
verts=range(c.m)
def arg(u):
    h,top,d,B=c.data(u); return {i for i in range(c.m) if d[i]==0}
def local(G):
    q=None; rmax=None; Gm=F(0)
    for u in c.rays():
        if not set(G)<=arg(u): continue
        rho=c.rho(u)
        if rho is None: continue
        rmax=rho if rmax is None else max(rmax,rho)
        if rho>0:
            v=c.V(u)/rho; q=v if q is None else min(q,v)
            Gm=max(Gm,2*rho/c.delta_boundary(u))
    return rmax,q,Gm
if __name__=="__main__":
    print("points",[[str(x) for x in w] for w in c.W])
    print("facets",[sorted(labs[i] for i in f) for f in fac])
    for G in [f for f in fac]: print("facet",sorted(labs[i] for i in G),[str(x) for x in local(G)])
    for G in sorted(edges,key=sorted): print("edge",sorted(labs[i] for i in G),[str(x) for x in local(G)])
    for v in verts: print("vertex",labs[v],[str(x) for x in local({v})])
