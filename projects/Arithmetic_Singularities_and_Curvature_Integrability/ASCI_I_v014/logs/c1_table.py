import numpy as np, math
from math import lgamma
rng=np.random.default_rng(23)
def run(alpha,N=2_000_000,chunks=40):
    lc=lgamma(3*alpha)-3*lgamma(alpha); vals=[]
    for _ in range(chunks):
        g=rng.gamma(alpha,size=(3,N,3)); P=g[...,:2]/g.sum(-1,keepdims=True)
        A,B,F=P; t=rng.random(N); M=A+t[:,None]*(B-A); AB=B-A; L=np.hypot(AB[:,0],AB[:,1])
        d=np.abs(AB[:,0]*(F[:,1]-A[:,1])-AB[:,1]*(F[:,0]-A[:,0]))/L
        z=1-M.sum(1); ok=(M[:,0]>0)&(M[:,1]>0)&(z>0)
        with np.errstate(all='ignore'): f=np.where(ok,np.exp(lc+(alpha-1)*(np.log(M[:,0])+np.log(M[:,1])+np.log(z))),0.0)
        vals.append(L*d*f*(1+np.maximum(t,1-t)))
    v=np.concatenate(vals); return 24*v.mean(),24*v.std()/math.sqrt(len(v))
for a in (0.4,0.5,0.75,1.0,1.5,2.0,3.0,5.0,10.0,30.0):
    m,s=run(a); print("alpha=%g c1=%.4f +- %.4f"%(a,m,s),flush=True)
