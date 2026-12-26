import json, numpy as np, itertools, math
from scipy.special import gammaln
def load(): return json.load(open('logs/classes400.json'))
def phi_arr(n,alpha):          # Gamma(n+alpha)/Gamma(n+1), n integer >=0 (array)
    return np.exp(gammaln(n+alpha)-gammaln(n+1.0))
def aut_order(a):
    from fractions import Fraction as F
    a=[F(x) for x in a]; cnt=0
    for r in range(7):
        for s in (1,-1):
            t=(a[::s][r:]+a[::s][:r])
            if t==a: cnt+=1
    return cnt
def rows(V,W):
    """all integer a != 0 with width_a(V)<=W (as array) and the profile matrix P[a,j]=a.V_j"""
    V=np.array(V,dtype=np.int64)
    # width_a >= |a.e| for edges e (consecutive), pick two independent edges e0,e1 : |a.e_i|<=W
    e0=V[1]-V[0]; e1=V[2]-V[1]; det=e0[0]*e1[1]-e0[1]*e1[0]
    # a solves a.e0=k0, a.e1=k1 ; |k|<=W -> bound |a|inf <= W*(|e0|inf+|e1|inf)/|det|
    R=int(W*(abs(e0).max()+abs(e1).max())//abs(det))+1
    xs=np.arange(-R,R+1); Rs=[];Ds=[];Ws=[]
    for x0 in xs:
        X=np.full(len(xs),x0); Y=xs
        P=X[:,None]*V[None,:,0]+Y[:,None]*V[None,:,1]
        w=P.max(1)-P.min(1)
        k=(w<=W)&((X!=0)|(Y!=0))
        if k.any():
            Rs.append(np.stack([X[k],Y[k]],1)); Ds.append(P[k]-P[k].min(1)[:,None]); Ws.append(w[k])
    if not Rs: return np.zeros((0,2),int),np.zeros((0,7),int),np.zeros(0,int)
    return np.concatenate(Rs),np.concatenate(Ds),np.concatenate(Ws)
def T_of_profiles(D,alpha,Smax=4000):
    """T_a = sum_{s>=0} prod_j phi(d_j+s) for each profile row of D (n x 7 int array); tail by integral with (n+alpha/2)^(alpha-1)"""
    out=np.zeros(len(D))
    s=np.arange(Smax)
    for i,d in enumerate(D):
        n=d[:,None]+s[None,:]
        out[i]=np.exp(gammaln(n+alpha)-gammaln(n+1.0)).prod(0).sum()
        # tail: integral_{Smax-1/2}^inf prod (s+d_j+alpha/2)^(alpha-1) ds ~ use numeric
    return out

def reduce_basis(V):
    """unimodular change of lattice basis V_j -> M V_j making sum_j (V_j-Vbar)(V_j-Vbar)^T Gauss-reduced"""
    V=np.array(V,dtype=np.int64); Vb=V.mean(0); X=V-Vb
    G=X.T@X
    N=np.eye(2,dtype=np.int64)       # columns = basis of form lattice
    def ev(n,m): return float(n@G@m)
    b1=N[:,0].copy(); b2=N[:,1].copy()
    while True:
        if ev(b1,b1)>ev(b2,b2): b1,b2=b2,b1
        mu=round(ev(b1,b2)/ev(b1,b1))
        if mu==0: break
        b2=b2-mu*b1
        if ev(b2,b2)>=ev(b1,b1): break
    M=np.stack([b1,b2],1).T      # V' = M V  (rows)
    Vn=(M@V.T).T
    Vn=Vn-Vn[0]
    return [tuple(map(int,v)) for v in Vn], M
