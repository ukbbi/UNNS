"""MICS-I version 010: the first-layer obstruction in arbitrary rank (Theorem 10.12).  Exact rho(u), V(u) along u=-e_r for configurations with a
unique top vertex (the lowest point, at height -delta) above a full-dimensional first layer at height 0, plus further vertices at larger height."""
import sys,json; sys.path.insert(0,'.')
from fractions import Fraction as F
import mics2_core as MC
def prism_base(d):   # simplex of dim d-1 times segment, rank d
    S=[tuple([0]*(d-1))]+[tuple(1 if i==j else 0 for i in range(d-1)) for j in range(d-1)]
    return [s+(t,) for s in S for t in (0,1)]
def simplex_pts(d): return [tuple([0]*d)]+[tuple(1 if i==j else 0 for i in range(d)) for j in range(d)]
def prodpts(A,B): return [a+b for a in A for b in B]
def cases():
    out={}
    for d in (2,3):                                  # rank r=d+1: pyramid over simplex x simplex (singular exactly when it is not a simplex)
        out['pyramid over prism, rank %d'%(d+1)]=[b+(0,) for b in prism_base(d)]+[tuple([0]*(d-1)+[0,0])[:d]+(-1,)] if False else [b+(0,) for b in prism_base(d)]+[tuple([F(1,3)]*(d-1)+[F(1,2)])+(-1,)]
    out['pyramid over simplex^2 (2,2), rank 5']=[b+(0,) for b in prodpts(simplex_pts(2),simplex_pts(2))]+[(F(1,3),F(1,3),F(1,3),F(1,3),-1)]
    out['pyramid over square pyramid, rank 4']=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,1,0,0),(0,0,1,0),(F(1,3),F(1,3),F(1,3),-1)]
    # first layer = cube-like prism, plus extra vertices lower down (higher in the -z ordering)
    base=[b+(0,) for b in prism_base(3)]
    out['prism layer + 2 deeper vertices, rank 4']=base+[(F(1,3),F(1,3),F(1,2),-1),(2,1,F(1,3),1),(0,3,1,2)]
    out['square-pyramid layer + 1 deeper, rank 4']=[(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,1,0,0),(0,0,1,0),(F(1,3),F(1,3),F(1,3),-2),(3,3,3,1)]
    return out
def run():
    res={}
    for name,W in cases().items():
        r=len(W[0]); u=tuple([0]*(r-1)+[-1]); top=max(-w[-1] for w in W)
        delta=min(-w[-1] for w in W if -w[-1]<top and True) if False else None
        res_row=[]
        for k in ([1]*len(W),[2,3,5,7,11,13,17,19,23,29][:len(W)]+[1]*max(0,len(W)-10)):
            C=MC.Config(W,k); rho=C.rho(u); V=C.V(u); res_row.append((str(rho),str(V),str(V/rho) if rho else None))
        res[name]=dict(rank=r,vertices=len(W),rho_V=res_row); print(name,res[name],flush=True)
    return res
if __name__=="__main__": json.dump(run(),open('../data/firstlayer_r_out.json','w'),indent=1)
