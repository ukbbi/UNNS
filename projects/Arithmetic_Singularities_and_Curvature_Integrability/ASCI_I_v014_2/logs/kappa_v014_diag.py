# why did v014 get 4.44?  re-run its quadrature and look at the integrand at s -> 0
import numpy as np
from math import gamma
from scipy import integrate
al=1/3.; C=gamma(3*al)/gamma(al)**3; Ba=gamma(al)**2/gamma(2*al)
rng=np.random.default_rng(3); n=4_000_000
a=rng.beta(al,al,n); b=rng.beta(al,al,n)
def Xp(t):
    x=(1-t)*a+t*b; return Ba**2*np.mean(np.abs(b-a)*(x*(1-x))**(al-1))
def Up(t):
    f=lambda u:(u*(1-u))**(al-1)*((1-t)*u+t*(1-u))**(al-1)
    return integrate.quad(f,0,0.5,limit=200)[0]+integrate.quad(f,0.5,1,limit=200)[0]
s=np.linspace(0,1,81)[1:]; tg=0.5*s**3
g=np.array([(2-t)*Xp(t)*Up(t) for t in tg])*(1.5*s**2)
x=np.concatenate([[0],s]); k=24*C**3*2
I0=integrate.simpson(np.concatenate([[0],g]),x=x)
g0=2*g[0]-g[1]
I1=integrate.simpson(np.concatenate([[g0],g]),x=x)
print("integrand at first nodes", g[:5].round(4))
print("kappa, endpoint set to 0 (v014): %.4f"%(k*I0))
print("kappa, endpoint extrapolated:    %.4f"%(k*I1))
gf=g.copy(); gf[0]=2*g[1]-g[2]; g0=2*gf[0]-g[1]
I2=integrate.simpson(np.concatenate([[g0],gf]),x=x)
print("kappa, failed first node and endpoint both repaired: %.4f"%(k*I2))
