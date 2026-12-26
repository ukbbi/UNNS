# Strong-singularity coefficient predicted by the near-collinear mechanism for Dirichlet(alpha) points:
# P(q*-1<=eps)/eps -> 24 E[ |AB| dist(F,AB) f(M) (1+max(t,1-t)) ], A,B,F iid Dirichlet(alpha), t uniform, M=A+t(B-A).
import numpy as np, sys, math
from math import lgamma
rng=np.random.default_rng(11)
def run(alpha,N=2_000_000,chunks=20):
    lc=lgamma(3*alpha)-3*lgamma(alpha); vals=[]
    for _ in range(chunks):
        g=rng.gamma(alpha,size=(3,N,3)); P=g[...,:2]/g.sum(-1,keepdims=True)
        A,B,F=P; t=rng.random(N); M=A+t[:,None]*(B-A); AB=B-A; L=np.hypot(AB[:,0],AB[:,1])
        d=np.abs(AB[:,0]*(F[:,1]-A[:,1])-AB[:,1]*(F[:,0]-A[:,0]))/L
        z=1-M.sum(1); ok=(M[:,0]>0)&(M[:,1]>0)&(z>0)
        with np.errstate(all='ignore'): f=np.where(ok,np.exp(lc+(alpha-1)*(np.log(M[:,0])+np.log(M[:,1])+np.log(z))),0.0)
        vals.append(L*d*f*(1+np.maximum(t,1-t)))
    v=np.concatenate(vals); return 24*v.mean(),24*v.std()/math.sqrt(len(v))
for a in (1.0,2.0,0.5,0.25):
    print("alpha",a,"predicted P/eps limit: %.4f +- %.4f"%run(a),flush=True)
