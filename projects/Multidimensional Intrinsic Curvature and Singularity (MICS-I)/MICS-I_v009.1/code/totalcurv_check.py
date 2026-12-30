"""MICS-I version 009.1: numerical check of  int K dA = (4-n) pi/2  for planar exponential families on n points in strictly convex position."""
import numpy as np, sys
def total_curv(P,logk,L=60.0,N=1201):
    P=np.array(P,float); n=len(P); xs=np.linspace(-L,L,N); h=xs[1]-xs[0]
    T1,T2=np.meshgrid(xs,xs,indexing='ij'); th=np.stack([T1.ravel(),T2.ravel()],1)
    a=th@P.T+np.array(logk)[None,:]; a-=a.max(1,keepdims=True); p=np.exp(a); p/=p.sum(1,keepdims=True)
    mu=p@P; D=P[None,:,:]-mu[:,None,:]                       # centred statistics
    g=np.einsum('ni,nia,nib->nab',p,D,D); 
    T=np.einsum('ni,nia,nib,nic->nabc',p,D,D,D)
    det=g[:,0,0]*g[:,1,1]-g[:,0,1]**2
    ginv=np.empty_like(g); ginv[:,0,0]=g[:,1,1]/det; ginv[:,1,1]=g[:,0,0]/det; ginv[:,0,1]=ginv[:,1,0]=-g[:,0,1]/det
    # R_{1212} = -(1/4) g^{mn} (T_{11m}T_{22n} - T_{12m}T_{12n})   (sign fixed by the simplex test)
    Rm=-0.25*(np.einsum('nmq,nm,nq->n',ginv,T[:,0,0,:],T[:,1,1,:])-np.einsum('nmq,nm,nq->n',ginv,T[:,0,1,:],T[:,0,1,:]))
    K=Rm/det
    ok=det>1e-300
    return K, np.sqrt(np.where(ok,det,0))*h*h, ok
def total(P,logk,L,h):
    N=int(round(2*L/h))+1; K,dA,ok=total_curv(P,logk,L=L,N=N); m=ok&np.isfinite(K)&(np.abs(K)<1e3)
    return float(np.sum((K*dA)[m])),float(dA[m].sum())
if __name__=="__main__":
    import json, math
    rng=np.random.default_rng(7); out={}
    for name,P in (("triangle",[(0,0),(1,0),(0,1)]),("square",[(0,0),(1,0),(1,1),(0,1)]),
                   ("pentagon",[(math.cos(2*math.pi*k/5)*3,math.sin(2*math.pi*k/5)*3) for k in range(5)]),
                   ("hexagon",[(math.cos(2*math.pi*k/6)*3,math.sin(2*math.pi*k/6)*3) for k in range(6)]),
                   ("irregular quadrilateral",[(0,0),(3,0),(4,2),(1,3)]),("irregular pentagon",[(0,0),(4,0),(5,2),(2,5),(-1,3)])):
        lk=list(rng.normal(size=len(P)))
        rows=[]
        for L,h in ((10,0.05),(20,0.05),(30,0.05)):
            t,a=total(P,lk,L,h); rows.append((L,t,a))
        n=len(P); out[name]=dict(n=n,expected=(4-n)*math.pi/2,rows=rows)
        print(name,"expected",round((4-n)*math.pi/2,4),[(L,round(t,4),round(a,3)) for L,t,a in rows],flush=True)
    json.dump(out,open('../data/totalcurv_out.json','w'),indent=1)
