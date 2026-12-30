"""MICS-I version 009.1: pyramids.  (1) numerical check of the exact warped-product formula for the curvature operator of a pyramid
(eigenvalues 1/4, 1/4 and 1/4+(K_B-1/4)/sigma at random parameter points; direct computation from the cumulants);
(2) exact exponents: q*(pyramid over B) = min(q*(B), 3/2) for random convex polygons B (exact, frozen circuit evaluator)."""
import sys, math, json, random
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,'.')
def curv_operator(W,logk,theta):
    W=np.array(W,float); r=W.shape[1]; a=W@theta+logk; a-=a.max(); p=np.exp(a); p/=p.sum()
    mu=p@W; X=W-mu; g=(X*p[:,None]).T@X
    T=np.einsum('n,ni,nj,nk->ijk',p,X,X,X); gi=np.linalg.inv(g)
    R=-0.25*(np.einsum('mn,ikm,jln->ijkl',gi,T,T)-np.einsum('mn,ilm,jkn->ijkl',gi,T,T))
    L=np.linalg.cholesky(g); E=np.linalg.inv(L).T            # columns: orthonormal frame
    Ro=np.einsum('ijkl,ia,jb,kc,ld->abcd',R,E,E,E,E)
    pairs=[(i,j) for i in range(r) for j in range(i+1,r)]
    M=np.array([[Ro[a,b,c,d] for (c,d) in pairs] for (a,b) in pairs])
    return np.linalg.eigvalsh((M+M.T)/2)
def check_formula(seed=0,trials=12):
    rng=np.random.default_rng(seed); worst=0.0; rows=[]
    B=[(0,0),(3,0),(5,2),(4,5),(0,3)]; kb=rng.normal(size=5)*1.5; k0=0.7
    Wp=[(0,0,0)]+[(x,y,1) for x,y in B]; logk=np.array([k0]+list(kb))
    for _ in range(trials):
        th=rng.normal(size=3)*np.array([1.2,1.2,2.5])
        ev=curv_operator(Wp,logk,th)
        # base curvature and sigma
        KB=curv_operator(B,kb,th[:2])[0]
        a=np.array(B,float)@th[:2]+kb; Z=np.exp(a).sum(); z=np.exp(th[2])*Z; sigma=z/(np.exp(k0)+z)
        pred=np.sort([0.25,0.25,0.25+(KB-0.25)/sigma])
        worst=max(worst,float(np.max(np.abs(ev-pred)/np.maximum(1,np.abs(pred)))))
        rows.append((float(sigma),float(KB),[float(x) for x in ev],[float(x) for x in pred]))
    return worst,rows
def hull_ok(P):
    k=len(P)
    return all((P[i][0]-P[i-1][0])*(P[(i+1)%k][1]-P[i][1])-(P[i][1]-P[i-1][1])*(P[(i+1)%k][0]-P[i][0])>0 for i in range(k))
def qstar(W,kappa):
    import mics2_core as M
    C=M.Config(W,kappa); q=None
    for u in C.rays():
        rho=C.rho(u)
        if rho is not None and rho>0:
            v=C.V(u)/rho; q=v if q is None or v<q else q
    return q
def exact_min_rule(seed=5,N=30):
    rng=random.Random(seed); rows=[]; ok=True
    while len(rows)<N:
        m=rng.choice([4,4,5,6]); pts=set()
        while len(pts)<m: pts.add((rng.randint(-6,6),rng.randint(-6,6)))
        cx=sum(p[0] for p in pts)/m; cy=sum(p[1] for p in pts)/m
        P=sorted(pts,key=lambda p:math.atan2(p[1]-cy,p[0]-cx))
        if not hull_ok(P): continue
        kap=[Fr(rng.randint(1,9),rng.randint(1,9)) for _ in range(m+1)]
        apex=(0,0,1+0) if False else (rng.randint(-3,3),rng.randint(-3,3),rng.randint(1,3))
        qb=qstar([tuple(p) for p in P],kap[1:]); qp=qstar([tuple(p)+(0,) for p in P]+[apex],kap[1:]+[kap[0]])
        want=min(qb,Fr(3,2)) if qb is not None else Fr(3,2)
        rows.append((m,str(qb),str(qp),str(want))); ok&=(qp==want)
    return ok,rows
if __name__=="__main__":
    w,rows=check_formula(); print("max relative deviation of the curvature-operator eigenvalues from the warped-product prediction:",w)
    assert w<1e-8
    ok,rows2=exact_min_rule(); print("exact rule q*(pyramid)=min(q*(base),3/2):",ok,rows2[:6])
    assert ok
    json.dump(dict(max_dev=w,formula_rows=rows,min_rule=rows2),open('../data/pyramid_check_out.json','w'),indent=1)
