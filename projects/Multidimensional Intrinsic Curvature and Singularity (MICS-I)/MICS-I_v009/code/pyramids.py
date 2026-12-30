"""MICS-I version 009: exact exponents of pyramids over random convex polygons with random weights (non-simple apex of degree m>=4)."""
import sys, random, json
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import mics2_core as M
def hull_ok(P):
    # strict convex position check (cyclic order given)
    k=len(P)
    for i in range(k):
        a,b,c=P[i-1],P[i],P[(i+1)%k]
        if (b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0])<=0: return False
    return True
def run(seed=5,N=60):
    rng=random.Random(seed); stat={}; rows=[]
    while len(rows)<N:
        m=rng.choice([4,4,5,6,7])
        # random convex polygon: sort points on a circle-like by angle
        import math
        pts=set()
        while len(pts)<m: pts.add((rng.randint(-6,6),rng.randint(-6,6)))
        cx=sum(p[0] for p in pts)/m; cy=sum(p[1] for p in pts)/m
        P=sorted(pts,key=lambda p:math.atan2(p[1]-cy,p[0]-cx))
        if not hull_ok(P): continue
        apex=(rng.randint(-3,3),rng.randint(-3,3),rng.randint(1,3))
        W=[tuple(p)+(0,) for p in P]+[apex]; kappa=[Fr(rng.randint(1,9),rng.randint(1,9)) for _ in W]
        C=M.Config(W,kappa); q=None; mx=None
        for u in C.rays():
            rho=C.rho(u)
            if rho is None: continue
            if mx is None or rho>mx: mx=rho
            if rho>0:
                v=C.V(u)/rho; q=v if q is None or v<q else q
        key=(m,str(mx),str(q)); stat[key]=stat.get(key,0)+1; rows.append(key)
    print(stat); return stat
if __name__=="__main__":
    json.dump({str(k):v for k,v in run().items()},open('pyramids_out.json','w'),indent=1)
