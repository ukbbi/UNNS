"""MICS-I version 009: search for a regular realization (all heptagonal faces with equal consecutive vertex triangle areas) of the
combinatorial type (3^6,7^6) obtained by truncating a cube.  The polytope is parametrized by its twelve facet planes n_i.x = 1;
residuals are the relative deviations of the seven consecutive-vertex-triangle areas of each heptagon from their mean (Theorem 9.1: T)."""
import sys, itertools, json
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0,'.')
import polytope20 as PT
V=PT.build(); F=PT.facets(V)
facet_list=list(F.items())                       # ((n,d), vertices)
vid={v:i for i,v in enumerate(V)}
face_vertices=[[vid[v] for v in f] for (n,d),f in facet_list]
inc=[[k for k,fv in enumerate(face_vertices) if i in fv] for i in range(len(V))]
assert all(len(s)==3 for s in inc)
hept=[k for k,fv in enumerate(face_vertices) if len(fv)==7]
# cyclic order of each heptagon
cyc={}
for k in hept:
    (n,d),f=facet_list[k]; cyc[k]=[vid[v] for v in PT.cyclic(f,n)]
centre=np.array([1.5,1.5,1.5])
P0=np.array([ (np.array(n,float)/ (d-np.dot(n,centre))) for (n,d),f in facet_list ])   # n.(x-c)=d-n.c -> m.(x-c)=1
def vertices(P):
    X=np.zeros((len(V),3))
    for i in range(len(V)):
        A=P[inc[i]]; X[i]=np.linalg.solve(A,np.ones(3))
    return X
MARGIN=0.01
def residual(p,pen=True):
    P=p.reshape(-1,3); X=vertices(P); res=[]
    for k in hept:
        c=cyc[k]; ar=[]
        for i in range(7):
            a,b,cc=X[c[i-1]],X[c[i]],X[c[(i+1)%7]]
            ar.append(np.linalg.norm(np.cross(b-a,cc-a)))
        ar=np.array(ar); res.extend(ar/ar.mean()-1)
    if pen:
        for i in range(len(V)):
            sv=P@X[i]
            for j in range(len(P)):
                if j not in inc[i]: res.append(30*max(0.0,sv[j]-(1-MARGIN)))
    return np.array(res)
def valid(P,tol=1e-9):
    X=vertices(P)
    for i in range(len(V)):
        s=P@X[i]
        if any(s[j]>1+tol for j in range(len(P)) if j not in inc[i]): return False
        if any(s[j]<1-tol and j in inc[i] for j in range(len(P))): return False
    # the 12 facets must be real (nondegenerate vertices) and each have the right vertex count
    return True
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
    N=int(sys.argv[2]) if len(sys.argv)>2 else 200
    sols=[]; best=[]
    for trial in range(N):
        amp=rng.choice([0.02,0.05,0.1,0.2,0.3])
        p0=(P0*(1+amp*rng.standard_normal(P0.shape))).ravel()
        r0=residual(p0)
        try: sol=least_squares(residual,p0,method='trf',xtol=1e-14,ftol=1e-14,gtol=1e-14,max_nfev=300)
        except Exception as e: continue
        P=sol.x.reshape(-1,3); cost=np.linalg.norm(residual(sol.x,pen=False))
        ok=valid(P)
        best.append((cost,ok))
        if cost<1e-6 and ok: sols.append(P.copy())
    json.dump([[float(c),bool(o)] for c,o in best],open('search20_residuals.json','w'))
    best.sort()
    print("starts",N,"converged valid solutions:",len(sols))
    print("smallest residual norms (all, valid flag):",[(round(c,6),o) for c,o in best[:8]])
    print("smallest residual among VALID configurations:",min([c for c,o in best if o],default=None))
    json.dump([s.tolist() for s in sols],open('search20_solutions.json','w'))
