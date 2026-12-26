# Boundary-strata calculus: face-lattice power counting for integrals  I = int_P prod_j l_j(x)^(alpha-1) |W(x)| dx
# Case "near-parallelogram integral":  P={(A,B,C) in Delta^3 : D=B+C-A in Delta},  W=det(B-A,C-A)
import itertools, sys, json
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

def forms_parallelogram():
    # x=(a1,a2,b1,b2,c1,c2); returns list of (coef(6), const) for each of 12 forms
    def vec(i,val): v=[Fr(0)]*6; v[i]=val; return v
    def add(u,v): return [x+y for x,y in zip(u,v)]
    def sub(u,v): return [x-y for x,y in zip(u,v)]
    def neg(u): return [-x for x in u]
    zero=[Fr(0)]*6
    A=[vec(0,Fr(1)),vec(1,Fr(1))]; B=[vec(2,Fr(1)),vec(3,Fr(1))]; C=[vec(4,Fr(1)),vec(5,Fr(1))]
    forms=[]; names=[]
    def point_forms(P,name):
        out=[(P[0],Fr(0)),(P[1],Fr(0)),(neg(add(P[0],P[1])),Fr(1))]
        for k,f in enumerate(out): forms.append(f); names.append(name+str(k+1))
        return out
    point_forms(A,'a'); point_forms(B,'b'); point_forms(C,'c')
    D=[sub(add(B[0],C[0]),A[0]),sub(add(B[1],C[1]),A[1])]
    # d_k forms: coords of D (affine with constant 0 for k=1,2; d3=1-d1-d2)
    out=[(D[0],Fr(0)),(D[1],Fr(0)),(neg(add(D[0],D[1])),Fr(1))]
    for k,f in enumerate(out): forms.append(f); names.append('d'+str(k+1))
    return forms,names

def det_poly(x):
    a1,a2,b1,b2,c1,c2=x
    return (b1-a1)*(c2-a2)-(b2-a2)*(c1-a1)

def enumerate_faces(forms,dim):
    m=len(forms); F=np.array([[float(c) for c in f[0]] for f in forms]); c0=np.array([float(f[1]) for f in forms])
    verts=[]
    for S in itertools.combinations(range(m),dim):
        M=F[list(S)]
        if abs(np.linalg.det(M))<1e-12: continue
        x=np.linalg.solve(M,-c0[list(S)])
        if np.all(F@x+c0>=-1e-9):
            if not any(np.allclose(x,v,atol=1e-9) for v in verts): verts.append(x)
    V=np.array(verts)
    vals=F@V.T+c0[:,None]   # m x nv
    zero=np.abs(vals)<1e-9
    faces={}
    for r in range(0,m+1):
        for J in itertools.combinations(range(m),r):
            idx=np.where(np.all(zero[list(J)],axis=0))[0] if r>0 else np.arange(len(V))
            if len(idx)==0: continue
            N=frozenset(np.where(np.all(zero[:,idx],axis=1))[0])
            if N in faces: continue
            pts=V[idx]
            d=np.linalg.matrix_rank(pts[1:]-pts[0],tol=1e-9) if len(idx)>1 else 0
            faces[N]=(d,idx)
    return V,faces

def vanishing_order(x0,xint_list):
    best=None
    for xi in xint_list:
        y=[Fr(xi[i]).limit_denominator(10**6)-x0[i] for i in range(6)]
        # det(x0+t y) = c0 + c1 t + c2 t^2 ; compute exactly by evaluating at t=0,1,-1
        f=lambda t: det_poly([x0[i]+t*y[i] for i in range(6)])
        f0,fp,fm=f(Fr(0)),f(Fr(1)),f(Fr(-1))
        c0=f0; c2=(fp+fm)/2-f0; c1=(fp-fm)/2
        o=0 if c0!=0 else (1 if c1!=0 else (2 if c2!=0 else 99))
        best=o if best is None else min(best,o)
    return best

if __name__=='__main__':
    forms,names=forms_parallelogram()
    V,faces=enumerate_faces(forms,6)
    print("vertices:",len(V),"faces:",len(faces))
    rng=np.random.default_rng(0)
    # interior points of P: random convex combinations of vertices
    xints=[ (rng.dirichlet(np.ones(len(V)))@V) for _ in range(6)]
    res=[]
    for N,(d,idx) in faces.items():
        if len(N)==0: continue
        codim=6-d
        x0c=V[idx].mean(0); x0=[Fr(float(t)).limit_denominator(10**6) for t in x0c]
        # make x0 exactly satisfy N-forms=0: rationalised centroid of vertices may be slightly off; recompute exactly from rational vertices
        Vr=[[Fr(float(t)).limit_denominator(1000) for t in V[i]] for i in idx]
        x0=[sum(v[k] for v in Vr)/len(Vr) for k in range(6)]
        m=vanishing_order(x0,xints)
        thr=1-Fr(codim+m,len(N))
        res.append((float(thr),sorted(names[j] for j in N),d,codim,m))
    res.sort(reverse=True)
    print("top thresholds alpha_F = 1-(codim+m)/|N| :")
    for r in res[:12]: print(r)
    alpha_c=res[0][0]; print("alpha_c =",alpha_c)
    json.dump([[float(r[0]),r[1],int(r[2]),int(r[3]),int(r[4])] for r in res],open('faces_parallelogram.json','w'))
