"""Independent cross-check of the multiple-relation exponents (MICS-I version 002).

No code is shared with mics2_core.py.  Curvature comes from the Gauss equation of the square-root embedding
X = 2 sqrt(p): derivatives of X, projection on the normal space, then Q = <II,II> - <II,II>.  The directions
are enumerated afresh, and rho(u) and V(u) are *measured* as the slopes of log|Q| and of -log(det g)/2 on
translated rays.  Run:  python3 crosscheck_mics_i_v002.py
"""
import itertools, json
from fractions import Fraction as F
from math import gcd
from mpmath import mp, mpf

def cross_det(rows,r):
    def det(M):
        if len(M)==1: return M[0][0]
        return sum((-1)**j*M[0][j]*det([row[:j]+row[j+1:] for row in M[1:]]) for j in range(len(M)) if M[0][j])
    return [(-1)**t*det([[row[c] for c in range(r) if c!=t] for row in rows]) for t in range(r)]

def directions(W):
    r=len(W[0])
    diffs=sorted({tuple(a-b for a,b in zip(x,y)) for x,y in itertools.permutations(W,2)})
    out=set()
    for S in itertools.combinations(diffs,r-1):
        u=cross_det(S,r)
        if any(u):
            g=gcd(*[abs(v) for v in u]); u=tuple(v//g for v in u); out.add(u); out.add(tuple(-v for v in u))
    return sorted(out)

def geometry(W,kappa,theta):
    """(operator norm of R - 1/4, det g)."""
    m,r=len(W),len(theta)
    h=[mp.log(kappa[i])+mp.fsum(theta[a]*W[i][a] for a in range(r)) for i in range(m)]
    top=max(h); x=[mp.exp(v-top) for v in h]; Z=mp.fsum(x); p=[v/Z for v in x]
    mean=[mp.fsum(p[i]*W[i][a] for i in range(m)) for a in range(r)]
    c=[[W[i][a]-mean[a] for a in range(r)] for i in range(m)]
    g=mp.matrix([[mp.fsum(p[i]*c[i][a]*c[i][b] for i in range(m)) for b in range(r)] for a in range(r)])
    sq=[mp.sqrt(v) for v in p]
    d1=[[sq[i]*c[i][a] for i in range(m)] for a in range(r)]
    d2={(a,b):[sq[i]*(c[i][a]*c[i][b]/2-g[a,b]) for i in range(m)] for a in range(r) for b in range(r)}
    dot=lambda u,v: mp.fsum(s*t for s,t in zip(u,v))
    gi=g**-1; II={}
    for key,v in d2.items():
        v=[v[i]+g[key]*sq[i]/2 for i in range(m)]                 # remove the sphere normal (radius 2)
        coef=[mp.fsum(gi[a,b]*dot(v,d1[b]) for b in range(r)) for a in range(r)]
        II[key]=[v[i]-mp.fsum(coef[a]*d1[a][i] for a in range(r)) for i in range(m)]
    pairs=list(itertools.combinations(range(r),2))
    Q=mp.matrix(len(pairs),len(pairs)); G=mp.matrix(len(pairs),len(pairs))
    for I,(a,b) in enumerate(pairs):
        for J,(s,t) in enumerate(pairs):
            Q[I,J]=dot(II[a,s],II[b,t])-dot(II[a,t],II[b,s])
            G[I,J]=g[a,s]*g[b,t]-g[a,t]*g[b,s]
    Li=mp.cholesky(G)**-1; A=Li*Q*Li.T; A=(A+A.T)/2
    ev=mp.eigsy(A,eigvals_only=True) if A.rows>1 else [A[0,0]]
    return max(abs(e) for e in ev), mp.det(g)

def measure(W,kappa,u,t0=44,t1=52):
    r=len(u); z=[mpf(137*(i+1)*(-1)**i)/1000 for i in range(r)]
    h=[sum(a*b for a,b in zip(w,u)) for w in W]
    mp.dps=int((max(h)-min(h))*t1*1.3)+90
    a=geometry(W,kappa,[t0*u[i]+z[i] for i in range(r)]); b=geometry(W,kappa,[t1*u[i]+z[i] for i in range(r)])
    tiny=mpf(10)**(-mp.dps//2)
    rho=None if a[0]<tiny else float((mp.log(b[0])-mp.log(a[0]))/(t1-t0))
    V=float(-(mp.log(b[1])-mp.log(a[1]))/(t1-t0)/2)
    return rho,V

def threshold(W,kappa):
    best=None; n=0
    for u in directions(W):
        rho,V=measure(W,kappa,u); n+=1
        if rho is not None and rho>1e-3 and (best is None or V/rho<best): best=V/rho
    return best,n

CASES={
 "1,2,3,4,5,8":([[0,0,0],[-3,2,0],[2,-1,0],[-4,0,2],[0,2,-1],[-5,4,0]],[1]*6,F(15,14)),
 "1,2,3,4,5":(None,[1]*5,F(11,10)),
 "eight points, unit weights":([[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[2,0,0],[2,0,1]],[1]*8,None),
 "eight points, generic weights":([[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[2,0,0],[2,0,1]],[3,7,11,2,13,5,17,19],F(2)),
 "planar five points":([[3,2],[1,0],[0,2],[1,1],[1,2]],[1]*5,F(3,2)),
 "planar trapezoid with two edge points":([[0,0],[3,0],[0,3],[1,0],[0,1]],[1]*5,F(5,4)),
}

def integer_points(labels,primes):
    def val(n,p):
        k=0
        while n%p==0: n//=p; k+=1
        return k
    D=[[2*val(N+1,p)-val(N,p) for p in primes] for N in labels]
    return [[a-b for a,b in zip(row,D[0])] for row in D]

if __name__=="__main__":
    out={}
    CASES["1,2,3,4,5"]=(integer_points([1,2,3,4,5],(2,3,5)),[1]*5,F(11,10))
    # the six labels in the raw prime coordinates (2,3,5), independent of the reduced coordinates
    CASES["1,2,3,4,5,8"]=(integer_points([1,2,3,4,5,8],(2,3,5)),[1]*6,F(15,14))
    ok=True
    for name,(W,kappa,expected) in CASES.items():
        q,n=threshold(W,kappa)
        good=(q is None and expected is None) or (q is not None and expected is not None and abs(q-float(expected))<2e-3)
        ok&=good
        out[name]=dict(measured=None if q is None else round(q,6),exact=str(expected),directions=n,agrees=good)
        print(name,out[name],flush=True)
    out["all_consistent"]=ok
    print("all consistent:",ok)
    json.dump(out,open("crosscheck_mics_i_v002.json","w"),indent=1)
