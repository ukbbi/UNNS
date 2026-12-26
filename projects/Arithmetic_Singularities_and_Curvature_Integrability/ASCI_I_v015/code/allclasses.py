import json, numpy as np, sys, math, time
from multiprocessing import Pool
from corner import *
import scorner
def lam12(V):
    R,D,w=rows(V,400)
    # first minimum width and second independent
    order=np.argsort(w); l1=w[order[0]]; r1=R[order[0]]
    for i in order[1:]:
        if R[i,0]*r1[1]-R[i,1]*r1[0]!=0: return int(l1),int(w[i])
    return int(l1),None
def work(args):
    idx,c,alphas=args
    V,_=reduce_basis(c['V'])
    W=400; l1=l2=None
    for W0 in (400,1600,6400,25600,102400,409600,1638400):
        R,D,w=rows(V,W0)
        if len(R)>=2:
            order=np.argsort(w); l1=int(w[order[0]]); r1=R[order[0]]
            for i in order[1:]:
                if R[i,0]*r1[1]-R[i,1]*r1[0]!=0: l2=int(w[i]); break
            if l2: break
    if l2 is None: return dict(idx=idx,D=c['D'],minH=c['minH'],fail=True)
    W=max(200,12*l2)
    out=dict(idx=idx,D=c['D'],minH=c['minH'],l1=l1,l2=l2,W=W,nrows=None,S={})
    for al in alphas:
        S,U,Ut,Sp,n,K=scorner.Sc(c['V'],c['a'],al,W)
        out['S'][str(al)]=dict(S=S,U=Ut,Spar=Sp)
        out['nrows']=n
    return out
if __name__=="__main__":
    cl=load(); alphas=[float(x) for x in sys.argv[2:]]; n=int(sys.argv[1])
    t=time.time()
    with Pool(2) as p:
        res=[]
        for r in p.imap(work,[(i,cl[i],alphas) for i in range(min(n,len(cl)))],chunksize=2):
            res.append(r)
            if len(res)%20==0: print(len(res),time.time()-t,flush=True); json.dump(res,open('logs/allclasses.json','w'))
    json.dump(res,open('logs/allclasses.json','w'))
