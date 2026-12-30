"""MICS-I version 010: exact block-length functional B(P) (Theorem 10.6) on a list of configurations."""
import sys,json,math,time; sys.path.insert(0,'.')
from fractions import Fraction as Fr
import bmin, families as FM
def simplex(d): return [tuple([0]*d)]+[tuple(1 if i==j else 0 for i in range(d)) for j in range(d)]
def prod(A,B): return [a+b for a,b in zip(*[[x for x in A for _ in B],[y for _ in A for y in B]])]
def run():
    out={'products':{}, 'hexagons':{}, 'truncated_tetra':{}, 'other':{}}
    for dims in ([1],[2],[1,1],[2,1],[3,1],[1,1,1],[2,2]):
        P=simplex(dims[0])
        for d in dims[1:]: P=prod(P,simplex(d))
        t=time.time(); b=bmin.Bmin(P,len(dims)+1)[0]; out['products'][str(dims)]=dict(B=b,k=len(dims),seconds=round(time.time()-t,1)); print(dims,b,flush=True)
    for p in range(1,8):
        for q in range(1,p+1):
            if math.gcd(p,q)!=1: continue
            lam=Fr(q,p+2*q); b=bmin.Bmin(FM.truncated_simplex(2,[lam]*3),p+2*q+1)[0]
            out['hexagons']['%d/%d'%(p,q)]=dict(lam=str(lam),B=b,predicted=p+2*q); print('hex',p,q,b,p+2*q,flush=True)
    for lam in (Fr(1,3),Fr(1,4),Fr(1,5)):
        out['truncated_tetra'][str(lam)]=bmin.Bmin(FM.truncated_simplex(3,[lam]*4),int(1/lam)+1)[0]; print('tt',lam,out['truncated_tetra'][str(lam)],flush=True)
    sq=[(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,0,1)]
    out['other']['square pyramid']=bmin.Bmin(sq,3)[0]
    out['other']['pyramid over a pentagon (regular-type lattice points)']=bmin.Bmin([(0,0,0),(1,0,0),(2,1,0),(1,2,0),(0,1,0),(0,0,1)],6)[0]
    print(out['other'],flush=True)
    return out
if __name__=="__main__": json.dump(run(),open('../data/block_tables.json','w'),indent=1)
