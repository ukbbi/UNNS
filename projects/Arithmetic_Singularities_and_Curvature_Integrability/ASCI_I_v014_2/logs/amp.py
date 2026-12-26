# vertex amplitude: G_alpha(Q) ~ 36 kappa^4 L_alpha Q^{-1-8 alpha}  (alpha<1/8)
import numpy as np, json
from scipy.special import gamma, beta as Be, roots_jacobi
def Einner(a,p,n=400):
    # E|b_y - a_y|^{2a} at P=p, a_y = p*lam, b_y=(1-p)*mu, lam,mu ~ Beta(a,a), by Gauss-Jacobi
    x,w=roots_jacobi(n,a-1,a-1); x=(x+1)/2; w=w/w.sum()
    return float(np.sum(w[:,None]*w[None,:]*np.abs((1-p)*x[None,:]-p*x[:,None])**(2*a)))
def Esp(a,n=160):
    # E[|s|^{2a} |2P-1|^{-6a}], P~Beta(2a,2a): split at 1/2, P in (0,1/2) by symmetry; Gauss-Jacobi with both endpoint weights
    x,w=roots_jacobi(n,-6*a,2*a-1)           # weight (1-x)^{-6a} (1+x)^{2a-1}
    P=(x+1)/4                                # in (0,1/2); P^{2a-1} and (1-2P)^{-6a} in the weight
    jac=(1/4)*(1/4)**(2*a-1)*(1/2)**(-6*a)
    vals=np.array([(1-p)**(2*a-1)*Einner(a,p,200) for p in P])
    return 2*jac*float(np.sum(w*vals))/Be(2*a,2*a)
def L(a,n=120):
    E=Esp(a,n)
    pref=Be(a,1-2*a)**2*gamma(a)**4/gamma(4*a)
    return pref*E*2**(-8*a)/(8*a)*(Be(6*a,1-8*a)+Be(6*a,2*a)+Be(1-8*a,2*a)), E
def coef(a,**k):
    kap=gamma(3*a)/gamma(a)**3
    l,E=L(a,**k); return 36*kap**4*l
if __name__=='__main__':
    out={}
    for a in (0.03,0.05,0.08,0.1):
        out[a]=(coef(a,n=80),coef(a,n=160)); print(a,out[a],flush=True)
    for a in (0.12,0.1245): print(a,coef(a)*(1-8*a))
    json.dump({str(k):v for k,v in out.items()},open('amp.json','w'))
