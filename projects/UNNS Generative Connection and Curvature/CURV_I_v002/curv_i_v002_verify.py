#!/usr/bin/env python3
"""CURV-I v002 -- exact verification: loop transport algebra and reversibility obstruction.
All operators are computed as explicit label sets by composing the projections (1.1) of v001;
closed forms are only compared against, never used to produce, the tested quantities."""
import json, random, itertools
from math import gcd
from functools import lru_cache

@lru_cache(None)
def divisors(n):
    ds=[]; i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i!=n//i: ds.append(n//i)
        i+=1
    return tuple(sorted(ds))
def tau(n): return len(divisors(n))
def vp(n,p):
    e=0
    while n%p==0: n//=p; e+=1
    return e
def primes_of(n):
    ps=[];m=n;p=2
    while p*p<=m:
        if m%p==0:
            ps.append(p)
            while m%p==0: m//=p
        p+=1
    if m>1: ps.append(m)
    return ps

def T(x,N): return x*(N+1)**2//N
def Tq(x,a,b):
    num=x*(a+b)**2
    return num//(a*b) if num%(a*b)==0 else None
@lru_cache(None)
def fwd(x): return tuple((N,T(x,N)) for N in divisors(x))
@lru_cache(None)
def bwd(y):
    out=[]; m=2
    while m*m<=y:
        if y%(m*m)==0: out.append((m-1,y*(m-1)//(m*m)))
        m+=1
    return tuple(out)
def nbrs(x): return [v for _,v in fwd(x)]+[v for _,v in bwd(x)]

def proj_path(path):
    S=set(divisors(path[0]))
    for v in path[1:]: S={d for d in S if v%d==0}
    return frozenset(S)
def Pi(g): return frozenset(divisors(g))

R={}
def rec(name,ok,detail=""):
    R[name]={"pass":bool(ok),"detail":detail}; print(("PASS " if ok else "FAIL ")+name+("  -- "+detail if detail else ""))

# 1. closed walks (either direction), length <= 4, all x <= 150
ok=True; ncl=0
for x in range(1,31):
    ops=set()
    def walk(path,L):
        global ncl
        if len(path)>1 and path[-1]==x:
            ops.add(proj_path(path)); ncl+=1
        if L==4: return
        for v in nbrs(path[-1]): walk(path+[v],L+1)
    walk([x],0)
    ok&= all(o<=Pi(x) for o in ops) and ops=={Pi(g) for g in divisors(x)}
rec("L1 loop operators at x are exactly {Pi_g : g|x}  [x<=30, %d closed walks of length<=4]"%ncl,ok)

# 2. semilattice law
ok=True
for x in [1,6,12,30,36,60,210,360,720]:
    for g in divisors(x):
        for h in divisors(x):
            ok&= (Pi(g)&Pi(h))==Pi(gcd(g,h))            # composition of commuting coordinate projections
    ok&= len({Pi(g) for g in divisors(x)})==tau(x)
rec("L2 Pi_g Pi_h = Pi_gcd(g,h); Pi_g distinct for distinct g",ok)
rec("L3 operator counts tau(x): 1,6,12,30,210 -> 1,4,6,8,16",[tau(x) for x in (1,6,12,30,210)]==[1,4,6,8,16])

# 3. explicit realization by x->y->x and by squares
ok=ok2=ok3=True
for x in range(1,801):
    for g in divisors(x):
        N=x//g; y=g*(N+1)**2
        ok&= (y==T(x,N)) and gcd(x,y)==g and proj_path([x,y,x])==Pi(g)
        if g<x:
            y1=4*x; y2=g*(N+1)**2; z=4*g*(N+1)**2
            ok2&= (T(x,1)==y1 and T(x,N)==y2 and T(y1,N)==z and T(y2,1)==z)
            G=gcd(gcd(x,y1),gcd(y2,z))
            ok2&= G==g and proj_path([x,y1,z,y2,x])==Pi(g)
            flat= gcd(N+1,1)==1 and gcd(2,N)==1
            ok3&= (proj_path([x,y1,z])==proj_path([x,y2,z]))==flat
rec("L4 loop x->y->x with N=x/g, y=g(N+1)^2 realizes Pi_g  [x<=800]",ok)
rec("L5 square x,4x,g(N+1)^2,4g(N+1)^2 commutes, common gcd g, boundary loop = Pi_g",ok2)
rec("L6 that square is flat iff N=x/g is odd",ok3)

# 4. rational-label loops: operators are again Pi_g, all g|x realized, nothing else
def rat_labels(x):
    out=set()
    for d in divisors(x):
        for a in divisors(d):
            b=d//a
            if gcd(a,b)==1: out.add((min(a,b),max(a,b)))
    return sorted(out)
def Prat(S,y): return frozenset((a,b) for (a,b) in S if y%(a*b)==0)
ok=True
for x in range(1,121):
    ops=set()
    base=frozenset(rat_labels(x))
    for (a,b) in rat_labels(x):
        y=Tq(x,a,b)
        S=Prat(Prat(base,y),x); ops.add(S)
        ok&= S==frozenset(l for l in base if x%(l[0]*l[1])==0 and y%(l[0]*l[1])==0)
    byg={}
    for g in divisors(x):
        byg[g]=frozenset(l for l in rat_labels(x) if g%(l[0]*l[1])==0)
    ok&= ops<=set(byg.values()) and set(byg.values())=={byg[g] for g in divisors(x)} and len(set(byg.values()))==tau(x)
    ok&= ops==set(byg.values())
rec("L7 rational model: elementary 2-loops give exactly {Pi_g^Q : g|x}, tau(x) distinct operators  [x<=120]",ok)

# 5. cells
ok=ok_meet=ok_form=ok_defect=True; ncell=nflat=0; setsok=True
for x in range(1,701):
    Gs=set()
    for N in divisors(x):
        for M in divisors(x):
            yN,yM=T(x,N),T(x,M)
            if yN%M or yM%N: continue
            z=T(yN,M); assert z==T(yM,N)
            G=gcd(gcd(x,yN),gcd(yM,z))
            gNM=gcd(gcd(x,yN),z); gMN=gcd(gcd(x,yM),z)
            ok_meet&= (Pi(gNM)&Pi(gMN))==Pi(G)==proj_path([x,yN,z,yM,x])
            # valuation formula for G
            Gf=1
            for p in primes_of(x*yN*yM*z):
                u=2*vp(N+1,p)-vp(N,p); v=2*vp(M+1,p)-vp(M,p)
                Gf*=p**(vp(x,p)+min(0,u,v,u+v))
            ok_form&=(Gf==G)
            if N!=M:
                ncell+=1; Gs.add(G)
                ok&= G<x
                flat=(gNM==gMN); nflat+=flat
                ok_defect&= len(Pi(x)-Pi(G))>=1
    setsok&= Gs=={g for g in divisors(x) if g<x}
rec("C1 non-degenerate commuting square (N!=M): common gcd G < x  [%d squares, x<=700]"%ncell,ok)
rec("C2 loop operator of a square = meet of its two route operators = Pi_G",ok_meet)
rec("C3 G = prod_p p^(v_p(x)+min(0,u,v,u+v)), u=Delta_p(N), v=Delta_p(M)",ok_form)
rec("C4 square-realizable loop operators at x are exactly {Pi_g: g|x, g<x}; identity never (non-degenerate)",setsok)
rec("C5 every non-degenerate square, flat or not, has loop defect >=1  [%d flat squares]"%nflat,ok_defect and nflat>0)

# 6. reversible edges
ok=True; X=3000
for x in range(1,X+1):
    for N,y in fwd(x):
        rank=len(Pi(x)-(proj_path([x,y,x])))
        ok&= (rank==0)==(N==1)
rec("E1 elementary edge is structurally reversible iff N=1  [x<=%d]"%X,ok)
parent=list(range(X+1))
def find(a):
    while parent[a]!=a: parent[a]=parent[parent[a]]; a=parent[a]
    return a
for x in range(1,X+1):
    if 4*x<=X: parent[find(x)]=find(4*x)
comps={}
for x in range(1,X+1): comps.setdefault(find(x),[]).append(x)
def root(x):
    while x%4==0: x//=4
    return x
rec("E2 components of the N=1 subgraph are the rays {m*4^j}, 4 does not divide m  [x<=%d]"%X,
    all(len({root(x) for x in c})==1 for c in comps.values()) and len(comps)==sum(1 for m in range(1,X+1) if m%4))
random.seed(19122026)
ok=True
for _ in range(3000):
    x=random.randint(1,60); path=[x]
    for __ in range(random.randint(1,3)): path.append(random.choice(nbrs(path[-1])))
    ok&= (proj_path(path)==Pi(path[0]))==all(v%x==0 for v in path)
rec("E3 transport along a path is the identity iff x divides every state on it  [3000 random paths]",ok)

# 7. obstruction and dilation
ok=True; nback=0
for x in range(1,1501):
    for N,y in fwd(x):
        # reversal-consistent endpoint compression of the accumulated operator of x->y->x is I
        endpoint_comp = Pi(x)               # pi Q Q^{-1} iota = identity on E_x
        actual = proj_path([x,y,x])
        ok&= (endpoint_comp==actual)==(N==1)
        nback+= (N!=1)
rec("O1 endpoint compression of a reversal-consistent accumulated operator gives I on every back-and-forth path; real transport differs exactly when N>1 [%d edges]"%nback,ok)
ok=ok2=True; ndiff=0; ntot=0
for _ in range(3000):
    x=random.randint(1,60); path=[x]
    for __ in range(random.randint(1,3)): path.append(random.choice(nbrs(path[-1])))
    D=max(path)
    # flat dilation: V=span{e_d : 1<=d<=D}, Q=identity, observation projection onto E_v = labels dividing v
    S=set(divisors(x))
    for v in path[1:]:
        S={d for d in S if d in set(divisors(v))}                # pi_v o Q o iota applied stepwise
    ok&= frozenset(S)==proj_path(path)
    endpoint=frozenset(d for d in divisors(x) if d in set(divisors(path[-1])))   # single compression
    ntot+=1; ndiff+= endpoint!=proj_path(path);
rec("O2 stepwise compression of the flat connection on V=span{e_d} reproduces P_gamma exactly  [%d paths]"%ntot,ok)
rec("O3 single endpoint compression of the flat connection differs from P_gamma on %d of %d paths"%(ndiff,ntot),ndiff>0)
rec("O4 tau(4^j)=2j+1 (fibre dimension unbounded along the ray 1,4,16,...)",[tau(4**j) for j in range(9)]==[2*j+1 for j in range(9)])
rec("O5 3->12,16->64 is flat, gcd of its states is 1, loop operator Pi_1",
    proj_path([3,12,64])==proj_path([3,16,64]) and gcd(gcd(3,12),gcd(16,64))==1 and proj_path([3,12,64,16,3])==Pi(1))

json.dump(R,open("curv_i_v002_verification.json","w"),indent=1)
print("TOTAL: %d checks, %d failed"%(len(R),sum(not v["pass"] for v in R.values())))
