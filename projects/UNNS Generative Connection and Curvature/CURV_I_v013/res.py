import numpy as np, math, sys, itertools, time
from scipy.special import gammaln
P=(1<<61)-1
def sqfree(n):
    if n==0: return (1,0)
    m=1;s=1;d=2;x=n
    while d*d<=x:
        e=0
        while x%d==0: x//=d; e+=1
        if e%2: m*=d
        s*=d**(e//2); d+=1
    m*=x
    return (m,s)
SF={}
def sf(n):
    if n not in SF: SF[n]=sqfree(n)
    return SF[n]
rng=np.random.default_rng(12345); H={}
def Hval(i,m):
    k=(i,m)
    if k not in H: H[k]=int(rng.integers(1,P))
    return H[k]
def points(L):
    return [(a,b,L-a-b) for a in range(L+1) for b in range(L+1-a)]
def keys(pts):
    out=np.zeros(len(pts),dtype=np.uint64)
    for j,k in enumerate(pts):
        t=0
        for i in range(3):
            m,s=sf(k[i]); t=(t+s*Hval(i,m))%P
        out[j]=t
    return out
def omega(pts,L):
    lw=[gammaln(L+1)-sum(gammaln(c+1) for c in k)+gammaln(1.5)-gammaln(L+1.5)+sum(gammaln(c+.5)-gammaln(.5) for c in k) for k in pts]
    w=np.exp(np.array(lw)); return w/w.sum()
def energy(L):
    pts=points(L); N=len(pts); key=keys(pts); w=omega(pts,L)
    pk=((key[:,None]+key[None,:])%np.uint64(P)).ravel()
    pw=(w[:,None]*w[None,:]).ravel()
    u,inv,cnt=np.unique(pk,return_inverse=True,return_counts=True)
    E4=int((cnt.astype(object)**2).sum())
    sw=np.bincount(inv,weights=pw)
    W=float((sw**2).sum())
    triv_cnt=2*N*N-N
    s2=float((w**2).sum()); s4=float((w**4).sum())
    triv_w=2*s2*s2-s4
    return N,E4,triv_cnt,W,triv_w
if __name__=="__main__":
    for L in map(int,sys.argv[1:]):
        t=time.time(); N,E4,T,W,TW=energy(L)
        print(f"L={L} N={N} E4={E4} trivial={T} nontrivial={E4-T} ratio={(E4-T)/T:.4f} | weighted: total={W:.4e} trivial={TW:.4e} nontrivial/trivial={(W-TW)/TW:.4f}  [{time.time()-t:.0f}s]",flush=True)
