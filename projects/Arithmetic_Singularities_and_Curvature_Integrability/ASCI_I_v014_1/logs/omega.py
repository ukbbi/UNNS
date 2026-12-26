# Pole/log amplitude of the two-vertex stratum.  Omega(alpha) = B(a,1-2a)^2 * Gamma(a)^4/Gamma(4a) * E[|s|^{2a}|sigma|^{2a-1}]
# with (a_x,a_y,b_x,b_y)~Dirichlet(a,a,a,a), s=b_y-a_y, sigma=a_x+a_y-b_x-b_y=2P-1,  P~Beta(2a,2a), a_y=P*lam, b_y=(1-P)*mu, lam,mu~Beta(a,a)
import numpy as np
from scipy.special import gamma, beta as Beta
from scipy import integrate
def Omega(a, n=400000, seed=1):
    rng=np.random.default_rng(seed)
    # outer integral over P by quadrature with weight density of Beta(2a,2a); inner expectation by quasi-MC (Sobol) over lam,mu
    from scipy.stats import qmc, beta as sb
    S=qmc.Sobol(2,scramble=True,seed=seed); u=S.random(n)
    lam=sb.ppf(u[:,0],a,a); mu=sb.ppf(u[:,1],a,a)
    def inner(P):
        s=mu*(1-P)-lam*P
        return np.mean(np.abs(s)**(2*a))
    # integrate over P: split at 1/2 with algebraic singularity |2P-1|^{2a-1}
    dens=lambda P: P**(2*a-1)*(1-P)**(2*a-1)/Beta(2*a,2*a)
    f=lambda P: dens(P)*abs(2*P-1)**(2*a-1)*inner(P)
    I1,e1=integrate.quad(f,0,0.5,limit=200,points=[1e-6,1e-3,0.4,0.49],epsabs=1e-9,epsrel=1e-6)
    I2,e2=integrate.quad(f,0.5,1,limit=200,points=[0.51,0.6,1-1e-3,1-1e-6],epsabs=1e-9,epsrel=1e-6)
    E=I1+I2
    om=Beta(a,1-2*a)**2*gamma(a)**4/gamma(4*a)*E
    return om,E
if __name__=='__main__':
    for a in (0.125,):
        om,E=Omega(a,n=100000)
        kap=gamma(3*a)/gamma(a)**3
        print("alpha",a,"E",E,"Omega",om,"kappa",kap)
        print("predicted slope of Q^2 G vs ln Q : 36*kappa^4*Omega =",36*kap**4*om)
