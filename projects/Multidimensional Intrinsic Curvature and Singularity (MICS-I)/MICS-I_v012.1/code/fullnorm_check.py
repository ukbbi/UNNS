"""MICS-I version 012.1: growth exponent of the full operator-norm excess F=max_{a<b}|lambda_a lambda_b-1/4| along rays, computed from the hypersurface
second fundamental form of version 012 (multiprecision), against the profile prediction  Lmax*R(L)  of the deleted-logit chart theorem.
Independent of coordinate-plane estimates: every eigenvalue of the curvature operator enters."""
import itertools, random, sys
from fractions import Fraction as Fr
import mpmath as mp
import thresh as TH
def F_value(d,x,logc):
    """F(x) for Z=(1+c0 e^{<d,x>})prod(1+c_i e^{x_i}); logc=(log c_1..log c_r, log c_0)"""
    r=len(d); eta=[x[i]+logc[i] for i in range(r)]+[sum(mp.mpf(d[i])*x[i] for i in range(r))+logc[r]]
    ee=[mp.exp(e) for e in eta]; h=[v/(1+v)**2 for v in ee]; s=[(1-v)/(1+v) for v in ee]
    h0,s0=h[r],s[r]
    g=mp.zeros(r,r); II=mp.zeros(r,r); S=1+h0*sum(mp.mpf(d[k])**2/h[k] for k in range(r)); c0=mp.sqrt(h0)/(2*mp.sqrt(S))
    for i in range(r):
        for j in range(r):
            g[i,j]=(h[i] if i==j else 0)+h0*d[i]*d[j]
            II[i,j]=c0*(s0*d[i]*d[j]-(d[i]*s[i] if i==j else 0))
    L=mp.cholesky(g); Li=L**-1
    lam=mp.eigsy(Li*II*Li.T,eigvals_only=True)
    return max(abs(lam[i]*lam[j]-mp.mpf(1)/4) for i in range(r) for j in range(i+1,r))
def predicted(d,u):
    """Lmax * R(L) for the ray x=t u; d integer or rational, u rational; returns (rho, V) in absolute units (growth of F, decay of density)"""
    nz=[i for i in range(len(d)) if d[i]!=0]
    a=[abs(Fr(d[i])) for i in nz]+[Fr(1)]
    ell=[Fr(u[i]) for i in nz]+[-sum(Fr(d[i])*Fr(u[i]) for i in range(len(d)))]   # slopes of eta_l ; extra logit reflected below
    # reflect signs of d so that all a>0: eta_i-> sign(d_i) eta_i
    sg=[1 if d[i]>0 else -1 for i in nz]+[1]
    # normalised logits y_l=sg_l*eta_l (l<s) and y_n=-eta_0 ; sum a_l y_l = const
    sl=[sg[k]*ell[k] for k in range(len(nz))]+[ell[-1]]   # slope of y_l ; last: -(d.u) =  slope of -eta0
    Lmax=max(abs(v) for v in sl)
    if Lmax==0: return None
    n=len(a); L=[abs(v)/Lmax for v in sl]; sig=[1 if v>=0 else -1 for v in sl]; b=[a[i]*sig[i] for i in range(n)]
    m=max(range(n),key=lambda i:L[i])
    best=Fr(0)
    # all chart choices with maximal level are admissible; the prediction must not depend on the choice
    out=set()
    for m in [i for i in range(n) if L[i]==1]:
        diag,mixed=TH.candidates(b,m)
        rho,V=TH.rho_V([Fr(x) for x in L],diag,mixed); out.add(rho)
    assert len(out)==1,out
    rho=out.pop(); V=(sum(L)-1)/2
    return rho*Lmax,V*Lmax
def growth(d,u,logc,ts=(120,200),dps=500):
    mp.mp.dps=dps; vals=[]
    for t in ts:
        x=[mp.mpf(Fr(ui).numerator)/Fr(ui).denominator*t for ui in u]
        vals.append(F_value(d,x,logc))
    return float((mp.log(vals[1])-mp.log(vals[0]))/(ts[1]-ts[0]))
def run(seed=7,ntests=60):
    rng=random.Random(seed); worst=0; n=0; nonzero=0
    pool=[(1,1,1),(1,2,3),(2,3,6),(1,2,4),(3,3,5),(2,-3,4),(1,1,3,0),(4,7,10,20),(1,2,-3,5),(2,3,6,0,1)]
    for _ in range(ntests):
        d=rng.choice(pool); r=len(d)
        mode=rng.choice(['rand','balanced','witness'])
        if mode=='rand' or all(x==0 for x in d):
            u=[Fr(rng.randint(-12,12),rng.choice([1,2,3,4,6])) for _ in range(r)]
        else:
            # force d.u=0 and a few equal levels to hit cancellations and vertex-like profiles
            u=[Fr(rng.choice([-1,0,1,1]),1) for _ in range(r)]
            nzs=[i for i in range(r) if d[i]!=0]; k=rng.choice(nzs)
            rest=sum(Fr(d[i])*u[i] for i in range(r) if i!=k); u[k]=-rest/d[k]
        mx=max([abs(v) for v in u]+[abs(sum(Fr(d[i])*u[i] for i in range(r)))])
        if mx==0: continue
        u=[v/mx for v in u]
        pr=predicted(d,u)
        if pr is None: continue
        logc=[mp.mpf(rng.uniform(-1,1)) for _ in range(r+1)]
        g=growth(d,u,logc)
        want=float(pr[0]); n+=1
        err=abs(max(g,0.0)-max(want,0.0))
        # F >= bounded, so growth exponent is max(want,0)
        worst=max(worst,err); nonzero+= want>0
        if err>4e-3: print('MISMATCH',d,[str(x) for x in u],want,g)
    return n,nonzero,worst
if __name__=="__main__":
    print(run())
