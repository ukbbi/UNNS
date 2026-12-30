"""MICS-I version 012.1: exact operator-norm threshold q*(d) of the basis-plus-one-direction family by the signed-level profile formula
(deleted-logit chart theorem).  Two independent implementations: vertex enumeration with exact rationals, and a linear-fractional
program (scipy, floating) used only as a cross-check.  None means q*=infinity (bounded curvature)."""
import itertools
from fractions import Fraction as F
def normalise(d):
    a=tuple(abs(F(x)) for x in d if x!=0)
    return a+(F(1),) if len(a)>=2 else None
def candidates(b,m):
    """index sets of the curvature candidates for sign vector b (b_l=a_l sigma_l) and chart m"""
    n=len(b); rest=[i for i in range(n) if i!=m]
    diag=[(i,j) for i,j in itertools.combinations(rest,2) if b[i]+b[j]+b[m]!=0]
    mixed=[(i,j,k) for i in rest for j,k in itertools.combinations([x for x in rest if x!=i],2)]
    return diag,mixed
def rho_V(L,diag,mixed):
    V=(sum(L)-1)/2
    c=[L[i]+L[j]-1 for i,j in diag]+[L[i]+(L[j]+L[k])/2-1 for i,j,k in mixed]
    return max([F(0)]+c),V
def vertices(b,m):
    """vertices of {L_m=1, 0<=L<=1, sum b L=0}: at most one coordinate (index k) strictly between 0 and 1"""
    n=len(b); rest=[i for i in range(n) if i!=m]
    seen=set()
    for k in rest:
        others=[i for i in rest if i!=k]
        for v in itertools.product((0,1),repeat=len(others)):
            f=(-b[m]-sum(b[i]*x for i,x in zip(others,v)))/b[k]
            if 0<=f<=1:
                L=[F(0)]*n; L[m]=F(1); L[k]=f
                for i,x in zip(others,v): L[i]=F(x)
                seen.add(tuple(L))
    return seen
def q_star(d,witness=False):
    a=normalise(d)
    if a is None: return (None,None) if witness else None
    n=len(a); best=None; wit=None
    for sg in itertools.product((1,-1),repeat=n-1):
        sig=(1,)+sg; b=[a[i]*sig[i] for i in range(n)]
        for m in range(n):
            diag,mixed=candidates(b,m)
            for L in vertices(b,m):
                rho,V=rho_V(L,diag,mixed)
                if rho>0 and (best is None or V/rho<best):
                    best=V/rho; wit=(m,tuple(sig[i]*L[i] for i in range(n)),rho,V)
    return (best,wit) if witness else best
def q_star_lp(d):
    """cross-check by linear-fractional programming over each chart polytope and each single candidate (floating point)"""
    import numpy as np
    from scipy.optimize import linprog
    a=normalise(d)
    if a is None: return None
    n=len(a); best=None
    for sg in itertools.product((1,-1),repeat=n-1):
        sig=(1,)+sg; b=[float(a[i]*sig[i]) for i in range(n)]
        for m in range(n):
            diag,mixed=candidates([a[i]*sig[i] for i in range(n)],m)
            for cand in [(c,'d') for c in diag]+[(c,'m') for c in mixed]:
                # f(L)=sum coef L + const ; V(L)=(sum L -1)/2.  Charnes-Cooper: minimise V(y)/ f(y) with f normalised to 1, y=L*s, s>=0 scalar
                coef=np.zeros(n); const=0.0
                if cand[1]=='d':
                    i,j=cand[0]; coef[i]+=1; coef[j]+=1; const=-1.0
                else:
                    i,j,k=cand[0]; coef[i]+=1; coef[j]+=.5; coef[k]+=.5; const=-1.0
                # variables z=(y_0..y_{n-1}, s); L=y/s.  constraints: y_m=s; 0<=y<=s; sum b y=0; coef.y+const*s=1 ; minimise (sum y - s)/2
                A_eq=[];b_eq=[]
                row=np.zeros(n+1); row[m]=1; row[n]=-1; A_eq.append(row); b_eq.append(0)
                row=np.zeros(n+1); row[:n]=b; A_eq.append(row); b_eq.append(0)
                row=np.zeros(n+1); row[:n]=coef; row[n]=const; A_eq.append(row); b_eq.append(1)
                A_ub=[];b_ub=[]
                for i in range(n):
                    row=np.zeros(n+1); row[i]=1; row[n]=-1; A_ub.append(row); b_ub.append(0)
                c=np.zeros(n+1); c[:n]=.5; c[n]=-.5
                res=linprog(c,A_ub=A_ub,b_ub=b_ub,A_eq=A_eq,b_eq=b_eq,bounds=[(0,None)]*(n+1),method='highs')
                if res.status==0 and (best is None or res.fun<best): best=res.fun
    return best
if __name__=="__main__":
    for d in ((1,1,1),(1,2,4),(2,3,6),(4,7,10,20),(1,1,6)): print(d,q_star(d,True),q_star_lp(d))
