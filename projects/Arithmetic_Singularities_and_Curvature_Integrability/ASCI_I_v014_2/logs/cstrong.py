# leading constant c(alpha) of F_alpha(eps) ~ c eps^{3 alpha} (alpha<1/3), and kappa at alpha=1/3
import numpy as np
from scipy.special import gamma, beta as Be
def Eord(a, n=4*10**6, reps=25, seed=1):
    rng=np.random.default_rng(seed); vals=[]
    for r in range(reps):
        z=np.sort(rng.beta(a,a,size=(n,3)),axis=1)
        d=z[:,2]-z[:,0]; g=(d>0)
        t=np.where(g,(z[:,1]-z[:,0])/np.where(g,d,1),0.5)
        u=(z[:,2]-z[:,1])/np.where(g,d,1)
        ok=g&(t>0)&(u>0)
        m=np.maximum(t,u)
        v=np.where(ok,(np.where(ok,t*u,1.0))**(-a)*(1/gamma(1-a)+m**(3*a)*gamma(a)/(gamma(2*a)*gamma(1-2*a))),0.0)
        vals.append(v.mean()/6)       # E[1_{z1<z2<z3} ...] = E_sorted[...]/6
    vals=np.array(vals); return vals.mean(), vals.std()/np.sqrt(reps)
def common(a):
    g0=1/Be(a,2*a); Eh=Be(4*a,2*a)/Be(a,2*a)
    return 72*g0**3*2**(3*a)*Eh*gamma(a)**2/(3*a)
def c_of(a,**kw):
    E,e=Eord(a,**kw); c=common(a)*gamma(1-3*a)*E; return c, c*e/E
def kappa(**kw):
    E,e=Eord(1/3,**kw); c=common(1/3)*E; return c, c*e/E
if __name__=='__main__':
    for a in (0.05,0.1,0.2,0.25):
        print("alpha",a,"c = %.5f +- %.5f"%c_of(a),flush=True)
    print("kappa(1/3) = %.5f +- %.5f"%kappa())
