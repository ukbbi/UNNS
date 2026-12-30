"""MICS-I version 009: independent exact re-evaluation of the 537 grid classes of version 007.1 (4, 5 and 6 vertices in {0,1,2}^3).
For each class: simple or not (exact facets), exact exponent q* from the ray formula (mics2_core), and the three regularity tests."""
import sys, json, collections
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import mics2_core as M, simplereg as SR
def qstar(W):
    C=M.Config(W); q=None
    for u in C.rays():
        rho=C.rho(u)
        if rho is not None and rho>0:
            v=C.V(u)/rho
            if q is None or v<q: q=v
    return q
if __name__=="__main__":
    import os; data=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data')
    stat=collections.Counter(); mism=[]; simp=[]; qs=collections.Counter()
    for n in (4,5,6):
        for row in json.load(open(f'{data}/census_{n}.json')):
            W=[tuple(x) for x in row['S']]
            o=SR.analyse(W); q=qstar(W); rec=None if row['q'] is None else Fr(row['q'])
            stat[(n,o['simple'],q is None)]+=1
            if q!=rec: mism.append((row['S'],str(q),row['q']))
            if o['simple']: simp.append((row['S'],o['T'],o['X'],o['C'],str(q)))
            if q is not None: qs[str(q)]+=1
            if o['simple']: assert (o['T'],o['X'],o['C'])==(True,True,True) and q is None
            else: assert q is not None, ("non-simple class bounded?",row['S'])
    print("(vertices, simple, bounded):count",dict(stat)); print("mismatches with recorded q:",len(mism))
    print("simple classes:",simp); print("distribution of q*:",dict(qs))
    json.dump(dict(stat={str(k):v for k,v in stat.items()},mismatches=mism,simple=simp,q_distribution=dict(qs)),open('gridcensus_out.json','w'),indent=1)
