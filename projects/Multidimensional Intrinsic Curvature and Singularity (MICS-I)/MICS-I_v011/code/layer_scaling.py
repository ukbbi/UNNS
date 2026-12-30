"""MICS-I version 011: numerical check of the uniform first-layer expansion (Theorem 11.7): along theta=t u+eta the curvature excess of the full family
and of the apex/first-layer pyramid agree to relative order eps^gamma, eps=exp(-delta t), and eps*F tends to a positive limit."""
import sys; sys.path.insert(0,'.')
from fractions import Fraction as Fr
from mpmath import mp, mpf, exp
import curvmp as C
mp.dps=60
def prism_base(d):
    S=[tuple([0]*(d-1))]+[tuple(1 if i==j else 0 for i in range(d-1)) for j in range(d-1)]
    return [s+(t,) for s in S for t in (0,1)]
LAYER=[b+(0,) for b in prism_base(3)]
APEX=(Fr(1,3),Fr(1,3),Fr(1,2),-1)
def configs():
    return {'pyramid (apex + prism layer)':(LAYER+[APEX],0),
            'layer + deeper vertices at levels 2,3 (gamma=1)':(LAYER+[APEX,(2,1,Fr(1,3),1),(0,3,1,2)],1),
            'layer + deeper vertex at level 3/2 (gamma=1/2)':(LAYER+[APEX,(1,1,Fr(1,4),Fr(1,2))],Fr(1,2))}
def run(ts=(6,12,18,24),eta=('0.3','-0.2','0.5')):
    out={}
    base=configs()['pyramid (apex + prism layer)'][0]
    for nm,(W,gam) in configs().items():
        rows=[]
        for t in ts:
            th=[mpf(e) for e in eta]+[-mpf(t)]            # u=(0,0,0,-1): <theta,w>=... top vertex has the smallest last coordinate
            Fv=C.excess([[mpf(x.numerator)/x.denominator if isinstance(x,Fr) else mpf(x) for x in w] for w in W],[1]*len(W),th)
            Fp=C.excess([[mpf(x.numerator)/x.denominator if isinstance(x,Fr) else mpf(x) for x in w] for w in base],[1]*len(base),th)
            rows.append((t,float(Fv*exp(-mpf(t))),float(Fv/Fp-1)))
        out[nm]=rows; print(nm,rows,flush=True)
    return out
if __name__=="__main__":
    import json; json.dump(run(),open('../data/layer_scaling.json','w'),indent=1)
