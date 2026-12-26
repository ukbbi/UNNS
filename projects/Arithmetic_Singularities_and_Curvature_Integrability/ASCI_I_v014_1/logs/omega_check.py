# independent check of Omega (cone amplitude) WITHOUT the analytic c-integration:
# Omega = Gamma(a)^6/Gamma(6a) * E_{Dir(a^6)}[ (d2 d3)^{a-1} |s| 1[d2,d3>=0] ],  vars (ax,ay,bx,by,c2,c3), s=by-ay, d3=c3+s, d2=c2+ax-bx-by+ay
import numpy as np
from scipy.special import gammaln
a=0.125
rng=np.random.default_rng(5)
tot=0.0; tot2=0.0; n=0
for _ in range(60):
    N=2_000_000
    g=rng.gamma(a,size=(N,6)); x=g/g.sum(1,keepdims=True)
    ax,ay,bx,by,c2,c3=x.T
    s=by-ay; d3=c3+s; d2=c2+ax-bx-by+ay
    ok=(d2>0)&(d3>0)
    with np.errstate(all='ignore'):
        v=np.where(ok,(d2*d3)**(a-1)*np.abs(s),0.0)
    tot+=v.sum(); tot2+=(v*v).sum(); n+=N
m=tot/n; sd=np.sqrt((tot2/n-m*m)/n)
pref=np.exp(6*gammaln(a)-gammaln(6*a))
print("Omega direct =",pref*m,"+-",pref*sd)
