"""MICS-I version 011: repeated-grammar law.  Z_m=Z^m, g_m=m g, T_m=m T, R_m=R/m (multiprecision, random parameters), and q* of the m-fold convolution
(exact, frozen evaluator) equals q* of the base."""
import sys,json,random; sys.path.insert(0,'.')
from fractions import Fraction as F
from mpmath import mp,mpf
mp.dps=40
import compose as K, curvmp as C
def as_lists(A):
    pts=sorted(A); return pts,[A[p] for p in pts]
def scaling(A,m,seed=0,trials=3):
    rnd=random.Random(seed); P1,w1=as_lists(A); Am=K.power(A,m); Pm,wm=as_lists(Am); worst=mpf(0)
    for _ in range(trials):
        th=[mpf(rnd.uniform(-1.5,1.5)) for _ in range(len(P1[0]))]
        p,g,T=C.cumulants(P1,w1,th); pm,gm,Tm=C.cumulants(Pm,wm,th)
        r=len(th)
        d=max(abs(gm[i,j]-m*g[i,j]) for i in range(r) for j in range(r)); d=max(d,max(abs(Tm[i][j][k]-m*T[i][j][k]) for i in range(r) for j in range(r) for k in range(r)))
        e1,_=C.curv_eigs(P1,w1,th); e2,_=C.curv_eigs(Pm,wm,th)
        d=max(d,max(abs(a-b/m) for a,b in zip(sorted(e2),sorted(e1))) if True else 0)
        worst=max(worst,d)
    return worst
CASES={'quadrilateral A (q*=3/2)':{(0,0):1,(1,0):1,(0,1):1,(2,2):1},
       'quadrilateral A2 (q*=2)':{(0,0):1,(2,0):1,(0,2):1,(3,3):1},
       'hexagon H_1 vertices':{(0,0):1,(1,0):1,(2,1):1,(2,2):1,(1,2):1,(0,1):1},
       'square pyramid':{(0,0,0):1,(1,0,0):1,(0,1,0):1,(1,1,0):1,(0,0,1):1}}
def run():
    out={}
    for nm,A in CASES.items():
        q1,_=K.q_star(A); row={'q1':str(q1),'scaling_max_dev':[]}
        for m in (2,3):
            if len(next(iter(A)))==3 and m==3: continue
            row['scaling_max_dev'].append((m,float(scaling(A,m))))
            qm,_=K.q_star(K.power(A,m)); row['q%d'%m]=str(qm)
        out[nm]=row; print(nm,row,flush=True)
    return out
if __name__=="__main__": json.dump(run(),open('../data/rep_check.json','w'),indent=1)
