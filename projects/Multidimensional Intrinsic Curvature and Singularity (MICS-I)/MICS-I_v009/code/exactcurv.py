"""MICS-I version 009: exact curvature-exponent check of Theorem 9.1 (exact rational arithmetic, no floating point).
For each polytope W: maximal slope rho over all critical rays; bounded curvature  <=>  no ray with rho>0 (q* infinite)."""
import sys, time, json
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import mics2_core as M, families as FM, simplereg as SR
def run(name,W,weights=None):
    t=time.time(); C=M.Config(W,weights)
    pos=0; mx=None; q=None
    for u in C.rays():
        rho=C.rho(u)
        if rho is None: continue
        if mx is None or rho>mx: mx=rho
        if rho>0:
            pos+=1; v=C.V(u)/rho
            if q is None or v<q: q=v
    o=SR.analyse(W)
    res=dict(name=name,vertices=len(W),rays=len(C.rays()),max_rho=str(mx),positive_rays=pos,q_star=None if q is None else str(q),
             simple=o['simple'],T=o.get('T'),X=o.get('X'),C=o.get('C'),seconds=round(time.time()-t,1))
    print(json.dumps(res),flush=True); return res
CASES=lambda:{
 'tetrahedron':[(0,0,0),(1,0,0),(0,1,0),(0,0,1)],
 'oblique prism over triangle':[(0,0,0),(1,0,0),(0,1,0),(3,2,1),(4,2,1),(3,3,1)],
 'cube':[(a,b,c) for a in (0,1) for b in (0,1) for c in (0,1)],
 'truncated tetrahedron, equal cuts 1/3':FM.truncated_simplex(3,[Fr(1,3)]*4),
 'truncated tetrahedron, equal cuts 1/4':FM.truncated_simplex(3,[Fr(1,4)]*4),
 'truncated tetrahedron, one cut different':FM.truncated_simplex(3,[Fr(1,3)]*3+[Fr(1,4)]),
 'prism over H_1':FM.prism(FM.H(Fr(1))),
 'prism over H_2 with shear':FM.prism(FM.H(Fr(2)),(2,3)),
 'prism over irregular hexagon':FM.prism([tuple(map(Fr,p)) for p in [(0,0),(1,0),(3,1),(3,3),(1,2),(0,1)]]),
 'square pyramid (non-simple)':[(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,0,1)],
 'octahedron (non-simple)':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],
}
if __name__=="__main__":
    cs=CASES(); which=sys.argv[1:] or list(cs)
    out=[run(n,cs[n]) for n in which]
    json.dump(out,open('exactcurv_out.json','w'),indent=1)
CASES4=lambda:{
 'rank 4: triangle x triangle':FM.product([(0,0),(1,0),(0,1)],[(0,0),(1,0),(0,1)]),
 'rank 4: tetrahedron x segment (prism)':FM.product([(0,0,0),(1,0,0),(0,1,0),(0,0,1)],[(0,),(1,)]),
 'rank 4: sheared prism over tetrahedron':[(0,0,0,0),(1,0,0,0),(0,1,0,0),(0,0,1,0),(2,1,3,1),(3,1,3,1),(2,2,3,1),(2,1,4,1)],
 'rank 4: truncated simplex, equal cuts 1/3':FM.truncated_simplex(4,[Fr(1,3)]*5),
 'rank 4: truncated simplex, one cut different':FM.truncated_simplex(4,[Fr(1,3)]*4+[Fr(1,4)]),
}
