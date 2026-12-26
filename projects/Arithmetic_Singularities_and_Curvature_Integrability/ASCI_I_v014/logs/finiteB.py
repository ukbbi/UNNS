# T90: Dirichlet-multinomial(B; alpha,alpha,alpha) four-point model: exact integer cofactors.
import numpy as np, json, math, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def sample(alpha,B,N):
    g=rng.gamma(alpha,size=(N,3)); p=g/g.sum(1,keepdims=True)
    n1=rng.binomial(B,np.clip(p[:,0],0,1))
    rest=B-n1; q=np.where(p[:,0]<1,p[:,1]/np.maximum(1-p[:,0],1e-300),0.0)
    n2=rng.binomial(rest,np.clip(q,0,1)); return n1.astype(np.int64),n2.astype(np.int64)
def stats(alpha,B,N,eps_list=(1e-2,1e-3)):
    X=[];Y=[]
    for i in range(4):
        x,y=sample(alpha,B,N); X.append(x);Y.append(y)
    def det(i,j,k): return (X[j]-X[i])*(Y[k]-Y[i])-(Y[j]-Y[i])*(X[k]-X[i])
    idx=[(1,2,3),(0,2,3),(0,1,3),(0,1,2)]
    a=np.stack([((-1)**i)*det(*idx[i]) for i in range(4)],1).astype(np.float64)
    deg=(a==0).any(1)
    # eta over opposite-sign pairs among nonzero entries
    eta=np.full(N,2.0)
    for i in range(4):
        for j in range(i+1,4):
            opp=(a[:,i]*a[:,j]<0)
            p=np.abs(a[:,i]);q=np.abs(a[:,j]); r=np.minimum(p,q)/np.maximum(np.maximum(p,q),1)
            eta=np.where(opp&(r<eta),r,eta)
    qm1=eta/(2*(1-eta))
    out={'deg':deg.mean()}
    for e in eps_list: out['F_%g'%e]=np.mean((~deg)&(qm1<=e))
    out['Fdeg_%g'%eps_list[0]]=np.mean(deg|(qm1<=eps_list[0]))
    out['Fdeg_%g'%eps_list[1]]=np.mean(deg|(qm1<=eps_list[1]))
    return out
res={}
for alpha in (0.2,0.25,1/3,0.5,1.0,2.0):
    for B in (10,30,100,300,1000,3000):
        N=4_000_000
        s=stats(alpha,B,N); res['%g_%d'%(alpha,B)]=s
        print("alpha=%.4f B=%5d  P(deg)=%.5f  P(deg or q*-1<=1e-2)=%.5f  P(deg or q*-1<=1e-3)=%.5f"%(alpha,B,s['deg'],s['Fdeg_0.01'],s['Fdeg_0.001']),flush=True)
json.dump(res,open('finiteB.json','w'),indent=1)
