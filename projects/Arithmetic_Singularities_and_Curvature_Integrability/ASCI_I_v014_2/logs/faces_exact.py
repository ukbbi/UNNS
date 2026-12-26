# Exact face enumeration of P = {(A,B,C,D) in simplex^4 : A+D=B+C} (integer/rational arithmetic only)
import itertools, random, collections, sys
from fractions import Fraction as F
pure=lambda a,b,c,d: tuple(int(k==p) for p in (a,b,c,d) for k in range(3))   # 12-vector (A,B,C,D)
V=sorted({pure(k,k,l,l) for k in range(3) for l in range(3)} | {pure(k,l,k,l) for k in range(3) for l in range(3)})
supp=[frozenset(i for i in range(12) if v[i]) for v in V]
def rank(rows):
    M=[[F(x) for x in r] for r in rows]; r=0; n=len(M[0]) if M else 0
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(r+1,len(M)):
            if M[i][c]:
                f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
faces={}
for mask in range(1,1<<12):
    E=frozenset(i for i in range(12) if mask>>i&1)
    vs=[i for i in range(len(V)) if supp[i]<=E]
    if vs and frozenset().union(*[supp[i] for i in vs])==E: faces[E]=vs
def det3(x):
    A,B,C=x[0:3],x[3:6],x[6:9]
    return (A[0]*(B[1]*C[2]-B[2]*C[1])-B[0]*(A[1]*C[2]-A[2]*C[1])+C[0]*(A[1]*B[2]-A[2]*B[1]))
def order(vs,rng,trials=6):
    """exact order of vanishing of det(A,B,C) along the face, directions in the tangent space of P"""
    best=99
    T=[[a-b for a,b in zip(V[i],V[0])] for i in range(len(V))]
    for _ in range(trials):
        w=[rng.randint(1,97) for _ in vs]; s=sum(w)
        x0=[sum(F(wi,s)*V[i][k] for wi,i in zip(w,vs)) for k in range(12)]
        c=[rng.randint(-50,50) for _ in V]
        d=[sum(ci*t[k] for ci,t in zip(c,T)) for k in range(12)]
        vals=[det3([a+l*b for a,b in zip(x0,d)]) for l in (0,1,2,3)]   # cubic in l
        # Newton forward differences -> monomial coefficients
        f0,f1,f2,f3=vals
        a0=f0; d1=f1-f0; d2=f2-2*f1+f0; d3=f3-3*f2+3*f1-f0
        a3=d3/F(6); a2=d2/F(2)-d3/F(2); a1=d1-d2/F(2)+d3/F(3)
        for k,a in enumerate((a0,a1,a2,a3)):
            if a: best=min(best,k); break
    return best
def cycle_data(E):
    # bipartite graph points{0..3} - letters{4,5,6}
    par=list(range(7))
    def fd(u):
        while par[u]!=u: par[u]=par[par[u]]; u=par[u]
        return u
    letters=set()
    for e in E:
        p,k=divmod(e,3); letters.add(k); par[fd(p)]=fd(4+k)
    comps=len({fd(p) for p in range(4)})
    return len(letters),comps
if __name__=='__main__':
    rng=random.Random(1)
    P=frozenset(range(12))
    res=[]
    bad=0
    for E,vs in faces.items():
        dim=rank([[a-b for a,b in zip(V[i],V[vs[0]])] for i in vs]) if len(vs)>1 else 0
        vL,cp=cycle_data(E)
        if dim!=len(E)-(4+vL)+cp: bad+=1
        if E==P: continue
        m=order(vs,rng)
        x=[sum(V[i][k] for i in vs) for k in range(12)]
        r=max(rank([[F(sum((rng.randint(1,97))*V[i][k] for i in vs)) for k in range(3*p,3*p+3)] for p in range(3)]),1)
        N=12-len(E); c=6-dim
        res.append((E,dim,c,m,N,vL,cp))
    print("vertices",len(V),"faces incl P",len(faces),"proper",len(res),"dimension-formula failures",bad)
    thr=collections.Counter(F(1)-F(c+m,N) for E,dim,c,m,N,vL,cp in res)
    print("thresholds",{str(k):v for k,v in sorted(thr.items())})
    print("m - (3-rank) distribution / (vL,comps):",collections.Counter((vL,cp,m) for *_,m,N,vL,cp in [(r[0],r[1],r[2],r[3],r[4],r[5],r[6]) for r in res]))
    crit=[r for r in res if r[2]+r[3]-r[4]<0]
    print("faces with c+m-|N|<0:",len(crit),collections.Counter((r[1],r[2]+r[3]-r[4],r[4]) for r in crit))
