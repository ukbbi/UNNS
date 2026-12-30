"""Search for essential cancellation with three relations.  Run:  python3 search_three_relations.py
Two subfamilies with equal label sum and opposite circuit forms are given weights so that their
contributions cancel; the exponent with and without cancellation is then compared on every extreme ray."""
import itertools, json, random
from fractions import Fraction as F
from mics2_core import Config, rank

def forms(c):
    B=c.data(tuple(F(x) for x in (3,5,7)[:c.r]))[3]; e=c.frame(B); r=c.r; out={}
    for J,a in c.J:
        M=[[sum(a[j]*e[j][s]*e[j][t] for j in J) for t in range(r)] for s in range(r)]
        out[tuple(J)]=[M[k][x]*M[l][y]-M[k][y]*M[l][x] for P,(k,l) in enumerate(c.pairs) for x,y in c.pairs[P:]]
    return out

def search(points,size,dim,target,seed,limit=60000):
    rng=random.Random(seed); tried=seen=draws=0; found=[]
    while tried<target and draws<limit:
        draws+=1
        W=rng.sample(points,size)
        if rank([[1]+w for w in W])<dim+1: continue
        sums={}
        for a,b in itertools.combinations(range(size),2):
            sums.setdefault(tuple(x+y for x,y in zip(W[a],W[b])),[]).append((a,b))
        twins=[v for v in sums.values() if len(v)==2]
        if not twins: continue
        comp=forms(Config(W)); seen+=1
        for p,q in twins:
            J=tuple(i for i in range(size) if i not in p); K=tuple(i for i in range(size) if i not in q)
            v,w=comp.get(J),comp.get(K)
            if not v or not w or not any(v) or not any(w): continue
            i=next(i for i,x in enumerate(v) if x); lam=w[i]/v[i]
            if lam>=0 or any(b!=lam*a for a,b in zip(v,w)): continue
            k=[F(1)]*size; k[q[0]]=-1/lam
            c=Config(W,k); tried+=1
            for u in c.rays():
                x=c.rho(u); y=c.rho(u,combined=False)
                if y is not None and y>0 and (x is None or x<y):
                    found.append(dict(points=W,weights=[str(t) for t in k],ray=[str(t) for t in u])); break
            if tried>=target: break
    return dict(configurations=seen,weighted_candidates=tried,exponent_lowered=len(found),examples=found[:3])

if __name__=="__main__":
    res={}
    res["planar"]=search([list(p) for p in itertools.product(range(4),range(4))],6,2,500,3); print("planar",res["planar"],flush=True)
    res["rank_three"]=search([list(p) for p in itertools.product(range(3),range(3),range(2))],7,3,300,9); print("rank three",res["rank_three"],flush=True)
    json.dump(res,open("search_three_relations.json","w"),indent=1)
