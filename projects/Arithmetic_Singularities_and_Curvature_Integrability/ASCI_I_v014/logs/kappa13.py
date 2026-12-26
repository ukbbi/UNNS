# log coefficient of c1-integral divergence at alpha=1/3:  F/eps ~ kappa*ln(1/eps)
import numpy as np, math
from math import gamma
from scipy import integrate
al=1/3.; C=gamma(3*al)/gamma(al)**3; Ba=gamma(al)**2/gamma(2*al)
rng=np.random.default_rng(3); n=4_000_000
a=rng.beta(al,al,n); b=rng.beta(al,al,n)
def Xpart(t):
    x=(1-t)*a+t*b
    return Ba**2*np.mean(np.abs(b-a)*(x*(1-x))**(al-1))
def Upart(t):
    f=lambda u:(u*(1-u))**(al-1)*((1-t)*u+t*(1-u))**(al-1)
    v1,_=integrate.quad(f,0,0.5,limit=200); v2,_=integrate.quad(f,0.5,1,limit=200); return v1+v2
ts=np.concatenate([np.linspace(0.0005,0.5,60)])  # cheap Simpson-ish on a graded grid
# graded grid t = 0.5*s^3
s=np.linspace(0,1,81)[1:]; tg=0.5*s**3
vals=np.array([(2-t)*Xpart(t)*Upart(t) for t in tg])
# integrate over t in [0,1/2] w.r.t. t via dt=1.5 s^2 ds*0.5
integrand=vals*(0.5*3*s**2)
I=integrate.simpson(np.concatenate([[0],integrand]),x=np.concatenate([[0],s]))
# total over t in [0,1] is 2*I (symmetry)
kappa=24*(1/3.)*C**3*3*(2*I)
print("alpha=1/3: C=%.5f  kappa(predicted slope)=%.3f   (measured slope 4.514)"%(C,kappa))
