import numpy as np
rng=np.random.default_rng(5)
def run(model,N,chunks):
    acc=[];
    for _ in range(chunks):
        if model=='g':
            P=rng.standard_normal((3,N,2))
        else:
            P=rng.random((3,N,2)); m=P.sum(2)>1; P[m]=1-P[m]
        A,B,F=P
        t=rng.random(N)
        M=A+t[:,None]*(B-A)
        AB=B-A; L=np.hypot(AB[:,0],AB[:,1])
        dist=np.abs(AB[:,0]*(F[:,1]-A[:,1])-AB[:,1]*(F[:,0]-A[:,0]))/L
        if model=='g': fM=np.exp(-0.5*(M**2).sum(1))/(2*np.pi)
        else: fM=2.0*((M[:,0]>=0)&(M[:,1]>=0)&(M.sum(1)<=1))
        w=1+np.maximum(t,1-t)
        # integrand: f(A)f(B)f(F) are sampling densities for gauss; for uniform they are 2*indicator -> factor 2^3 * (area)^3 handled below
        acc.append(L*dist*fM*w)
    v=np.concatenate(acc); return v.mean(), v.std()/np.sqrt(len(v))
for model in ('g','u'):
    m,s=run(model,2_000_000,25)
    if model=='u': m*= (2.0**3)*(0.5**3)   # f(F)f(A)f(B) with f=2 on area 1/2: integral over T^3 of f^3 = 1 -> E_unif[...]*1 ; here sampling uniform => E[...] already; keep factor 1
    if model=='u': m/= (2.0**3)*(0.5**3)
    coeff=24*m   # P/eps = 12*eta0/eps * E = 24 E
    print(model, coeff, 24*s)
import math; print("targets",8*math.sqrt(6)/math.pi,7)
