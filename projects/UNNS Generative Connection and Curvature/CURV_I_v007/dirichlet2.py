import sys,time
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
B=int(sys.argv[1]); dirs=[None,2,3,6]
t=time.time()
nd=np.zeros(B+1,dtype=np.int32)
for N in range(1,B+1): nd[N::N]+=1                      # tau(x)
back=np.zeros(B+1,dtype=np.int32)
m=2
while m*m<=B:
    back[m*m::m*m]+=1; m+=1
deg=(nd+back).astype(float)
rows=[];cols=[];lab=[]                                  # forward edges x->y  with x=N*g
xs=[];ys=[];Ns=[]
for N in range(1,B+1):
    x=np.arange(N,B+1,N)
    y=x//N*(N+1)**2
    k=y<=B
    xs.append(x[k]);ys.append(y[k]);Ns.append(np.full(k.sum(),N))
    if (N+1)**2>B and N>B//4: pass
x=np.concatenate(xs);y=np.concatenate(ys);Nn=np.concatenate(Ns)
print("edges",len(x),round(time.time()-t,1),flush=True)
out=[]
for d in dirs:
    if d is None: s=np.ones(len(x))
    else: s=np.where((x%d==0)&(y%d!=0),-1.0,1.0)
    A=sp.coo_matrix((np.concatenate([-s,-s]),(np.concatenate([x,y])-1,np.concatenate([y,x])-1)),shape=(B,B))
    L=(A+sp.diags(deg[1:])).tocsc()
    out.append(float(sla.eigsh(L,k=1,sigma=0.0,which='LM',return_eigenvectors=False)[0]))
print(B,[round(v,6) for v in out],round(time.time()-t,1))
