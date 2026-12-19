#!/usr/bin/env python3
"""CURV-I v003 -- exact verification: generative reflection connection, reflection holonomy,
rigidity of the persistent core, and the degree-k loop classification.

Directions at a state s in degree k are the labels N with N^(k-1) | s; a direction survives a step
to t iff N^(k-1) | t.  Operators are signed diagonal maps stored as {label: sign}; every product is
formed explicitly, closed forms are only compared against."""
import json, random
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
def vp(n,p):
    e=0
    while n%p==0: n//=p; e+=1
    return e
@lru_cache(None)
def primes_of(n):
    ps=[];m=n;p=2
    while p*p<=m:
        if m%p==0:
            ps.append(p)
            while m%p==0: m//=p
        p+=1
    if m>1: ps.append(m)
    return tuple(ps)
def A(x,k):
    r=1
    for p in primes_of(x): r*=p**(vp(x,p)//(k-1))
    return r
@lru_cache(None)
def labels(x,k): return divisors(A(x,k))                 # directions at x
def adm(N,s,k): return s%(N**(k-1))==0
def T(x,N,k): return x*(N+1)**k//N**(k-1)
def fwd(x,k): return [(N,T(x,N,k)) for N in labels(x,k)]
def bwd(y,k):
    out=[]; m=2
    while m**k<=y:
        if y%(m**k)==0: out.append((m-1,y*(m-1)**(k-1)//m**k))
        m+=1
    return out
def nbrs(x,k): return [v for _,v in fwd(x,k)]+[v for _,v in bwd(x,k)]

# ---- operators on V = span{e_N}: diagonal dicts {label: coefficient}
def P_op(x,y,k): return {N:1 for N in labels(x,k) if adm(N,y,k)}
def R_set(x,y,k): return {N for N in labels(x,k) if not adm(N,y,k)}
def Q_op(x,y,k):                                           # I - 2R(x,y) on V; absent label = +1
    return {N:-1 for N in R_set(x,y,k)}
def compose(ops):                                          # product of diagonal sign maps
    out={}
    for o in ops:
        for N,s in o.items(): out[N]=out.get(N,1)*s
    return {N:s for N,s in out.items() if s!=1}
def compress(Q,x,y,k):                                     # pi_y Q iota_x as dict on E_x
    return {N:Q.get(N,1) for N in labels(x,k) if adm(N,y,k)}
def path_P(path,k):
    S=set(labels(path[0],k))
    for v in path[1:]: S={N for N in S if adm(N,v,k)}
    return {N:1 for N in S}
def edge_orient(u,v,k):
    """return (source,target) of the elementary edge joining u and v (the smaller state is the source)"""
    return (u,v) if u<v else (v,u)
def reflection_holonomy(path,k):
    ops=[]
    for s,t in zip(path,path[1:]):
        u,v=edge_orient(s,t,k)
        ops.append(Q_op(u,v,k))                            # Q_{s->t} = Q_{u->v} either way (involution)
    return compose(ops)

R={}
def rec(name,ok,detail=""):
    R[name]={"pass":bool(ok),"detail":detail}; print(("PASS " if ok else "FAIL ")+name+("  -- "+detail if detail else ""))

random.seed(20261219)
# ------------------------------------------------------------------ 1. the reflection connection
for k in (2,3,4):
    ok=ok2=ok3=True; n=0
    for x in range(1,901):
        for N,y in fwd(x,k):
            Q=Q_op(x,y,k)
            ok&= all(s==-1 for s in Q.values())                                  # involution: Q^2=I
            ok2&= compress(Q,x,y,k)==P_op(x,y,k)                                 # stepwise faithful forward
            # reverse edge uses Q^{-1}=Q on V; faithfulness for y->x
            fy={N2:1 for N2 in labels(y,k) if adm(N2,x,k)}
            Qy={N2:Q.get(N2,1) for N2 in labels(y,k)}
            ok3&= {N2:Qy[N2] for N2 in labels(y,k) if adm(N2,x,k)}==fy
            n+=1
    rec("R1 k=%d: Q=I-2R is an involution, stepwise faithful in both directions [%d edges, x<=900]"%(k,n),ok and ok2 and ok3)

# ------------------------------------------------------------------ 2. holonomy sign formula on arbitrary closed walks
def lost_edge(u,v,N,k):   # direction N lost along forward edge u->v
    return adm(N,u,k) and not adm(N,v,k)
for k in (2,3):
    ok=True; nw=0
    for _ in range(2500):
        x=random.randint(1,40); path=[x]
        for __ in range(random.randint(1,4)): path.append(random.choice(nbrs(path[-1],k)))
        # close the walk by retracing a random prefix backwards
        j=random.randint(1,len(path)-1); loop=path+path[j-1::-1]
        assert loop[0]==loop[-1]==x
        H=reflection_holonomy(loop,k)
        pred={}
        for N in labels(x,k):
            cnt=0
            for s,t in zip(loop,loop[1:]):
                u,v=edge_orient(s,t,k)
                cnt+= lost_edge(u,v,N,k)
            pred[N]=(-1)**cnt
        ok&= all(H.get(N,1)==pred[N] for N in labels(x,k))
        nw+=1
    rec("H1 k=%d: H_gamma(e_N)=(-1)^{#traversals of edges losing N} e_N  [%d random closed walks]"%(k,nw),ok)

# ------------------------------------------------------------------ 3. square identity H = I - 2 K*K
tot_all=0; tot_nontriv=0; viol=0; per_k={}
for k in range(2,9):
    c=cn=0
    for x in range(1,601):
        LN=labels(x,k)
        for N in LN:
            yN=T(x,N,k)
            for M in LN:
                yM=T(x,M,k)
                if not adm(M,yN,k) or not adm(N,yM,k): continue
                z=T(yN,M,k); assert z==T(yM,N,k)
                PNM=path_P([x,yN,z],k); PMN=path_P([x,yM,z],k)
                K={d:PNM.get(d,0)-PMN.get(d,0) for d in LN}          # K_x(N,M) diagonal
                KsK={d:v*v for d,v in K.items()}
                H=reflection_holonomy([x,yN,z,yM,x],k)
                for d in LN:
                    if H.get(d,1)!=1-2*KsK[d]: viol+=1
                c+=1
                if any(H.get(d,1)!=1 for d in LN): cn+=1
                # rank identity
                assert sum(1 for d in LN if H.get(d,1)!=1)==sum(1 for d in LN if K[d]!=0)
    per_k[k]=(c,cn); tot_all+=c; tot_nontriv+=cn
rec("H2 H_square|E_x = I - 2K*K, rank(I-H)=rank K; violations=%d; squares=%d, nontrivial H=%d (x<=600, k=2..8)"%(viol,tot_all,tot_nontriv),viol==0,str(per_k))
# example at 6
H6=reflection_holonomy([6,27,144,32,6],2)
rec("H3 square 6,27,32,144: H|E_6 = diag(1,-1,-1,1); projected loop = diag(1,0,0,0)",
    [H6.get(d,1) for d in labels(6,2)]==[1,-1,-1,1] and path_P([6,27,144,32,6],2)=={1:1})

# ------------------------------------------------------------------ 4. rigidity of the persistent core, freedom on concealed directions
def random_faithful(k,signs):
    """connection with diagonal Q'_{x->y}=Q_{x->y} S, S = signs[(x,y,N)] on directions lost along x->y"""
    def Qp(x,y):
        d={}
        for N in R_set(x,y,k): d[N]=-signs.get((x,y,N),1)
        return {N:s for N,s in d.items() if s!=1}
    return Qp
ok=ok2=True
for _ in range(1500):
    k=random.choice((2,3)); x=random.randint(1,40); path=[x]
    for __ in range(random.randint(1,4)): path.append(random.choice(nbrs(path[-1],k)))
    loop=path+path[-2::-1]
    signs={}
    Qp=random_faithful(k,signs)
    for s,t in zip(path,path[1:]):                                 # random signs on every lost direction
        u,v=edge_orient(s,t,k)
        for N in R_set(u,v,k): signs[(u,v,N)]=random.choice((1,-1))
    # fidelity of the modified connection, both directions
    for s,t in zip(path,path[1:]):
        u,v=edge_orient(s,t,k); Q=Qp(u,v)
        ok2&= compress(Q,u,v,k)==P_op(u,v,k)
        ok2&= {N:Q.get(N,1) for N in labels(v,k) if adm(N,u,k)}=={N:1 for N in labels(v,k) if adm(N,u,k)}
    Hh=compose([Qp(*edge_orient(s,t,k)) for s,t in zip(loop,loop[1:])])
    g=0
    for v in loop: g=gcd(g,v)
    core=[N for N in labels(x,k) if all(adm(N,v,k) for v in loop)]
    ok&= all(Hh.get(N,1)==1 for N in core)
rec("F1 persistent core: H_gamma(e_N)=e_N in every sign-modified faithful unitary connection [1500 random loops]",ok and ok2)
# eight sign patterns on (e2,e3,e6) at the square 6,27,144,32
edges=[(6,27),(27,144),(6,32),(32,144)]
patterns=set()
lost_slots=[(u,v,N) for (u,v) in edges for N in R_set(u,v,2)]
import itertools
for choice in itertools.product((1,-1),repeat=len(lost_slots)):
    signs=dict(zip(lost_slots,choice)); Qp=random_faithful(2,signs)
    Hh=compose([Qp(6,27),Qp(27,144),Qp(32,144),Qp(6,32)])
    patterns.add(tuple(Hh.get(N,1) for N in labels(6,2)))
rec("F2 square at 6: all 8 sign patterns on (e2,e3,e6) occur with e1 fixed; reflection (1,-1,-1,1) and flat (1,1,1,1) are among them",
    len(patterns)==8 and all(p[0]==1 for p in patterns) and (1,-1,-1,1,) in patterns and (1,1,1,1) in patterns, str(sorted(patterns)))

# ------------------------------------------------------------------ 5. degree-k loop classification
for k in (2,3,4,5):
    ok=ok_cnt=ok_real=ok_rev=ok_sq=True; X=400 if k==2 else 1500
    for x in range(1,X+1):
        Ax=A(x,k); labs=labels(x,k)
        full=set()
        for N,y in fwd(x,k):
            S=path_P([x,y,x],k); full.add(frozenset(S))
        want={frozenset(N for N in labs if h%N==0) for h in divisors(Ax)}      # Pi_h, h | A_k(x)
        ok&= full==want and len(want)==len(divisors(Ax))
        cnt=1
        for p in primes_of(x): cnt*=1+vp(x,p)//(k-1)
        ok_cnt&= (len(want)==cnt)
        for N,y in fwd(x,k):
            h=A(gcd(x,y),k)
            ok_real&= (gcd(x,y)==x//N**(k-1)) and (h*N==Ax)
            ok_rev&= (len(set(labs)-set(path_P([x,y,x],k)))==0)==(N==1)
        # squares x -> 2^k x, x -> y_N ; realized loop = Pi_{A/N}
        for N in labs:
            if N==1: continue
            y1=2**k*x; y2=T(x,N,k); z=T(y1,N,k)
            ok_sq&= adm(N,y1,k) and z==T(y2,1,k)
            loopS=path_P([x,y1,z,y2,x],k)
            g4=gcd(gcd(x,y1),gcd(y2,z))
            ok_sq&= set(loopS)=={d for d in labs if (Ax//N)%d==0} and A(g4,k)==Ax//N
    rec("D%d k=%d: loop operators at x = {Pi_h: h|A_k(x)}, count prod(1+floor(v_p/(k-1))), x<=%d"%(k,k,X),ok and ok_cnt)
    rec("D%d' k=%d: gcd(x,y)=x/N^(k-1), A_k(gcd)=A_k(x)/N; edge reversible iff N=1; squares realize Pi_{A_k/N}"%(k,k),ok_real and ok_rev and ok_sq)
ok=True
for k in (2,3,4):
    for m in range(1,80):
        if m%(2**k)==0: continue
        for j in range(0,4):
            x=m*2**(k*j)
            # reversible predecessor exists iff 2^k | x
            pred=[u for N,u in bwd(x,k) if N==1]
            ok&= (len(pred)==(1 if j>0 or x%(2**k)==0 else 0))
            if j>0: ok&= pred==[m*2**(k*(j-1))]
rec("D6 reversible rays x_j = m 2^(kj), 2^k not dividing m (k=2,3,4)",ok)

# ------------------------------------------------------------------ 6. scale structure of the k=2 rays
ok=ok2=True
for m in range(1,200):
    if m%4==0: continue
    s=0 if m%2 else 1; u=m>>s
    for j in range(0,5):
        x=m*4**j
        ops={frozenset(d for d in divisors(x) if g%d==0) for g in divisors(x)}
        ok&= len(ops)==(2*j+s+1)*len(divisors(u))
        # iso: g -> (v_2(g), odd part); meet = componentwise min / gcd
        for g in divisors(x):
            for h in divisors(x):
                a=(vp(g,2),g>>vp(g,2)); b=(vp(h,2),h>>vp(h,2)); c=(vp(gcd(g,h),2),gcd(g,h)>>vp(gcd(g,h),2))
                ok2&= c==(min(a[0],b[0]),gcd(a[1],b[1]))
        ok2&= set(range(0,2*j+s+1))=={vp(g,2) for g in divisors(x)} and {g>>vp(g,2) for g in divisors(x)}==set(divisors(u))
rec("S1 rays: |L_2(m4^j)|=(2j+s+1)tau(u), L_2 = {0..2j+s} x Div(u) with componentwise meet",ok and ok2)

# ------------------------------------------------------------------ 7. combinations realized by squares (for the corrected independence statement)
combos=set()
for x in range(1,501):
    for N in divisors(x):
        for M in divisors(x):
            if N==M: continue
            yN,yM=T(x,N,2),T(x,M,2)
            if yN%M or yM%N: continue
            z=T(yN,M,2)
            flat= path_P([x,yN,z],2)==path_P([x,yM,z],2)
            rev = path_P([x,yN,z,yM,x],2)=={d:1 for d in divisors(x)}
            combos.add((flat,rev))
rec("I1 realized (flat, reversible-loop) combinations among non-degenerate squares: only flat/non-flat with irreversible loop",combos=={(True,False),(False,False)},str(sorted(combos)))

json.dump(R,open("curv_i_v003_verification.json","w"),indent=1)
print("TOTAL: %d checks, %d failed"%(len(R),sum(not v["pass"] for v in R.values())))
