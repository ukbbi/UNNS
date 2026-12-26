# deterministic (tanh-sinh, 3-D) check of kappa = 48 g0^3 Gamma(1/3)^2/Gamma(2/3) * E_ord[(t(1-t))^{-1/3}(1+max(t,1-t))]
import numpy as np
from scipy.special import gamma, beta as Be
a=1/3
def ts(N,L=4.2):
    tau=np.linspace(-L,L,N); h=tau[1]-tau[0]; u=np.pi/2*np.sinh(tau)
    x=1/(1+np.exp(-2*u)); y=1/(1+np.exp(2*u))          # x and 1-x, both accurate
    w=h*np.pi/2*np.cosh(tau)*2*x*y
    return x,y,w
def run(N):
    x,y,w=ts(N); tot=0.0
    T=x[:,None]; T1=y[:,None]; W=x[None,:]; W1=y[None,:]
    wt=w[:,None]*w[None,:]
    base=T**(-a)*T1**(-a)*(1+np.maximum(T,T1))
    for i in range(N):                     # z3
        z3,c3=x[i],y[i]
        z1=z3*W; z2=z3*(W+T*W1)
        oz1=c3+z3*W1                       # 1-z1
        oz2=c3+z3*W1*T1                    # 1-z2
        f=base*(z1*oz1)**(a-1)*(z2*oz2)**(a-1)*(z3*c3)**(a-1)*(z3*W1)     # (z3-z1) from dz2
        tot+=w[i]*z3*np.sum(wt*f)          # z3 from dz1
    Ba=Be(a,a); E=tot/Ba**3
    g0=1/Be(a,2*a)
    return 48*g0**3*gamma(a)**2/gamma(2*a)*E
for N in (81,121,181,241):
    print(N,run(N),flush=True)
