"""MICS-I version 012: the curvature operator of the family Z=(1+c0 e^{d.x}) prod(1+c_i e^{x_i}) is the second exterior power of the shape operator of the
hypersurface f(x)=(phi(eta_1),...,phi(eta_r),phi(eta_0)) in R^{r+1}: eigenvalues of R on bivectors are lambda_a lambda_b, lambda = principal curvatures.
Multiprecision comparison with the operator built directly from the cumulants."""
import itertools, random
import mpmath as mp
mp.mp.dps=40
def build(d,eta):
    r=len(d); sg=lambda e:1/(1+mp.exp(-e)); p=[sg(e) for e in eta]; h=[x*(1-x) for x in p]; s=[1-2*x for x in p]
    g=mp.zeros(r,r); T=[[[mp.mpf(0)]*r for _ in range(r)] for _ in range(r)]
    for i in range(r):
        g[i,i]+=h[i]; T[i][i][i]+=h[i]*s[i]
    for i in range(r):
        for j in range(r):
            g[i,j]+=h[r]*d[i]*d[j]
            for k in range(r): T[i][j][k]+=h[r]*s[r]*d[i]*d[j]*d[k]
    return g,T,h,s
def curvature_eigs(d,eta):
    r=len(d); g,T,h,s=build(d,eta); gi=g**-1; L=mp.cholesky(g); Li=L**-1           # g = L L^T ; orthonormal frame e_a = columns of L^{-T}
    E=Li.T      # columns: frame vectors in coordinates
    def R(a,b,c,e):
        return -mp.mpf(1)/4*sum(gi[m,n]*(T[a][c][m]*T[b][e][n]-T[a][e][m]*T[b][c][n]) for m in range(r) for n in range(r))
    # tensor in orthonormal frame
    Rc={}
    for a,b,c,e in itertools.product(range(r),repeat=4): Rc[(a,b,c,e)]=R(a,b,c,e)
    def frame(a,b,c,e):
        tot=mp.mpf(0)
        for i,j,k,l in itertools.product(range(r),repeat=4):
            tot+=E[i,a]*E[j,b]*E[k,c]*E[l,e]*Rc[(i,j,k,l)]
        return tot
    pairs=list(itertools.combinations(range(r),2)); n=len(pairs)
    M=mp.zeros(n,n)
    for x,(a,b) in enumerate(pairs):
        for y,(c,e) in enumerate(pairs): M[x,y]=frame(a,b,c,e)
    ev=sorted(mp.eigsy(M,eigvals_only=True))
    # shape operator
    S=1+h[r]*sum(mp.mpf(d[k])**2/h[k] for k in range(r)); c0=mp.sqrt(h[r])/(2*mp.sqrt(S))
    II=mp.zeros(r,r)
    for i in range(r):
        for j in range(r): II[i,j]=c0*(s[r]*d[i]*d[j]-(d[i]*s[i] if i==j else 0))
    A=gi*II
    # eigenvalues of A via the symmetric form L^{-1} II L^{-T}
    Sym=Li*II*Li.T; lam=mp.eigsy(Sym,eigvals_only=True)
    prods=sorted(lam[i]*lam[j] for i in range(r) for j in range(i+1,r))
    return ev,prods
def run(seed=3):
    rng=random.Random(seed); worst=mp.mpf(0); n=0
    for d in ((1,1,1),(2,-1,3),(1,2,-3,1),(1,1,2,0),(0.7,1.3,-2.1)):
        for _ in range(3):
            r=len(d); eta=[mp.mpf(rng.uniform(-3,3)) for _ in range(r+1)]
            ev,pr=curvature_eigs(d,eta); worst=max(worst,max(abs(a-b) for a,b in zip(ev,pr))); n+=1
    return n,worst
if __name__=="__main__": print(run())
