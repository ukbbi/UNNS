# J3(f_alpha) = int_lines (int_l f)^3 dL = E_{x,y~f}[ int_{tau-}^{tau+} f(x+tau(y-x)) dtau ]  (Blaschke-Petkantschin), metric of (p1,p3)
import numpy as np, sys
from scipy.special import gammaln, roots_jacobi
def J3(alpha,n=2_000_000,seed=0,nq=24):
    rng=np.random.default_rng(seed)
    G=rng.gamma(alpha,size=(2,n,3)); P=G/G.sum(-1,keepdims=True)   # points as barycentric (p1,p2,p3)
    x=P[0]; y=P[1]; d=y-x
    # tau-interval on which all three barycentric coords >=0
    with np.errstate(divide='ignore',invalid='ignore'):
        r=-x/d
    lo=np.where(d>0,r,-np.inf); hi=np.where(d<0,r,np.inf)
    tlo=lo.max(1); thi=hi.min(1)
    lk=gammaln(3*alpha)-3*gammaln(alpha)
    # Gauss-Jacobi nodes for weight (1-s)^(a)(1+s)^(a), a=alpha-1, on [-1,1]
    s,wq=roots_jacobi(nq,alpha-1,alpha-1)
    tau=0.5*(thi-tlo)[:,None]*s[None,:]+0.5*(thi+tlo)[:,None]
    pk=x[:,None,:]+tau[:,:,None]*d[:,None,:]      # n x nq x 3
    pk=np.maximum(pk,1e-300)
    # f = kappa * prod p_k^(alpha-1); divide by endpoint weight ((tau-tlo)(thi-tau))^(alpha-1)
    lf=lk+(alpha-1)*np.log(pk).sum(-1)
    lw=(alpha-1)*(np.log(tau-tlo[:,None]+1e-300)+np.log(thi[:,None]-tau+1e-300))
    L=(0.5*(thi-tlo))
    # int_tlo^thi f dtau = L * int_{-1}^1 f ds ; with weight (1-s)^a(1+s)^a = ((thi-tau)(tau-tlo)/L^2)^a
    ratio=np.exp(lf-lw)*(L[:,None]**(2*(alpha-1)))
    val=L*(ratio*wq[None,:]).sum(1)
    return val.mean(), val.std()/np.sqrt(n)
if __name__=='__main__':
    for a in (0.5,0.8,1.0,2.0,4.0):
        m,e=J3(a,n=1_000_000)
        print(a,m,e,"  (6/pi^2) J3 =",6/np.pi**2*m)
