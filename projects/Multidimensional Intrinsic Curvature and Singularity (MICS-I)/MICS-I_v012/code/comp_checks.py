"""MICS-I version 011: composition certificates (exact, frozen evaluator): square convolution; support/weight dichotomy for the three-segment hexagon;
direct products with factorized weights."""
import sys,json; sys.path.insert(0,'.')
from fractions import Fraction as F
import compose as K
from scipy.spatial import ConvexHull
SQ={(0,0):F(1),(1,0):F(1),(0,1):F(1),(1,1):F(1)}
def square_conv():
    out={}
    for nm,A in (('A1',{(0,0):F(1),(1,0):F(1),(0,1):F(1),(2,2):F(1)}),('A2',{(0,0):F(1),(2,0):F(1),(0,2):F(1),(3,3):F(1)})):
        q0,_=K.q_star(A); q1,_=K.q_star(K.conv(A,SQ)); out[nm]=(str(q0),str(q1)); print(nm,out[nm],flush=True)
    return out
def hexagon_dichotomy():
    out={}
    for (a,b) in ((1,1),(1,2),(2,1)):
        A=K.three_segment(a,b); qa,_=K.q_star(A)
        pts=sorted(A); H=ConvexHull([list(map(float,p)) for p in pts]); V=[pts[i] for i in H.vertices]
        Av={p:F(1) for p in V}; qv,_=K.q_star(Av)
        out['(%d,%d)'%(a,b)]=dict(full_support_q=str(qa),vertices=len(V),vertex_only_q=str(qv)); print((a,b),out['(%d,%d)'%(a,b)],flush=True)
    return out
def products(heavy=False):
    A1={(0,0):F(1),(1,0):F(1),(0,1):F(1),(2,2):F(1)}; A2={(0,0):F(1),(2,0):F(1),(0,2):F(1),(3,3):F(1)}
    def embed(A,off,dim): return {tuple([0]*off+list(p)+[0]*(dim-off-len(p))):w for p,w in A.items()}
    out={}
    seg={(0,):F(1),(1,):F(1)}
    P1=K.conv(embed(A1,0,3),embed(seg,2,3)); out['A1 x segment (rank 3)']=str(K.q_star(P1)[0]); print(out,flush=True)
    if heavy:
        P2=K.conv(embed(A1,0,4),embed(A2,2,4)); out['A1 x A2 (rank 4, factorized weights)']=str(K.q_star(P2)[0]); print(out,flush=True)
    return out
if __name__=="__main__":
    json.dump(dict(square=square_conv(),dichotomy=hexagon_dichotomy(),products=products()),open('../data/comp_checks.json','w'),indent=1)
