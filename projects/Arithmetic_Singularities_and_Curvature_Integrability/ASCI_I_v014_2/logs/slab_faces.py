# Exact check of the exponents on ALL faces of the slab polytopes K = Pi_{sigma tau} (rationals only).
# Y in R^12 >= 0, letter equations, sum Y_D = 1, 0 <= sigma1*s <= 1/4, 0 <= sigma2*t <= 1/4.
import itertools, random
from fractions import Fraction as F
def rref(M):
    M=[r[:] for r in M]; piv=[]; r=0; n=len(M[0])
    for c in range(n):
        p=next((i for i in range(r,len(M)) if M[i][c]),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; M[r]=[a/M[r][c] for a in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
    return M,piv
def rank(M): return len(rref(M)[1]) if M else 0
idx=lambda p,k:3*p+k          # p = A,B,C,D
def row(coeffs): r=[F(0)]*12; [r.__setitem__(i,F(v)) for i,v in coeffs]; return r
EQ=[row([(idx(0,k),1),(idx(3,k),1),(idx(1,k),-1),(idx(2,k),-1)]) for k in range(3)]+[row([(idx(3,k),1) for k in range(3)])]
RHS=[F(0)]*3+[F(1)]
def ineqs(s1,s2):            # list of (a, b) meaning a.y >= b
    L=[(row([(i,1)]),F(0)) for i in range(12)]
    for p,sg in ((1,s1),(2,s2)):
        v=row([(idx(p,k),sg) for k in range(3)])     # sg*(sum Y_p - 1)
        L.append((v,F(sg)))
        L.append(([-a for a in v],-F(sg)-F(1,4)))
    return L
def det3(x):
    A,B,C=x[0:3],x[3:6],x[6:9]
    return A[0]*(B[1]*C[2]-B[2]*C[1])-B[0]*(A[1]*C[2]-A[2]*C[1])+C[0]*(A[1]*B[2]-A[2]*B[1])
def vertices(L):
    V=set()
    for T in itertools.combinations(range(len(L)),8):
        M=[e+[b] for e,b in zip(EQ,RHS)]+[L[i][0]+[L[i][1]] for i in T]
        R,piv=rref(M)
        if len(piv)!=12 or 12 in piv: continue
        y=[R[i][12] for i in range(12)]
        if all(sum(a*c for a,c in zip(v,y))>=b for v,b in L): V.add(tuple(y))
    return sorted(V)
def check(s1,s2,seed=1):
    rng=random.Random(seed); L=ineqs(s1,s2); V=vertices(L)
    tight=[frozenset(i for i,(a,b) in enumerate(L) if sum(x*c for x,c in zip(a,v))==b) for v in V]
    on={i:frozenset(j for j in range(len(V)) if i in tight[j]) for i in range(len(L))}
    faces={frozenset(range(len(V)))}; front=list(faces)
    while front:
        f=front.pop()
        for i in on:
            g=f&on[i]
            if g and g not in faces: faces.add(g); front.append(g)
    T=[[a-b for a,b in zip(v,V[0])] for v in V]
    bad=[]; nP=0
    dK=rank([t[:] for t in T])
    for f in faces:
        vs=sorted(f)
        if len(vs)==len(V): continue
        dim=rank([[a-b for a,b in zip(V[i],V[vs[0]])] for i in vs[1:]]) if len(vs)>1 else 0
        x0=[sum(V[i][k]*w for i,w in zip(vs,W))/sum(W) for W in [[F(rng.randint(1,97)) for _ in vs]] for k in range(12)]
        N=sum(1 for k in range(12) if x0[k]==0)
        m=99
        for _ in range(4):
            c=[rng.randint(-50,50) for _ in V]; d=[sum(ci*t[k] for ci,t in zip(c,T)) for k in range(12)]
            f0,f1,f2,f3=[det3([a+l*b for a,b in zip(x0,d)]) for l in (0,1,2,3)]
            d1=f1-f0; d2=f2-2*f1+f0; d3=f3-3*f2+3*f1-f0
            co=(f0,d1-d2/2+d3/3,d2/2-d3/2,d3/6)
            m=min(m,next((k for k,a in enumerate(co) if a),99))
        val=(dK-dim)+m-N                 # E = val + sum_{N} alpha_k
        inP=all(sum(x0[idx(p,k)] for k in range(3))==1 for p in (1,2))
        if inP:
            nP+=1
            # on faces of the central fibre E = 2 + e_P; need val >= 1 (i.e. e_P - sum alpha >= -1)
            if val<1 or (val==1 and m!=1 and dim==0): bad.append((dim,N,m,val))
        else:
            if val<0 or (N==0 and dK-dim<=0): bad.append((dim,N,m,val))
    vals={}
    for f in faces: pass
    return dict(dim=dK,vertices=len(V),faces=len(faces),faces_in_P=nP,violations=len(bad),examples=bad[:4])
if __name__=='__main__':
    for s1,s2 in ((1,1),(1,-1),(-1,1),(-1,-1)): print(s1,s2,check(s1,s2),flush=True)
