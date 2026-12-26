import numpy as np, numba as nb, math, sys, time
from math import gcd
from fractions import Fraction as F
BCAP=26
# --- first appearance of each Q (as eta=r/s) from brute-force key files
first={}
for B in range(2,BCAP+1):
    ks=np.load(f"../logs/keys_B{B}.npy")
    for k in ks.tolist():
        qn=k>>31; qd=k&((1<<31)-1)
        # Q=qn/qd = 1+eta/(2(1-eta)) -> eta = 2(Q-1)/(2Q-1)
        eta=F(2*(qn-qd),2*qn-qd)
        if (eta.numerator,eta.denominator) not in first: first[(eta.numerator,eta.denominator)]=B
print("distinct etas up to",BCAP,len(first))
@nb.njit(cache=True)
def g(a,b):
    while b: a,b=b,a%b
    return a
@nb.njit(cache=True)
def best_for_relation(a, Bcap):
    # a: int64[4]; normalise coordinate p=0 where p = index of smallest |a|; dependent coordinate q = largest |a|
    p=0; q=0
    for i in range(4):
        if abs(a[i])<abs(a[p]): p=i
        if abs(a[i])>abs(a[q]): q=i
    if q==p: q=(p+1)%4
    others=[i for i in range(4) if i!=p and i!=q]
    i1=others[0]; i2=others[1]
    # vectors X with X[p]=0, width<=Bcap
    vecs=[]
    for x1 in range(-Bcap,Bcap+1):
        for x2 in range(-Bcap,Bcap+1):
            num=-(a[i1]*x1+a[i2]*x2)
            if num % a[q]!=0: continue
            xq=num//a[q]
            if abs(xq)>Bcap: continue
            X=np.zeros(4,np.int64); X[i1]=x1; X[i2]=x2; X[q]=xq
            mx=X.max(); mn=X.min()
            if mx-mn<=Bcap and (x1!=0 or x2!=0): vecs.append(X)
    n=len(vecs); best=Bcap+1
    for u in range(n):
        for v in range(n):
            X=vecs[u]; Y=vecs[v]
            # independence in R^4 mod constants: X,Y,1 independent <=> some 2x2 minor of (X_i - X_p... ) with p-normalised
            ind=False
            for i in range(4):
                for j in range(i+1,4):
                    if X[i]*Y[j]-X[j]*Y[i]!=0: ind=True
            if not ind: continue
            f=-10**9
            mxs=-10**9; mnx=10**9; mny=10**9
            for i in range(4):
                if X[i]+Y[i]>mxs: mxs=X[i]+Y[i]
                if X[i]<mnx: mnx=X[i]
                if Y[i]<mny: mny=Y[i]
            f=mxs-mnx-mny
            if f<best: best=f
    return best
@nb.njit(cache=True)
def bmin_alg(r,s,Bcap):
    m=s-r; best=Bcap+1; nrel=0
    k=1
    a=np.zeros(4,np.int64)
    while s*k<=Bcap*Bcap:
        for d in range(r*k, s*k+1):
            if g(d,k)!=1: continue
            a[0]=r*k; a[1]=d+m*k; a[2]=-s*k; a[3]=-d; nrel+=1
            b=best_for_relation(a,min(Bcap,best-1))
            if b<best: best=b
        # interior: (c, e, rk, -sk), c+e=mk, c,e>=rk
        for c in range(r*k, m*k-r*k+1):
            if g(c,k)!=1: continue
            a[0]=c; a[1]=m*k-c; a[2]=r*k; a[3]=-s*k; nrel+=1
            b=best_for_relation(a,min(Bcap,best-1))
            if b<best: best=b
        k+=1
    return best,nrel
if __name__=="__main__":
    smax=int(sys.argv[1]); out=open("../logs/t80_vs_bruteforce.txt","w")
    bad=0; tot=0; t=time.time(); rows=[]
    for s in range(2,smax+1):
        for r in range(1,s):
            if math.gcd(r,s)!=1: continue
            b,nrel=bmin_alg(r,s,BCAP)
            bf=first.get((r,s),BCAP+1)
            tot+=1
            if b!=bf:
                bad+=1; out.write(f"MISMATCH r={r} s={s} alg={b} brute={bf}\n")
            rows.append((r,s,bf))
    msg=f"checked {tot} reduced eta=r/s with s<={smax}: mismatches {bad}  t={time.time()-t:.0f}s"
    print(msg); out.write(msg+"\n"); out.close()
    import pickle; pickle.dump(rows,open("../logs/bmin_rows.pkl","wb"))
