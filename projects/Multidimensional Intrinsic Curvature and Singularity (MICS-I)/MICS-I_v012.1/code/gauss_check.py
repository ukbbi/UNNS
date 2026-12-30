"""MICS-I version 012: exact rational check of the hypersurface Gauss formula for Z=(1+c0 e^{d.x}) prod (1+c_i e^{x_i}).
Moments of the tilted history measure are exact rationals (e^{eta_i} chosen rational); the curvature tensor is built from the cumulants with the convention of version 009.1
and compared with K_ij = h0 d_i d_j [s_i s_j - s0 (d_i s_j + d_j s_i)] / (4 S [h_i h_j + h0 (d_i^2 h_j + d_j^2 h_i)])."""
import itertools, random
from fractions import Fraction as F
def inv(M):
    n=len(M); A=[row[:]+[F(int(i==j)) for j in range(n)] for i,row in enumerate(M)]
    for c in range(n):
        p=next(r for r in range(c,n) if A[r][c]!=0); A[c],A[p]=A[p],A[c]; pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return [row[n:] for row in A]
def moments(d,q):
    """q=(q_1..q_r,q_0): e^{eta}; returns g,T for the r-dimensional family"""
    r=len(d); pts=[]; tot=F(0)
    for b in itertools.product((0,1),repeat=r+1):
        w=F(1)
        for i in range(r+1): w*= q[i] if b[i] else 1
        pt=[b[i]+b[r]*d[i] for i in range(r)]; pts.append((w,pt)); tot+=w
    mu=[sum(w*p[i] for w,p in pts)/tot for i in range(r)]
    X=[(w/tot,[p[i]-mu[i] for i in range(r)]) for w,p in pts]
    g=[[sum(w*x[i]*x[j] for w,x in X) for j in range(r)] for i in range(r)]
    T=[[[sum(w*x[i]*x[j]*x[k] for w,x in X) for k in range(r)] for j in range(r)] for i in range(r)]
    return g,T
def sectional(g,T,i,j):
    r=len(g); gi=inv(g)
    def R(a,b,c,e):
        return -F(1,4)*(sum(gi[m][n]*T[a][c][m]*T[b][e][n] for m in range(r) for n in range(r))-sum(gi[m][n]*T[a][e][m]*T[b][c][n] for m in range(r) for n in range(r)))
    return R(i,j,i,j)/(g[i][i]*g[j][j]-g[i][j]**2)
def gauss(d,q,i,j):
    r=len(d); p=[x/(1+x) for x in q]; h=[x*(1-x) for x in p]; s=[1-2*x for x in p]
    h0,s0=h[r],s[r]; S=1+h0*sum(F(d[k]**2)/h[k] for k in range(r))
    num=h0*d[i]*d[j]*(s[i]*s[j]-s0*(d[i]*s[j]+d[j]*s[i])); den=4*S*(h[i]*h[j]+h0*(d[i]**2*h[j]+d[j]**2*h[i]))
    return num/den
def rnd(rng): return F(rng.randint(1,40),rng.randint(1,40))
def run(seed=7):
    rng=random.Random(seed); cases=[]; worst=0; sign_ok=True
    # convention: the simplex has sectional curvature +1/4 in this formula
    gs,Ts=moments((0,0),[F(2),F(3),F(5)]) if False else (None,None)
    spec=[(3,(1,1,1)),(3,(1,1,2)),(3,(2,-1,3)),(3,(1,0,2)),(4,(1,2,-3,1)),(4,(2,1,1,0)),(4,(-1,-2,3,2)),(5,(1,1,2,0,-1)),(5,(3,1,2,2,1)),(6,(1,1,2,1,0,1)),(6,(-2,1,1,3,1,-1))]
    n=0
    for r,d in spec:
        for rep in range(2):
            c=[rnd(rng) for _ in range(r+1)]; x_rat=[rnd(rng) for _ in range(r)]   # q_i = c_i e^{x_i}: e^{x_i} chosen rational
            q=[c[i]*x_rat[i] for i in range(r)]
            e0=c[r]
            for i in range(r): e0*=x_rat[i]**d[i] if d[i]>=0 else F(1)/x_rat[i]**(-d[i])
            q.append(e0)
            g,T=moments(d,q)
            for i in range(r):
                for j in range(i+1,r):
                    a=sectional(g,T,i,j); b=gauss(d,q,i,j); worst=max(worst,abs(a-b)); n+=1
                    if a!=b: sign_ok=False
    return n,worst,sign_ok
def simplex_convention():
    # three points e0,e1,e2 (rank 2): the sectional curvature of the Fisher metric must be +1/4
    import itertools
    q=[F(2),F(3),F(7)]; W=[(0,0),(1,0),(0,1)]; tot=sum([F(1),q[0],q[1]])
    pts=[(F(1),(0,0)),(q[0],(1,0)),(q[1],(0,1))]
    mu=[sum(w*p[i] for w,p in pts)/tot for i in range(2)]
    X=[(w/tot,[p[i]-mu[i] for i in range(2)]) for w,p in pts]
    g=[[sum(w*x[i]*x[j] for w,x in X) for j in range(2)] for i in range(2)]
    T=[[[sum(w*x[i]*x[j]*x[k] for w,x in X) for k in range(2)] for j in range(2)] for i in range(2)]
    return sectional(g,T,0,1)
if __name__=="__main__":
    print('simplex sectional curvature',simplex_convention())
    print(run())
