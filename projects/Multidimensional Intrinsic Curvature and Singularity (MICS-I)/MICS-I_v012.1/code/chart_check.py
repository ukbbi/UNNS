"""MICS-I version 012.1: exact rational check of the deleted-logit chart formulas.  For d with positive rational entries (after sign normalisation), weights c_0,..,c_r, a point x=0,
the full covariant curvature tensor of the family in the chart (y_l)_{l != m} (all index quadruples, all deletion indices m) is computed from exact cumulants and compared with
   4 G R_y(ij,kl) = H_ik H_jl - H_il H_jk,  H_pq = delta_pq a_p s_p + (s_m/a_m) a_p a_q,  G = sum_l a_l^2/h_l   (logit chart; the Euclidean graph chart differs by sqrt(h_i h_j h_k h_l)).
Diagonal, mixed and four-distinct-index entries are special cases (the last vanish identically)."""
import itertools, random
from fractions import Fraction as Fr
def inv(M):
    n=len(M); A=[list(r)+[Fr(int(i==j)) for j in range(n)] for i,r in enumerate(M)]
    for i in range(n):
        k=next(k for k in range(i,n) if A[k][i]); A[i],A[k]=A[k],A[i]; q=A[i][i]; A[i]=[x/q for x in A[i]]
        for j in range(n):
            if j!=i:
                q=A[j][i]; A[j]=[x-q*y for x,y in zip(A[j],A[i])]
    return [r[n:] for r in A]
def family(d,odds):
    """exact g,T at x=0 of Z=(1+o_0 e^{<d,x>}) prod (1+o_i e^{x_i}); odds=(o_1..o_r,o_0)"""
    r=len(d); pts=[]
    for bits in itertools.product((0,1),repeat=r+1):
        p=Fr(1)
        for k in range(r+1): p*= odds[k] if bits[k] else 1
        w=[bits[i]+bits[r]*d[i] for i in range(r)]; pts.append((w,p))
    Z=sum(p for _,p in pts); mu=[sum(p*w[i] for w,p in pts)/Z for i in range(r)]
    X=[([w[i]-mu[i] for i in range(r)],p/Z) for w,p in pts]
    g=[[sum(p*x[i]*x[j] for x,p in X) for j in range(r)] for i in range(r)]
    T=[[[sum(p*x[i]*x[j]*x[k] for x,p in X) for k in range(r)] for j in range(r)] for i in range(r)]
    return g,T
def run(seed=5,cases=None):
    rng=random.Random(seed); count=0; checked=0
    for r in (2,3,4,5):
        for _ in range(3):
            d=tuple(Fr(rng.randint(1,7),rng.randint(1,4)) for _ in range(r))
            odds=[Fr(rng.randint(1,9),rng.randint(1,9)) for _ in range(r+1)]
            g,T=family(d,odds); gi=inv(g)
            R=lambda i,j,k,l:-Fr(1,4)*sum(gi[m][n]*(T[i][k][m]*T[j][l][n]-T[i][l][m]*T[j][k][n]) for m in range(r) for n in range(r))
            a=list(d)+[Fr(1)]
            h=[o/(1+o)**2 for o in odds]; s=[(1-o)/(1+o) for o in odds]
            # logits of the normalised chart: y_l=eta_l (l<r), y_n=-eta_0 : h same, s_n = -s_0
            s_ch=s[:r]+[-s[r]]; h_ch=h[:r]+[h[r]]
            G=sum(x*x/y for x,y in zip(a,h_ch))
            for m in range(r+1):
                I=[i for i in range(r+1) if i!=m]
                # chart direction i: x_i up by 1 and x_m down by a_i/a_m when m<r
                V={i:[Fr(int(k==i))-(a[i]/a[m] if k==m else 0) for k in range(r)] for i in I}
                def Rc(i,j,k,l):
                    tot=Fr(0)
                    for p,q,u,v in itertools.product(range(r),repeat=4):
                        c=V[i][p]*V[j][q]*V[k][u]*V[l][v]
                        if c: tot+=c*R(p,q,u,v)
                    return tot
                for i,j,k,l in itertools.product(I,repeat=4):
                    got=Rc(i,j,k,l)
                    # y-chart (logit coordinates, d y_i = d eta_i): the factors sqrt(h) of the Euclidean graph coordinates z_i=phi(y_i) cancel, so
                    # 4 G R_y(ij,kl) = H_ik H_jl - H_il H_jk  exactly (rational), with H_pq = delta_pq a_p s_p + (s_m/a_m) a_p a_q
                    def H(p,q): return (a[p]*s_ch[p] if p==q else 0)+(s_ch[m]/a[m])*a[p]*a[q]
                    num=H(i,k)*H(j,l)-H(i,l)*H(j,k)
                    assert got*4*G==num,(d,m,i,j,k,l,got,num)
                    count+=1
                    # four distinct indices vanish
                    if len({i,j,k,l})==4: assert got==0 and num==0; checked+=1
    return count,checked
if __name__=="__main__": print(run())
