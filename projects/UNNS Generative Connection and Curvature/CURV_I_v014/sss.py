import numpy as np, math, sys, time
from collections import defaultdict
from fractions import Fraction
def sqfree(n):
    if n==0: return (1,0)
    m=1;s=1;d=2;x=n
    while d*d<=x:
        e=0
        while x%d==0: x//=d;e+=1
        if e%2: m*=d
        s*=d**(e//2); d+=1
    return (m*x,s)
SF={}
def sf(n):
    if n not in SF: SF[n]=sqfree(n)
    return SF[n]
rng=np.random.default_rng(7);H={}
Pm=(1<<61)-1
def Hv(i,m):
    if (i,m) not in H: H[(i,m)]=int(rng.integers(1,Pm))
    return H[(i,m)]
def exact_pair(a,b):
    key=[]
    for i in range(3):
        d=defaultdict(int)
        for k in (a,b):
            if k[i]: m,s=sf(k[i]); d[m]+=s
        key.append(tuple(sorted(d.items())))
    return tuple(key)
def analyse(L):
    pts=[(a,b,L-a-b) for a in range(L+1) for b in range(L+1-a)];N=len(pts)
    key=np.zeros(N,dtype=np.uint64)
    for j,k in enumerate(pts):
        t=0
        for i in range(3):
            m,s=sf(k[i]); t=(t+s*Hv(i,m))%Pm
        key[j]=t
    pk=((key[:,None]+key[None,:])%np.uint64(Pm)).ravel()
    order=np.argsort(pk,kind='stable'); ps=pk[order]
    bounds=np.flatnonzero(np.diff(ps))+1; starts=np.concatenate(([0],bounds)); ends=np.concatenate((bounds,[len(ps)]))
    cnt={'SST':0,'SSS':0,'other':0}; ex=[]
    for s,e in zip(starts,ends):
        if e-s<2: continue
        idx=order[s:e]; pairs=[(int(i)//N,int(i)%N) for i in idx]
        for p in pairs:
            for q in pairs:
                if sorted(p)==sorted(q): continue
                if exact_pair(pts[p[0]],pts[p[1]])!=exact_pair(pts[q[0]],pts[q[1]]): continue   # hash collision guard
                A=[pts[p[0]],pts[p[1]],pts[q[0]],pts[q[1]]]; t=''
                for c in range(3):
                    v=[A[r][c] for r in range(4)]
                    t+='T' if sorted(v[:2])==sorted(v[2:]) else 'S'
                ts=''.join(sorted(t,reverse=True)).replace('TSS','SST')
                if ts in cnt: cnt[ts]+=1
                else: cnt['other']+=1
                if ts=='SSS' and len(ex)<3: ex.append(A)
    return cnt,ex
if __name__=="__main__":
    for L in range(int(sys.argv[1]),int(sys.argv[2])+1):
        c,e=analyse(L); print(L,c,e[:1],flush=True)
