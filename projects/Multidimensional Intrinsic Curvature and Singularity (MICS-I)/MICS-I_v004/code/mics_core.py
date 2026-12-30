"""Shared routines: Fisher geometry of the Gibbs family of a finite configuration."""
import itertools, random
from fractions import Fraction as F
import mpmath as mp

def rank(rows):
    rows=[[F(x) for x in r] for r in rows]; rk=0; n=len(rows[0]) if rows else 0
    for c in range(n):
        p=next((i for i in range(rk,len(rows)) if rows[i][c]!=0),None)
        if p is None: continue
        rows[rk],rows[p]=rows[p],rows[rk]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]!=0:
                f=rows[i][c]/rows[rk][c]; rows[i]=[a-f*b for a,b in zip(rows[i],rows[rk])]
        rk+=1
    return rk

def solve(A,B):
    """exact solve A X = B (A square)."""
    n=len(A); M=[[F(x) for x in A[i]]+[F(x) for x in B[i]] for i in range(n)]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c]!=0); M[c],M[p]=M[p],M[c]
        M[c]=[x/M[c][c] for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return [r[n:] for r in M]

def affine_rank(W,idx):
    return rank([[W[i][k]-W[idx[0]][k] for k in range(len(W[0]))] for i in idx[1:]]) if len(idx)>1 else 0

def greedy_basis(W,order):
    B=[]
    for i in order:
        if affine_rank(W,B+[i])==len(B): B.append(i)
        if len(B)==len(W[0])+1: break
    return B

def lagrange(W,B):
    """e[k][j]: k-th barycentric coordinate of label j with respect to the basis B."""
    r=len(W[0]); A=[[1]*(r+1)]+[[W[b][k] for b in B] for k in range(r)]
    rhs=[[1]*len(W)]+[[W[j][k] for j in range(len(W))] for k in range(r)]
    return solve(A,rhs)

def relations(W):
    """basis of the relation space {a: sum a = 0, sum a w = 0} (integer entries)."""
    r=len(W[0]); B=greedy_basis(W,range(len(W))); e=lagrange(W,B); rels=[]
    for j in range(len(W)):
        if j in B: continue
        a=[F(0)]*len(W); a[j]=F(1)
        for k,b in enumerate(B): a[b]-=e[k][j]
        den=1
        from math import lcm
        for x in a: den=lcm(den,x.denominator)
        rels.append([int(x*den) for x in a])
    return rels

def law(W,kappa,theta):
    h=[mp.log(kappa[i])+mp.fsum(theta[k]*W[i][k] for k in range(len(theta))) for i in range(len(W))]
    m=max(h); x=[mp.exp(v-m) for v in h]; Z=mp.fsum(x); return [v/Z for v in x]

def moments(W,p):
    r=len(W[0]); n=range(len(W))
    mu=[mp.fsum(p[i]*W[i][k] for i in n) for k in range(r)]
    c=[[W[i][k]-mu[k] for k in range(r)] for i in n]
    g=mp.matrix(r,r)
    for a in range(r):
        for b in range(r): g[a,b]=mp.fsum(p[i]*c[i][a]*c[i][b] for i in n)
    T={}
    for t in itertools.combinations_with_replacement(range(r),3):
        v=mp.fsum(p[i]*c[i][t[0]]*c[i][t[1]]*c[i][t[2]] for i in n)
        for s in itertools.permutations(t): T[s]=v
    return g,T

def curvature_operator(W,p):
    """Curvature operator on 2-vectors in a g-orthonormal frame, from the third cumulants."""
    r=len(W[0]); g,T=moments(W,p); gi=g**-1
    L=mp.cholesky(g); E=(L**-1).T          # columns: orthonormal frame
    # third cumulant in the orthonormal frame
    T1={}
    for a in range(r):
        for b in range(r):
            for c in range(r):
                T1[a,b,c]=mp.fsum(E[i,a]*E[j,b]*E[k,c]*T[i,j,k] for i in range(r) for j in range(r) for k in range(r))
    pairs=list(itertools.combinations(range(r),2))
    R=mp.matrix(len(pairs),len(pairs))
    for I,(a,b) in enumerate(pairs):
        for J,(c,d) in enumerate(pairs):
            R[I,J]=mp.fsum(T1[a,c,q]*T1[b,d,q]-T1[a,d,q]*T1[b,c,q] for q in range(r))*(-1)/4
    return R,pairs,g

def opnorm(M):
    if M.rows==1: return abs(M[0,0])
    ev=mp.eigsy(M,eigvals_only=True); return max(abs(ev[i]) for i in range(len(ev)))

def levels(W,p):
    order=sorted(range(len(W)),key=lambda i:-p[i]); B=greedy_basis(W,order)
    return B,[p[b] for b in B]

# ---------- exact exponents for one relation: arrangement enumeration ----------
def facets(W):
    """label sets of the facets of conv W."""
    r=len(W[0]); out=set()
    for S in itertools.combinations(range(len(W)),r):
        if affine_rank(W,list(S))!=r-1: continue
        d=[[W[i][k]-W[S[0]][k] for k in range(r)] for i in S[1:]]
        nrm=[F((-1)**k)*det([[F(row[c]) for c in range(r) if c!=k] for row in d]) for k in range(r)]
        v=[sum(nrm[k]*(W[j][k]-W[S[0]][k]) for k in range(r)) for j in range(len(W))]
        if all(x<=0 for x in v) or all(x>=0 for x in v): out.add(frozenset(j for j,x in enumerate(v) if x==0))
    return out

def det(M):
    M=[r[:] for r in M]; n=len(M); d=F(1)
    for c in range(n):
        p=next((i for i in range(c,n) if M[i][c]!=0),None)
        if p is None: return F(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            f=M[i][c]/M[c][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return d

def arrangement_rays(W):
    r=len(W[0]); vec=set()
    for i,j in itertools.combinations(range(len(W)),2):
        v=tuple(W[i][k]-W[j][k] for k in range(r))
        from math import gcd
        g=gcd(*[abs(x) for x in v]); v=tuple(x//g for x in v)
        if next(x for x in v if x)<0: v=tuple(-x for x in v)
        vec.add(v)
    rays=set()
    for S in itertools.combinations(sorted(vec),r-1):
        if r>1 and rank(S)!=r-1: continue
        u=[(-1)**k*det([[F(row[c]) for c in range(r) if c!=k] for row in S]) for k in range(r)]
        from math import gcd
        g=gcd(*[abs(int(x)) for x in u]); u=tuple(int(x)//g for x in u)
        rays.add(u); rays.add(tuple(-x for x in u))
    return sorted(rays)

class RankOne:
    def __init__(self,W):
        self.W=W; self.r=len(W[0]); rel=relations(W); assert len(rel)==1; self.a=rel[0]
        self.facets=facets(W); self._minors={}
        self.M=[[sum(self.a[i]*W[i][k]*W[i][l] for i in range(len(W))) for l in range(self.r)] for k in range(self.r)]
    def minors(self,B):
        """index pairs ((k,l),(m,n)), 1..r, with a nonzero minor of M in the frame of B."""
        if B not in self._minors:
            e=lagrange(self.W,list(B)); r=self.r
            Mf=[[sum(self.a[j]*e[k][j]*e[l][j] for j in range(len(self.W))) for l in range(1,r+1)] for k in range(1,r+1)]
            pr=list(itertools.combinations(range(r),2))
            self._minors[B]=[((k+1,l+1),(m+1,n+1)) for k,l in pr for m,n in pr if Mf[k][m]*Mf[l][n]-Mf[k][n]*Mf[l][m]!=0]
        return self._minors[B]
    def data(self,u):
        W=self.W; h=[sum(u[k]*w[k] for k in range(self.r)) for w in W]; top=max(h); d=[top-x for x in h]
        B=tuple(greedy_basis(W,sorted(range(len(W)),key=lambda i:(d[i],i)))); db=[d[b] for b in B]
        mins=self.minors(B)
        rho=None
        if mins:
            dmu=max(d[j] for j in range(len(W)) if self.a[j])
            rho=max(F(db[k]+db[l]+db[m]+db[n],2) for (k,l),(m,n) in mins)-dmu
        V=F(sum(db[1:]),2)
        dstar=max(min(d[j] for j in range(len(W)) if j not in G) for G in self.facets)
        return rho,V,dstar
    def exponents(self):
        """(q*, Gamma*, rays attaining them); q*=None means bounded curvature."""
        q=None; G=F(0); uq=uG=None
        for u in arrangement_rays(self.W):
            rho,V,ds=self.data(u)
            if rho is None or rho<=0: continue
            if q is None or V/rho<q: q,uq=V/rho,u
            if 2*rho/ds>G: G,uG=2*rho/ds,u
        return q,G,uq,uG
