import json, numpy as np, itertools, sys
from corner import *
cl=load()
def table(c):
    V,_=reduce_basis(c['V']); P=np.array([[1,x,y] for x,y in V],float)
    lam={1:np.array([-1.,-1.]),3:np.array([1.,0.]),5:np.array([0.,1.])}
    forms=np.zeros((7,3,6))     # forms[j][k_index] 6-vector
    for j in range(7):
        for ki,k in enumerate((1,3,5)):
            forms[j,ki]=np.kron(P[j],lam[k])
    opts=[[],[0],[1],[2],[0,1],[0,2],[1,2]]
    pairs={}
    allpat=list(itertools.product(range(7),repeat=7))
    arr=np.array(allpat,dtype=np.int8)
    chunk=60000
    for i0 in range(0,len(arr),chunk):
        a=arr[i0:i0+chunk]; n=len(a)
        M=np.zeros((n,14,6)); m=np.zeros(n,int)
        for j in range(7):
            for oi,o in enumerate(opts):
                sel=np.nonzero(a[:,j]==oi)[0]
                for t,ki in enumerate(o):
                    M[sel,2*j+t]=forms[j,ki]
                m[sel]+=len(o)
        r=np.linalg.matrix_rank(M)
        for mm,rr in set(zip(m.tolist(),r.tolist())): pairs[(mm,rr)]=pairs.get((mm,rr),0)+int(((m==mm)&(r==rr)).sum())
    return pairs
if __name__=="__main__":
    idx=int(sys.argv[1]); pr=table(cl[idx])
    json.dump({f"{k[0]},{k[1]}":v for k,v in pr.items()},open(f'logs/mr_class{idx}.json','w'))
    print(sorted(pr)); print(len(pr), sum(pr.values()))
