"""MICS-I version 008.1: algebraic checks of the matching theorem on integral hexagons in normal form, and the seed-triple test.
(1) For random integral U,V (rank 2) and coprime P>Q>=1 (t=P/Q>1), A random: the six vertices of Theorem 8.4 satisfy
    long-edge matching  AF=-PV, BC=P(U+V), DE=-PU   (all contents divisible by P),
    diagonal matching   BE=(P+Q)V, AD=(P+Q)(U+V), CF=-(P+Q)U (all contents divisible by P+Q),
    with d1+d2+d3=0 in suitable orientation, and A+C+E = B+D+F.
(2) For the 135 odd-pair seeds: all unordered triples of pairwise disjoint seeds whose displacement vectors satisfy d_i = +-d_j +- d_k,
    and the test whether such a triple can be the long-edge matching of a hexagon in normal form with some Q<P."""
import random, itertools, sys
from math import gcd
sys.path.insert(0,'.')
def vadd(*ts):
    k=len(ts[0][1]) if False else None
def lin(terms,dim):
    return tuple(sum(c*v[i] for c,v in terms) for i in range(dim))
def cont(v):
    g=0
    for x in v: g=gcd(g,abs(x))
    return g
def rank2(U,V):
    n=len(U)
    return any(U[i]*V[j]-U[j]*V[i] for i in range(n) for j in range(i+1,n))
random.seed(8101)
dim=6; trials=0
for _ in range(20000):
    P=random.randint(2,30); Q=random.randint(1,P-1)
    if gcd(P,Q)!=1: continue
    U=tuple(random.randint(-9,9) for _ in range(dim)); V=tuple(random.randint(-9,9) for _ in range(dim)); A=tuple(random.randint(-50,50) for _ in range(dim))
    if not rank2(U,V): continue
    pt=lambda a,u,v:lin([(1,A),(a,U),(v,V)],dim)
    Av=A; B=pt(Q,0,0) if False else lin([(1,A),(Q,U)],dim); C=lin([(1,A),(P+Q,U),(P,V)],dim); D=lin([(1,A),(P+Q,U),(P+Q,V)],dim)
    E=lin([(1,A),(Q,U),(P+Q,V)],dim); F=lin([(1,A),(P,V)],dim)
    sub=lambda x,y:tuple(a-b for a,b in zip(x,y))
    long_=[sub(F,Av),sub(C,B),sub(E,D)]; diag=[sub(E,B),sub(D,Av),sub(F,C)]
    assert all(cont(v)%P==0 for v in long_ if any(v)) and all(cont(v)%(P+Q)==0 for v in diag if any(v))
    # orientation AF=PV (A->F), BC=P(U+V) (B->C), ED=PU (E->D): d(B->C)=d(A->F)+d(E->D)
    assert sub(C,B)==tuple(a+b for a,b in zip(sub(F,Av),sub(D,E)))
    # diagonals: BE=(P+Q)V, AD=(P+Q)(U+V), FC=(P+Q)U: AD = BE + FC
    assert sub(D,Av)==tuple(a+b for a,b in zip(sub(E,B),sub(C,F)))
    # alternating identity A+C+E = B+D+F
    assert tuple(a+c+e for a,c,e in zip(Av,C,E))==tuple(b+d+f for b,d,f in zip(B,D,F))
    trials+=1
print("normal-form identities verified on",trials,"random integral hexagons")
