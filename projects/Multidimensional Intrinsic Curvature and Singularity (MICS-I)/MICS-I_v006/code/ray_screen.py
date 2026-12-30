"""Vectorized exact arrangement-ray screen for low q witnesses.
Integer arithmetic only. Single-label bound Phi is used ONLY to prioritize
rays; a final same-sign support certificate is evaluated by Universal.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations,islice
from math import gcd
import numpy as np,json
from labels import points
from uns_labels import PRIMES
from uniform64 import determinant,Universal
from complete64 import raw
P=Path(__file__).resolve().parent

def independent_flags(W):
    A=np.array([[1,*w] for w in W],dtype=np.int64);m=len(W);r=len(W[0]);flags=np.zeros(1<<m,dtype=np.bool_);flags[0]=True
    for k in range(1,r+2):
        for B in combinations(range(m),k):
            mask=sum(1<<i for i in B)
            if k==1:flags[mask]=True
            elif not flags[mask^(1<<B[-1])]:continue
            else:
                M=A[list(B)];G=M if k==r+1 else M@M.T
                flags[mask]=bool(determinant(G.tolist()))
    return flags

def directions(W):
    diffs=set()
    for a,b in combinations(W,2):
        d=tuple(x-y for x,y in zip(a,b));g=gcd(*d);s=next(x for x in d if x);diffs.add(tuple(x//(g if s>0 else -g) for x in d))
    D=np.array(sorted(diffs),dtype=np.int64);it=combinations(range(len(D)),3);print('hyperplanes',len(D),flush=True)
    while (S:=list(islice(it,16384))):
        a,b,c=D[np.array(S)].transpose(1,0,2)
        # 3x3 minors of three vectors in R4, vectorized integer determinant
        U=[]
        for k in range(4):
            i,j,l=[z for z in range(4) if z!=k]
            z=a[:,i]*(b[:,j]*c[:,l]-b[:,l]*c[:,j])-a[:,j]*(b[:,i]*c[:,l]-b[:,l]*c[:,i])+a[:,l]*(b[:,i]*c[:,j]-b[:,j]*c[:,i]);U.append(z*(-1 if k%2 else 1))
        U=np.stack(U,axis=1);U=U[np.any(U!=0,axis=1)];g=np.gcd.reduce(np.abs(U),axis=1);U=U//g[:,None];yield np.concatenate([U,-U],axis=0)

def prioritize(W,U,flags,limit):
    W=np.array(W,dtype=np.int64);n=len(U);m=len(W);r=W.shape[1];H=U@W.T;D=H.max(axis=1)[:,None]-H;order=np.argsort(D,axis=1,kind='stable');mask=np.zeros(n,dtype=np.int32);count=np.zeros(n,dtype=np.int8);B=np.zeros((n,r+1),dtype=np.int8);rows=np.arange(n)
    for j in range(m):
        i=order[:,j];newmask=mask|(1<<i.astype(np.int32));ok=flags[newmask]&(count<r+1);B[rows[ok],count[ok]]=i[ok];count[ok]+=1;mask[ok]=newmask[ok]
    assert np.all(count==r+1)
    DB=D[rows[:,None],B];V2=DB.sum(axis=1);Phi=np.full(n,-10**9,dtype=np.int64)
    # barycentric nonzero iff replacing member makes an independent set.
    for y in range(m):
        bit=1<<y;outside=(mask&bit)==0
        if not outside.any():continue
        a=np.zeros(n,dtype=np.int64);b=np.zeros(n,dtype=np.int64);cnt=np.zeros(n,dtype=np.int8)
        for j in range(r,-1,-1):
            ok=outside&flags[(mask^(1<<B[:,j].astype(np.int32)))|bit];a[(cnt==0)&ok]=DB[(cnt==0)&ok,j];b[(cnt==1)&ok]=DB[(cnt==1)&ok,j];cnt[ok]+=1
        val=a+b-D[:,y];Phi[outside]=np.maximum(Phi[outside],val[outside])
    good=np.flatnonzero((Phi>0)&(V2*limit.denominator<2*Phi*limit.numerator))
    # Lower bound V/Phi is exact; float sorting is only a scheduling heuristic, never a certificate.
    idx=good[np.argsort(V2[good]/(2*Phi[good]))];return idx,V2,Phi

def solve(A,Q):
    W=points(A,PRIMES[:6]);limit=min(map(F,Q));C=Universal(W);flags=independent_flags(W);print('independent flags ready',len(A),limit,flush=True);tested=set();screened=0;eligible=0;best=None
    for U in directions(W):
        chosen,V2,Phi=prioritize(W,U,flags,limit);screened+=len(U);eligible+=len(chosen)
        # Check every eligible distinct direction in the current block. Stop as soon as exact certificate exists.
        for j in chosen:
            u=tuple(map(int,U[j]));v=F(int(V2[j]),2*int(Phi[j]));best=v if best is None else min(v,best)
            if u in tested:continue
            tested.add(u);w=C.search(u,limit)
            if w:return dict(witness=w,screened=screened,eligible=eligible,tested=len(tested),best_lower=str(best))
        if screened%131072<32768:print('ray progress',screened,eligible,len(tested),best,flush=True)
    return dict(witness=None,screened=screened,eligible=eligible,tested=len(tested),best_lower=str(best))

if __name__=='__main__':
    A=json.loads((P/'extension64.json').read_text());previous=json.loads((P/'multiplicity64.json').read_text())['results'];out=[]
    for i,a in enumerate(A[61:],62):
        Q=previous[i-1]['raw_q'] if i-1<len(previous) else list(map(str,raw(a,PRIMES[:6])[1]));print('case',i,'min',min(map(F,Q)),flush=True)
        v=solve(a,Q);d=dict(index=i,labels=a,raw_q=Q,**v);out.append(d);print(d,flush=True);(P/'large_ray_certificates.json').write_text(json.dumps(out,indent=1)+'\n')
