"""Weight-independent lower certificate for curvature growth from a surviving support group.
Integer Bareiss cofactors and barycentric coordinates; signs of 2x2 minors determine
whether positive-weight terms of a support group can cancel. No full fan or Config.J required.
"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement,product
from math import lcm
from pathlib import Path
import json
from mics2_core import rank,inverse
from labels import points
from uns_labels import PRIMES
P=Path(__file__).resolve().parent

def determinant(A):
    A=[list(map(int,a)) for a in A];n=len(A);sign=1;D=1
    for k in range(n-1):
        i=next((i for i in range(k,n) if A[i][k]),None)
        if i is None:return 0
        if i!=k:A[k],A[i]=A[i],A[k];sign=-sign
        piv=A[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):A[i][j]=(A[i][j]*piv-A[i][k]*A[k][j])//D
            A[i][k]=0
        D=piv
    return sign*A[-1][-1]

class Universal:
    def __init__(self,W):
        self.W=W;self.r=len(W[0]);self.A=[[1,*w] for w in W];self.groups=defaultdict(list);self.cof={};self.cache={};self.pairs=list(combinations(range(self.r),2))
        for J in combinations(range(len(W)),self.r+2):
            s=tuple(sum(W[j][k] for j in J) for k in range(self.r));self.groups[s].append(J)
    def _M(self,B,J):
        key=tuple(B),J
        if key in self.cache:return self.cache[key]
        if J not in self.cof:
            M=[self.A[j] for j in J];self.cof[J]=[(-1)**i*determinant(M[:i]+M[i+1:]) for i in range(len(J))]
        a=self.cof[J]
        inv=inverse([self.A[j] for j in B]); E=[[sum(x*inv[s][t] for s,x in enumerate(row)) for t in range(1,self.r+1)] for row in self.A]
        d=lcm(*(x.denominator for row in E for x in row)); E=[[int(x*d) for x in row] for row in E]
        M=[[sum(a[i]*E[j][k]*E[j][l] for i,j in enumerate(J)) for l in range(self.r)] for k in range(self.r)]
        self.cache[key]=M;return M
    def search(self,u,limit):
        r=self.r;W=self.W;h=[sum(x*y for x,y in zip(w,u)) for w in W];top=max(h);d=[top-x for x in h];B=[]
        for i in sorted(range(len(W)),key=lambda i:(d[i],i)):
            if rank([self.A[j] for j in B+[i]])==len(B)+1:B.append(i)
            if len(B)==r+1:break
        dB=sum(d[j] for j in B);V=dB/2 if isinstance(dB,F) else F(dB,2);delta=[d[j] for j in B[1:]]
        ps=sorted([(F(sum(delta[i] for i in p+q),2),p,q) for p,q in combinations_with_replacement(self.pairs,2)],reverse=True)
        # ordered by mu = d(J)-d(B), independent of chosen support representative
        for s,Js in sorted(self.groups.items(),key=lambda kv: -sum(x*y for x,y in zip(kv[0],u))):
            mu=(r+2)*top-sum(x*y for x,y in zip(s,u))-dB
            if ps[0][0]-mu<=V/limit:break
            for half,p,q in ps:
                rho=half-mu
                if rho<=V/limit:break
                x,y=p;z,w=q;signs=[]
                for J in Js:
                    M=self._M(B,J);v=M[x][z]*M[y][w]-M[x][w]*M[y][z]
                    if v:signs.append(1 if v>0 else -1)
                if signs and len(set(signs))==1:
                    return dict(u=list(map(str,u)),V=str(V),rho_lower=str(rho),q_upper=str(V/rho),basis=B,support=list(s),component=[p,q],same_sign_terms=len(signs),support_group_size=len(Js))
        return None

def solve(A,pr,Q,preferred=None):
    W=points(A,pr);c=Universal(W);lim=min(map(F,Q));r=len(W[0]);U=[]
    if preferred is not None:U.append(tuple(map(F,preferred)))
    U+=sorted((u for u in product(range(-2,3),repeat=r) if any(u)),key=lambda u:(sum(abs(x) for x in u),u))
    for u in U:
        w=c.search(u,lim)
        if w:return w
    return None

