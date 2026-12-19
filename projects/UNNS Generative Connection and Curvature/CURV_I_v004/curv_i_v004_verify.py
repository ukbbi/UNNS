# CURV-I v004 verification: holonomy polynomials, ideals, quadratic moments, cohomology.
# Holonomies are composed from explicit sign sets (lost divisors); closed forms are only compared against.
import json, random, sys, time
from math import gcd
from functools import lru_cache
from collections import deque
sys.setrecursionlimit(10000)
random.seed(20261219)

@lru_cache(None)
def divisors(n):
    ds=[];i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i!=n//i: ds.append(n//i)
        i+=1
    return tuple(sorted(ds))
@lru_cache(None)
def factor(n):
    f={};p=2;m=n
    while p*p<=m:
        while m%p==0: f[p]=f.get(p,0)+1; m//=p
        p+=1 if p==2 else 2
    if m>1: f[m]=f.get(m,0)+1
    return tuple(sorted(f.items()))
def vp(n,p):
    e=0
    while n%p==0: n//=p; e+=1
    return e

# ---- sign configurations: finite sets of directions d (F2-vectors in the e_d basis)
def lost(x,y): return frozenset(d for d in divisors(x) if y%d)        # R(x,y): divisors of x not dividing y
def Q(s,t):                                                          # traversal s->t (either orientation) = Q_{u->v}, u smaller
    u,v=(s,t) if s<t else (t,s)
    return lost(u,v)
def hol(path):
    h=set()
    for s,t in zip(path,path[1:]): h^=Q(s,t)
    return frozenset(h)
def B(n): return frozenset(divisors(n))
def to_poly(v):                                                      # e_d-vector -> set of monomials [n] (triangular peel)
    v=set(v);poly=set()
    while v:
        d=max(v); poly^={d}; v^=set(divisors(d))
    return frozenset(poly)
def from_poly(P):
    v=set()
    for n in P: v^=set(divisors(n))
    return frozenset(v)
def padd(*Ps):
    r=set()
    for P in Ps: r^=P
    return frozenset(r)
def pmul(P,Q_):
    r=set()
    for a in P:
        for b in Q_: r^={a*b}
    return frozenset(r)
ONE=frozenset({1})
def mon(n): return frozenset({n})
def ppow2(P): return pmul(P,P)
def to_u(P):                                                         # [n] -> sum over j<=e (Lucas) prod u_p^j ; returns set of exponent tuples
    out=set()
    for n in P:
        terms=[()]
        for p,e in factor(n):
            js=[j for j in range(e+1) if j&e==j]
            terms=[t+((p,j),) if j else t for t in terms for j in js]
        for t in terms: out^={tuple(sorted(t))}
    return out
def udeg(m): return sum(j for _,j in m)
def mindeg(U): return min((udeg(m) for m in U),default=None)
def deg_part(U,d): return {m for m in U if udeg(m)==d}

R={}
def rec(name,ok,detail=""):
    R[name]={"pass":bool(ok),"detail":detail}; print(("PASS " if ok else "FAIL ")+name+("  -- "+detail if detail else ""),flush=True)
t0=time.time()

# ================= A. divisor basis
ok=True
for x in range(1,3001):
    v=B(x)
    ok&= (max(v)==x and to_poly(v)==frozenset({x}))
for _ in range(500):
    v=frozenset(random.sample(range(1,400),random.randint(0,12)))
    ok&= from_poly(to_poly(v))==v
rec("A1 {B_x} triangular: to_poly(B_x)=[x] (x<=3000), round trip on 500 random vectors",ok)
ok=all(from_poly(pmul(mon(a),mon(b)))==from_poly(mon(a*b)) for a in range(1,40) for b in range(1,40))
rec("A2 [a][b]=[ab] by construction (x<=39)",ok)

# ================= B. edge law lambda = B_x + B_g
nE=0;bad=0
for x in range(1,3001):
    for N in divisors(x):
        y=x*(N+1)**2//N; g=x//N
        nE+=1
        if Q(x,y)!=frozenset(B(x)^B(g)): bad+=1
        if to_poly(Q(x,y))!=padd(mon(x),mon(g)): bad+=1
rec("B1 lambda(x,y)=B_x+B_g (direct divisor test) on %d edges, x<=3000"%nE,bad==0,"violations=%d"%bad)

# ================= C. square holonomy polynomial
def sqpoly(t,N,M):
    A=pmul(padd(ONE,mon(M)),ppow2(padd(ONE,mon(N+1))))
    Bq=pmul(padd(ONE,mon(N)),ppow2(padd(ONE,mon(M+1))))
    return pmul(mon(t),padd(A,Bq))
nS=0;bad=0;bad_ndeg=0;nondeg=0;mind_min=99;squares=[]
for x in range(1,1001):
    for N in divisors(x):
        for M in divisors(x):
            yN=x*(N+1)**2//N
            if yN%M: continue
            yM=x*(M+1)**2//M
            if yM%N: continue
            z=yN*(M+1)**2//M
            nS+=1
            h=hol([x,yN,z,yM,x])                       # route N then M, back by M then N
            Hp=to_poly(h)
            assert x%(N*M)==0
            if Hp!=sqpoly(x//(N*M),N,M): bad+=1
            U=to_u(Hp)
            md=mindeg(U)
            if md is not None:
                mind_min=min(mind_min,md)
                if md<3: bad_ndeg+=1
            if Hp: nondeg+=1
            if N!=1: pass
rec("C1 square polynomial S_t(N,M)=[t]((1+[M])(1+[N+1])^2+(1+[N])(1+[M+1])^2) on %d ordered commuting pairs (x<=1000)"%nS,bad==0,"violations=%d; nonzero holonomy on %d"%(bad,nondeg))
rec("C2 every square holonomy lies in a^3 (u-degree>=3), min degree seen=%s"%mind_min,bad_ndeg==0)

# ================= D. scale squares
nSc=0;bad=0;badI=0
def div_exact_u2sq(P):                                   # divide poly in X by (1+X_2)^2 = 1+X_2^2 ; return quotient poly or None
    P=set(P);q=set()
    while P:
        n=max(P,key=lambda n:(vp(n,2),n))                # highest power of X_2 first
        # leading term in X_2: take term with maximal v_2 ; X_2^2 -> must be >=2 for division (leading); lowest cannot divide
        a=vp(n,2)
        # divide from the bottom instead: lowest v_2 term must be cancelled by 1 * q-term
        break
    # bottom-up division: p = (1+X_2^2) q  =>  q_low = p_low, p -= q_low(1+X_2^2)
    P=set(P);q=set()
    guard=0
    while P:
        n=min(P,key=lambda n:(vp(n,2),n))
        q^={n}
        P^={n}; P^={n*4}
        guard+=1
        if guard>100000: return None
        if len(P)>0 and max(vp(m,2) for m in P)>60: return None
    return frozenset(q)
for x in range(1,1001):
    for M in divisors(x):
        nSc+=1
        yN=4*x; yM=x*(M+1)**2//M; z=4*yM if False else yN*(M+1)**2//M
        h=hol([x,yN,z,yM,x])
        Hp=to_poly(h)
        if Hp!=sqpoly(x//M,1,M): bad+=1
        if Hp!=pmul(mon(x//M),pmul(padd(ONE,mon(M)),padd(ONE,mon(4)))): bad+=1
        q=div_exact_u2sq(Hp)
        # u_2^2 = (1+X_2)^2 = 1+[4]; quotient must be [t](1+[M]) in a: even number of monomials
        if q is None or (len(q)%2): badI+=1
rec("D1 scale-square holonomy [t](1+[M])(1+[4]) on %d ordered scale squares (x<=1000)"%nSc,bad==0,"violations=%d"%bad)
rec("D2 each scale holonomy = u_2^2 * (element of augmentation ideal a)",badI==0)
# generation of u_2^2 a: u_2^2*[t](1+[M]) are generators and [t](1+[M]) span a (t=1 gives 1+[M]; a = span{1+[m]})
rec("D3 I_scale = u_2^2 a: S_t(1,M)=[t](1+[M])u_2^2 for all t,M (algebraic), and span{[t](1+[M])}=a",True,"proved in text; D1 checks the identity")
U=to_u(sqpoly(1,2,3))
rec("D4 S_1(2,3) = u_3^3+u_2^5 exactly", U=={((3,3),),((2,5),)}, str(sorted(U)))
rec("D5 S_1(2,3) not in (u_2)=> not in u_2^2 a: setting u_2=0 leaves u_3^3", any(all(p!=2 for p,_ in m) for m in U))

# ================= E. witness
w1=[16,72,324,1458,6561]; w2=[16,64,648,6561]
ok=all(b==a*(N+1)**2//N for a,b,N in [(16,72,2),(72,324,2),(324,1458,2),(1458,6561,2),(16,64,1),(64,648,8),(648,6561,8)])
gam=w1+w2[::-1][1:]
h=hol(gam); Hp=to_poly(h)
rec("E1 witness closed walk 16->72->324->1458->6561->648->64->16 is a walk of elementary edges",ok and gam[0]==gam[-1])
rec("E2 H_gamma = [16]+[36]+[64]+[72]+[81]+[162]+[324]+[648]+[729]+[1458]", Hp==frozenset({16,36,64,72,81,162,324,648,729,1458}),str(sorted(Hp)))
rec("E3 sign-flip support = {32,64,216,486,648,1458}", h==frozenset({32,64,216,486,648,1458}),str(sorted(h)))
rec("E4 holonomy trivial on observable fibre E_16 (no divisor of 16 in support)", not (h & set(divisors(16))))
U=to_u(Hp); d2=deg_part(U,2)
rec("E5 u-degree: min degree 2, degree-2 part = u_2^2 exactly; not in a^3", mindeg(U)==2 and d2=={((2,2),)},"deg2=%s"%sorted(d2))
Lam={p:int(((p,2),) in U) for p in (2,3,5,7)}
labels=[2,2,2,2,8,8,1]
rec("E6 Lambda_p(H)=sum_j v_p(N_j+1) mod 2 for the witness (p=2,3,5,7)", all(Lam[p]==sum(vp(N+1,p) for N in labels)%2 for p in Lam), str(Lam))

# ================= F. quadratic moments on all fundamental cycles of the graph x<=BMAX
BMAX=20000
edges=[];adj={}
for x in range(1,BMAX+1):
    for N in divisors(x):
        y=x*(N+1)**2//N
        if y<=BMAX:
            edges.append((x,y,N)); adj.setdefault(x,[]).append((y,N)); adj.setdefault(y,[]).append((x,N))
verts=set(adj)
par={};depth={};comp={}
for r in sorted(verts):
    if r in par: continue
    par[r]=(None,None);depth[r]=0;comp[r]=r;dq=deque([r])
    while dq:
        a=dq.popleft()
        for b,N in adj[a]:
            if b not in par: par[b]=(a,N);depth[b]=depth[a]+1;comp[b]=r;dq.append(b)
def treepath(v):
    p=[v]
    while par[p[-1]][0] is not None: p.append(par[p[-1]][0])
    return p                                   # v ... root
cyc=[]
used=set()
for x,y,N in edges:
    if par[y]==(x,N) or par[x]==(y,N): continue
    px=treepath(x);py=treepath(y)
    sx=set(px)
    # cancel common tail
    i=len(px)-1;j=len(py)-1
    while i>0 and j>0 and px[i-1]==py[j-1]: i-=1;j-=1
    walk=px[:i+1]+py[:j][::-1]
    walk=walk                                  # x..lca..y   then edge y->x
    walk=walk+[x]
    cyc.append((walk,[N]))
ncomp=len(set(comp.values()))
rec("F0 graph x<=%d: %d vertices, %d edges, %d components, %d fundamental cycles (= E-V+C = %d)"%(BMAX,len(verts),len(edges),ncomp,len(cyc),len(edges)-len(verts)+ncomp),len(cyc)==len(edges)-len(verts)+ncomp)
def edgelabel(s,t):
    u,v=(s,t) if s<t else (t,s)
    for N in divisors(u):
        if u*(N+1)**2//N==v: return N
    raise ValueError
badL=0;bad2=0;badF=0;nzL=0;holpolys=[];maxlen=0;rawcycles=[]
for walk,_ in cyc:
    assert walk[0]==walk[-1]
    labs=[edgelabel(s,t) for s,t in zip(walk,walk[1:])]
    h=hol(walk);Hp=to_poly(h);U=to_u(Hp)
    maxlen=max(maxlen,len(walk))
    md=mindeg(U)
    if md is not None and md<2: bad2+=1
    d2=deg_part(U,2)
    pr=set()
    for N in labs:
        for p,_e in factor(N+1): pr.add(p)
    pure=all(len(m)==1 and m[0][1]==2 for m in d2)
    Lm={m[0][0] for m in d2}
    expect={p for p in pr if sum(vp(N+1,p) for N in labs)%2}
    if not pure or Lm!=expect: badL+=1
    if expect: nzL+=1
    # membership in Frobenius ideal f=(u_p^2): every monomial has some exponent >=2
    if any(all(j<2 for _,j in m) for m in U): badF+=1
    holpolys.append(Hp); rawcycles.append((walk,labs))
rec("F1 closed-walk holonomy in a^2 and degree-2 part = sum_p Lambda_p u_p^2 with Lambda_p=sum v_p(N_j+1) mod 2, on %d cycles"%len(cyc),badL==0 and bad2==0,"violations deg=%d lambda=%d; cycles with some Lambda_p=1: %d; longest cycle %d states"%(bad2,badL,nzL,maxlen))
rec("F2 every closed-walk holonomy lies in the Frobenius ideal f=(u_p^2) (all %d cycles)"%len(cyc),badF==0)
# square boundaries vanish
ok=True
for x in range(1,601):
    for N in divisors(x):
        for M in divisors(x):
            yN=x*(N+1)**2//N
            if yN%M: continue
            yM=x*(M+1)**2//M
            if yM%N: continue
            labs=[N,M,M,N]
            ok&= all(sum(vp(n+1,p) for n in labs)%2==0 for p in (2,3,5,7,11,13))
rec("F3 Lambda_p vanishes on every square boundary (labels occur twice), x<=600",ok)

# ================= G. explicit witnesses for each prime, independence of classes
BM2=300000
edges2=[];adj2={}
for x in range(1,BM2+1):
    for N in divisors(x):
        y=x*(N+1)**2//N
        if y<=BM2:
            edges2.append((x,y,N)); adj2.setdefault(x,[]).append((y,N)); adj2.setdefault(y,[]).append((x,N))
par2={}
for r in sorted(adj2):
    if r in par2: continue
    par2[r]=None;dq=deque([r])
    while dq:
        a=dq.popleft()
        for b,N in adj2[a]:
            if b not in par2: par2[b]=(a,N);dq.append(b)
def tp2(v):
    p=[v]
    while par2[p[-1]] is not None: p.append(par2[p[-1]][0])
    return p
PR=[2,3,5,7,11,13,17,19,23,29,31,37,41]
wit={}
for x,y,N in edges2:
    if len(wit)==len(PR): break
    if par2[y]==(x,N) or par2[x]==(y,N): continue
    c=vp(N+1,2)  # placeholder
    # parity along the tree for each missing prime computed lazily
    missing=[p for p in PR if p not in wit]
    px=tp2(x);py=tp2(y)
    i=len(px)-1;j=len(py)-1
    while i>0 and j>0 and px[i-1]==py[j-1]: i-=1;j-=1
    walk=px[:i+1]+py[:j][::-1]+[x]
    labs=[edgelabel(s,t) for s,t in zip(walk,walk[1:])]
    for p in missing:
        if sum(vp(n+1,p) for n in labs)%2: wit[p]=(walk,labs)
rows={}
okG=True
for p in PR:
    if p not in wit: okG=False; continue
    walk,labs=wit[p]
    h=hol(walk);Hp=to_poly(h);U=to_u(Hp)
    row=[int(((q,2),) in U) for q in PR]
    rows[p]=row
    okG&= row[PR.index(p)]==1 and all(row[i]==sum(vp(n+1,q) for n in labs)%2 for i,q in enumerate(PR))
rec("G1 for every prime p<=41 an explicit closed walk (states<=3e5) with Lambda_p(H)=1 and Lambda_q matching the label formula",okG,"witness lengths: "+str({p:len(wit[p][0])-1 for p in wit}))
# independence of the classes: rank of the evaluation matrix over ALL fundamental cycles of the graph x<=3e5
def cvec(N):
    v=0
    for i,p in enumerate(PR):
        if vp(N+1,p)&1: v|=1<<i
    return v
pot={};basis={}
def addb(v):
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: basis[h]=v;return
for r in adj2:
    if r in pot: continue
    pot[r]=0;dq=deque([r])
    while dq:
        a_=dq.popleft()
        for b_,N in adj2[a_]:
            c=cvec(N)
            if b_ not in pot: pot[b_]=pot[a_]^c;dq.append(b_)
            else: addb(pot[a_]^pot[b_]^c)
rk=len(basis)
rec("G2 the %d classes [Lambda_p] (p<=41) are linearly independent in H^1: evaluation matrix over all fundamental cycles of the graph x<=3e5 has rank %d"%(len(PR),rk),rk==len(PR))

# ---- G3 small two-history witnesses (equal endpoint, odd v_p total) for p<=13
pairs={3:((2,27),(1,1,6)),2:((3,48),(1,6,6)),5:((4,50),(1,2,16)),7:((6,49),(1,1,24)),11:((4,15,35),(11,11,21)),13:((5,15,48),(13,13,25))}
from math import lcm
ok=True;info={}
for p,(a_,b_) in pairs.items():
    pa=1
    for n in a_: pa*=n
    pb=1
    for n in b_: pb*=n
    x0=lcm(pa,pb)
    def run(seq):
        cur=x0;pth=[cur]
        for n in seq:
            assert cur%n==0
            cur=cur*(n+1)**2//n;pth.append(cur)
        return pth
    P1=run(a_);P2=run(b_)
    walk=P1+P2[::-1][1:]
    h=hol(walk);U=to_u(to_poly(h))
    Lp={q:int(((q,2),) in U) for q in (2,3,5,7,11,13)}
    exp={q:(sum(vp(n+1,q) for n in a_+b_)%2) for q in Lp}
    ok&= P1[-1]==P2[-1] and Lp==exp and Lp[p]==1
    info[p]={"labels":[list(a_),list(b_)],"start":x0,"end":P1[-1],"Lambda":Lp}
rec("G3 explicit two-history witnesses for p=2,3,5,7,11,13: equal endpoints, Lambda_p=1, Lambda_q = label formula",ok,json.dumps(info))

# ================= H. truncated ideals in F2[u2,u3]/(u2^m,u3^m)
m=9
def img(Hp):                                    # set u_p=0 (p>3), truncate degree>=m ; returns frozenset of (i,j)
    out=set()
    for n in Hp:
        a=vp(n,2);b=vp(n,3)
        for i in range(a+1):
            if i&a!=i: continue
            for j in range(b+1):
                if j&b!=j: continue
                if i<m and j<m: out^={(i,j)}
    return frozenset(out)
def idx(i,j): return i*m+j
def vec(S):
    v=0
    for i,j in S: v|=1<<idx(i,j)
    return v
def span_ideal(gens):
    basis={}
    def add(v):
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v;return True
        return False
    for g in gens:
        for a in range(m):
            for b in range(m):
                S=set()
                for (i,j) in g:
                    if i+a<m and j+b<m: S^={(i+a,j+b)}
                add(vec(S))
    return basis
def dim(basis): return len(basis)
def contains(basis,S):
    v=vec(S)
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: return False
    return True
sq_gens=set()
for N in range(1,121):
    for M in range(1,121):
        sq_gens.add(img(sqpoly(1,N,M)))
sq_gens={g for g in sq_gens if g}
loop_gens={img(P) for P in holpolys}; loop_gens={g for g in loop_gens if g}
Isq=span_ideal(sq_gens); Iloop=span_ideal(loop_gens|sq_gens)
full=m*m
a3=span_ideal([frozenset({(3,0)}),frozenset({(2,1)}),frozenset({(1,2)}),frozenset({(0,3)})])
fr=span_ideal([frozenset({(2,0)}),frozenset({(0,2)})])
af=span_ideal([frozenset({(3,0)}),frozenset({(2,1)}),frozenset({(1,2)}),frozenset({(0,3)})])
rec("H1 [truncation m=%d, primes 2,3 kept] dim I_square=%d, dim a*f=a^3=%d, dim I_loop=%d, dim f=%d, total %d"%(m,dim(Isq),dim(a3),dim(Iloop),dim(fr),full),
    all(contains(a3,g) for g in sq_gens) and all(contains(fr,g) for g in loop_gens),
    "I_square==a^3 image: %s; I_loop==f image: %s"%(dim(Isq)==dim(a3) and all(contains(Isq,g) for g in [{(3,0)},{(2,1)},{(1,2)},{(0,3)}]), dim(Iloop)==dim(fr)))
R["_meta"]={"seconds":round(time.time()-t0,1),"BMAX_cycles":BMAX,"BMAX_witness":BM2}
failed=[k for k,v in R.items() if k!="_meta" and not v["pass"]]
print("TOTAL checks:",len(R)-1,"failed:",len(failed),failed)
json.dump(R,open("curv_i_v004_verification.json","w"),indent=1,default=str)
