"""Exact curvature exponents of finite exponential families with any number of affine relations.

All quantities are computed in rational arithmetic.  Conventions:
  W        list of m distinct points of rank r (the labels),   kappa  positive weights
  d        levels  d_i = max_j <u,w_j> - <u,w_i>              B      greedy affine basis (lowest levels first)
  rho(u)   exponential order of |R - 1/4| on translated rays  V(u)   half the sum of the basis levels
  Phi(u)   single-label bound  max_y (sigma1 + sigma2 - d_y)
"""
import itertools
from fractions import Fraction as F
from math import gcd

def det(M):
    M=[list(map(F,r)) for r in M]; n=len(M); d=F(1)
    for c in range(n):
        p=next((i for i in range(c,n) if M[i][c]),None)
        if p is None: return F(0)
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            if M[i][c]:
                f=M[i][c]/M[c][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return d

def inverse(M):
    n=len(M); A=[list(map(F,M[i]))+[F(int(i==j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p=next(i for i in range(c,n) if A[i][c]); A[c],A[p]=A[p],A[c]
        A[c]=[a/A[c][c] for a in A[c]]
        for i in range(n):
            if i!=c and A[i][c]:
                f=A[i][c]; A[i]=[a-f*b for a,b in zip(A[i],A[c])]
    return [r[n:] for r in A]

def rank(rows):
    M=[list(map(F,r)) for r in rows]; k=0
    if not M: return 0
    for c in range(len(M[0])):
        p=next((i for i in range(k,len(M)) if M[i][c]),None)
        if p is None: continue
        M[k],M[p]=M[p],M[k]
        for i in range(k+1,len(M)):
            if M[i][c]:
                f=M[i][c]/M[k][c]; M[i]=[a-f*b for a,b in zip(M[i],M[k])]
        k+=1
    return k

class Config:
    def __init__(self,W,kappa=None):
        self.W=[list(map(F,w)) for w in W]; self.m=len(W); self.r=len(W[0])
        self.k=[F(1)]*self.m if kappa is None else [F(a) for a in kappa]
        r=self.r
        assert rank([[1]+w for w in self.W])==r+1
        self.J=[]
        for J in itertools.combinations(range(self.m),r+2):
            A=[[1]+self.W[i] for i in J]
            a=[(-1)**t*det([A[s] for s in range(r+2) if s!=t]) for t in range(r+2)]
            if any(a): self.J.append((J,dict(zip(J,a))))
        self.pairs=list(itertools.combinations(range(r),2))
        self.cache={}
    def frame(self,B):
        """e[j][k] : barycentric coordinate k=1..r of point j in the basis B."""
        inv=inverse([[1]+self.W[b] for b in B])   # rows: 1,w_b
        out=[]
        for w in self.W:
            v=[F(1)]+w
            c=[sum(v[s]*inv[s][t] for s in range(self.r+1)) for t in range(self.r+1)]
            out.append(c[1:])
        return out
    def numerators(self,B):
        """for every component (P,Q) the dict  J-sum W -> nonzero coefficient; also the uncombined supports."""
        key=tuple(B)
        if key in self.cache: return self.cache[key]
        e=self.frame(B); r=self.r
        comp={}; raw={}
        for J,a in self.J:
            M=[[sum(a[j]*e[j][s]*e[j][t] for j in J) for t in range(r)] for s in range(r)]
            W=tuple(sum(self.W[j][c] for j in J) for c in range(r))
            kJ=F(1)
            for j in J: kJ*=self.k[j]
            for P,(k,l) in enumerate(self.pairs):
                for Q in range(P,len(self.pairs)):
                    x,y=self.pairs[Q]
                    v=M[k][x]*M[l][y]-M[k][y]*M[l][x]
                    if v:
                        d=comp.setdefault((P,Q),{}); d[W]=d.get(W,0)+kJ*v
                        raw.setdefault((P,Q),set()).add(W)
        comp={c:{W:v for W,v in d.items() if v} for c,d in comp.items()}
        self.cache[key]=(comp,raw); return comp,raw
    def data(self,u):
        """levels d, greedy basis, h_max for a direction u."""
        h=[sum(a*b for a,b in zip(w,u)) for w in self.W]; top=max(h); d=[top-v for v in h]
        B=[]
        for i in sorted(range(self.m),key=lambda i:(d[i],i)):
            if rank([[1]+self.W[b] for b in B+[i]])==len(B)+1: B.append(i)
            if len(B)==self.r+1: break
        return h,top,d,B
    def rho(self,u,combined=True):
        h,top,d,B=self.data(u); comp,raw=self.numerators(B)
        dB=sum(d[b] for b in B); delta=[d[b] for b in B[1:]]
        best=None
        for (P,Q),terms in comp.items():
            keys=terms.keys() if combined else raw[(P,Q)]
            if not keys: continue
            lead=max(sum(a*b for a,b in zip(W,u)) for W in keys)
            mu=(self.r+2)*top-lead-dB        # smallest d(J)-d(B) present
            val=F(1,2)*sum(delta[s] for s in self.pairs[P]+self.pairs[Q])-mu
            if best is None or val>best: best=val
        return best
    def V(self,u):
        h,top,d,B=self.data(u); return sum(d[b] for b in B)/2
    def facets(self):
        if not hasattr(self,"_F"):
            r=self.r; out=set()
            for S in itertools.combinations(range(self.m),r):
                base=self.W[S[0]]
                E=[[a-b for a,b in zip(self.W[i],base)] for i in S[1:]]
                side=[det(E+[[a-b for a,b in zip(x,base)]]) for x in self.W]
                if any(side) and (all(s>=0 for s in side) or all(s<=0 for s in side)):
                    out.add(frozenset(i for i,s in enumerate(side) if s==0))
            self._F=list(out)
        return self._F
    def delta_boundary(self,u):
        h,top,d,B=self.data(u)
        return max(min(d[i] for i in range(self.m) if i not in f) for f in self.facets())
    def rays(self):
        if hasattr(self,"_rays"): return self._rays
        r=self.r
        diffs=[]; seen=set()
        for i,j in itertools.combinations(range(self.m),2):
            v=[a-b for a,b in zip(self.W[i],self.W[j])]
            p=next(x for x in v if x); key=tuple(x/p for x in v)
            if key not in seen: seen.add(key); diffs.append(list(key))
        out=set()
        for S in itertools.combinations(diffs,r-1):
            u=[(-1)**t*det([[row[c] for c in range(r) if c!=t] for row in S]) if r>1 else F(1) for t in range(r)]
            if not any(u): continue
            s=max(abs(x) for x in u); u=tuple(x/s for x in u)
            out.add(u); out.add(tuple(-x for x in u))
        self._rays=list(out); return self._rays
    def exponents(self,combined=True):
        q=None; G=F(0); uq=uG=None
        for u in self.rays():
            rho=self.rho(u,combined)
            if rho is None or rho<=0: continue
            v=self.V(u)/rho; g=2*rho/self.delta_boundary(u)
            if q is None or v<q: q,uq=v,u
            if g>G: G,uG=g,u
        return q,G,uq,uG

    # ---------------- single-label bound ----------------
    def label_data(self,u):
        """for every non-basis label y: (y, sigma1, sigma2, d_y, support levels, coordinates)."""
        h,top,d,B=self.data(u); e=self.frame(B); lv=[d[b] for b in B]
        out=[]
        for y in range(self.m):
            if y in B: continue
            ey=[1-sum(e[y])]+e[y]
            S=[k for k in range(self.r+1) if ey[k]]
            s=sorted((lv[k] for k in S),reverse=True)
            out.append((y,s[0],s[1],d[y],[(k,lv[k]) for k in S],ey))
        return out
    def Phi(self,u):
        return max(s1+s2-dy for _,s1,s2,dy,_,_ in self.label_data(u))
    def regular_maximiser(self,u):
        """is Phi attained by a label whose two highest basis labels have coordinates not summing to 1?"""
        phi=self.Phi(u)
        for y,s1,s2,dy,S,ey in self.label_data(u):
            if s1+s2-dy!=phi: continue
            idx=[(k,l) for k,l in itertools.combinations([k for k,_ in S if k],2)]
            lv=dict(S)
            for k,l in idx:
                if sorted((lv[k],lv[l]),reverse=True)==[s1,s2] and ey[k]+ey[l]!=1: return True
        return False
    def circuits_rank(self):
        """largest rank of a circuit form; 1 means every circuit is a collinear triple."""
        return max(sum(1 for v in a.values() if v)-2 for _,a in self.J)
    def pyramid(self,J):
        return Config([self.W[j] for j in J],[self.k[j] for j in J])
