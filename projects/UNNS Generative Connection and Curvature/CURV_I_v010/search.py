import itertools, sys, math
from fractions import Fraction
import numpy as np
def smooth_pairs(P, bound):
    nums=[1]
    for p in P:
        new=[]
        for n in nums:
            m=n
            while m<=bound: new.append(m); m*=p
        nums=new
    S=set(nums)
    return sorted(N for N in S if N+1 in S)
def vec(N,P):
    v=[]
    for p in P:
        a=0;m=N
        while m%p==0: m//=p;a+=1
        b=0;m=N+1
        while m%p==0: m//=p;b+=1
        v.append(2*b-a)
    return tuple(v)
def analyse(P,bound):
    labs=smooth_pairs(P,bound); V={N:np.array(vec(N,P),float) for N in labs}
    res=[]
    n=len(labs)
    for a,b,c,d in itertools.combinations(labs,4):
        M=np.array([V[b]-V[a],V[c]-V[a],V[d]-V[a]])
        if np.linalg.matrix_rank(M)!=2: continue
        # circuit: all 3-subsets of 4 points non-collinear
        ok=True
        for tri in itertools.combinations((a,b,c,d),3):
            if np.linalg.matrix_rank(np.array([V[tri[1]]-V[tri[0]],V[tri[2]]-V[tri[0]]]))<2: ok=False
        if not ok: continue
        # affine relation: solve sum c_i =0, sum c_i V_i =0
        A=np.vstack([np.ones(4),np.array([V[a],V[b],V[c],V[d]]).T])
        u,s,vt=np.linalg.svd(A); cc=vt[-1]; cc=cc/cc[np.argmax(np.abs(cc))]
        res.append(((a,b,c,d),cc))
    return labs,res
if __name__=="__main__":
    P=[int(x) for x in sys.argv[1].split(',')]; bound=int(float(sys.argv[2]))
    labs,res=analyse(P,bound)
    print(len(labs),"labels",labs[:40])
    kinds={"convex":0,"interior":0}
    for q,c in res:
        kinds["convex" if np.prod(c)>0 else "interior"]+=1
    print(len(res),kinds)
    for q,c in res[:25]: print(q,np.round(c/np.min(np.abs(c)),3))
