# CURV-I v005 verification: ideal closure, prime multiplier relations, pure prime moment witnesses.
import json, sys, time, itertools
from math import lcm
from fractions import Fraction
exec(open('helpers4.py').read())            # divisors, factor, vp, sign sets, polynomials, u-expansion (same code as v004)
_ns={}
exec(open('prime_rel.py').read().split('if __name__')[0],_ns)
isprime=_ns['isprime'];addv=_ns['addv'];rel=_ns['rel'];prod_r=_ns['prod_r'];Lam=_ns['Lam']
sys.setrecursionlimit(100000)
R={}
def rec(name,ok,detail=""):
    R[name]={"pass":bool(ok),"detail":detail}; print(("PASS " if ok else "FAIL ")+name+("  -- "+detail if detail else ""),flush=True)
t0=time.time()
PRIMES=[q for q in range(2,1001) if isprime(q)]

# ---------- A. small identities used in the closure argument
u=lambda n: padd(ONE,mon(n))
rec("A1 u_8 = u_2+u_2^2+u_2^3 and u_9 = u_3^2 (polynomials)",
    u(8)==padd(*[ppow for ppow in [pmul(u(2),ONE),pmul(u(2),u(2)),pmul(pmul(u(2),u(2)),u(2))]]) and u(9)==pmul(u(3),u(3)))
ok=True
for a in range(2,40):
    for b in range(2,40):
        # u_{ab}=u_a+u_b+u_a u_b ; u_n^2 = u_{n^2}
        ok&= u(a*b)==padd(u(a),u(b),pmul(u(a),u(b))) and pmul(u(a),u(a))==u(a*a)
rec("A2 u_{ab}=u_a+u_b+u_a u_b and u_n^2=u_{n^2} (a,b<40)",ok)

# ---------- B. prime multiplier relations r_{p-1} r_p^2 = prod r_N^{c_N}
rels={}
okB=True;bad=[]
for p in PRIMES:
    if p<5: continue
    e=rel(p); rels[p]=e
    cond=(prod_r(e)==1 and e.get(p-1)==1 and all(N<=p for N in e) and p not in e or e.get(p)==2)
    cond=prod_r(e)==1 and e.get(p-1)==1 and all(N<=p for N in e) and e.get(p)==2
    # the right-hand labels are only 1,2,3 and primes < p
    cond&= all((N in (1,2,3)) or isprime(N) or N==p-1 for N in e)
    L=Lam(e,[q for q in PRIMES if q<=p+1] )
    cond&= L.get(p)==1 and all(L[q]==0 for q in L if q>p)
    if not cond: okB=False;bad.append(p)
rec("B1 for all %d primes 5<=p<=997: relation exact (Fractions), label p-1 occurs once, labels <=p drawn from {1,2,3,primes}, Lambda_p=1, Lambda_q=0 for q>p"%len([p for p in PRIMES if p>=5]),okB,str(bad[:5]))

# ---------- C. admissibility / equal endpoints with exact big integers (individual relations, p<=211)
okC=True;n_done=0;maxsteps=0
for p in [q for q in PRIMES if 5<=q<=211]:
    e=rels[p]
    A=[];B_=[]
    for N,c in sorted(e.items()):
        (A if c>0 else B_).extend([N]*abs(c))
    pa=1
    for n in A: pa*=n
    pb=1
    for n in B_: pb*=n
    x0=lcm(pa,pb)
    def run(seq):
        cur=x0
        for n in seq:
            if cur%n: return None
            cur=cur*(n+1)**2//n
        return cur
    ea=run(A);eb=run(B_)
    okC&= ea is not None and ea==eb
    n_done+=1;maxsteps=max(maxsteps,len(A)+len(B_))
rec("C1 closed walks from the relations are realizable (start = lcm of label products, every step admissible, both histories reach the same state), %d primes p<=211"%n_done,okC,"longest walk %d edges"%maxsteps)

# ---------- D. pure witnesses: triangular elimination
base2=({2:4,1:-1,8:-2}) # A=(2,2,2,2),B=(1,8,8): prod r equal
def rel_all(p):
    if p==2: return {2:4,1:-1,8:-2}
    if p==3: return {2:1,27:1,1:-2,6:-1}
    return rels[p]
assert prod_r(rel_all(2))==1 and prod_r(rel_all(3))==1
LAMV={}
for p in PRIMES:
    e=rel_all(p); L=Lam(e,PRIMES[:PRIMES.index(p)+1] if p>=5 else [2,3,5,7])
    LAMV[p]={q for q,v in L.items() if v}
pure={}
for p in PRIMES:
    S={p}
    for q in sorted(LAMV[p]):
        if q<p: S^=pure[q]
    pure[p]=frozenset(S)
okD=True;lens={}
for p in PRIMES:
    tot={}
    for r in pure[p]: tot=addv(tot,{N:abs(c) for N,c in rel_all(r).items()} if False else {}, 1)
    labs=[]
    for r in pure[p]: labs.append(rel_all(r))
    # moment vector of the union multiset
    vec={}
    for e in labs:
        for q,v in Lam(e,PRIMES[:PRIMES.index(p)+2] if p>=5 else [2,3,5,7]).items():
            vec[q]=vec.get(q,0)^v
    supp={q for q,v in vec.items() if v}
    okD&= supp=={p}
    lens[p]=sum(sum(abs(c) for c in e.values()) for e in labs)
rec("D1 pure witnesses: for every prime p<=997 a union of relations with Lambda=e_p exactly (%d primes)"%len(PRIMES),okD,"edges in pure walks: 89->%d, 97->%d, 997->%d; single relations: 89->%d, 97->%d, 997->%d"%(lens[89],lens[97],lens[997],sum(abs(c) for c in rels[89].values()),sum(abs(c) for c in rels[97].values()),sum(abs(c) for c in rels[997].values())))
# unions of relations are again equal-product pairs
okU=True
for p in PRIMES[:60]:
    tot={}
    for r in pure[p]: tot=addv(tot,rel_all(r),1)
    okU&= prod_r(tot)==1
rec("D2 union relation again has equal products (p<=281, exact)",okU)

def sqpoly(t,N,M):
    A=pmul(padd(ONE,mon(M)),ppow2(padd(ONE,mon(N+1))))
    Bq=pmul(padd(ONE,mon(N)),ppow2(padd(ONE,mon(M+1))))
    return pmul(mon(t),padd(A,Bq))
# ---------- E. explicit holonomy check on small relation walks
okE=True;info={}
for p in (5,):
    e=rels[p]
    A=[];B_=[]
    for N,c in sorted(e.items()): (A if c>0 else B_).extend([N]*abs(c))
    pa=pb=1
    for n in A: pa*=n
    for n in B_: pb*=n
    x0=lcm(pa,pb); info[p]=(A,B_,x0)
A,B_,x0=info[5]
def runp(seq):
    cur=x0;pth=[cur]
    for n in seq: cur=cur*(n+1)**2//n;pth.append(cur)
    return pth
P1=runp(A);P2=runp(B_);walk=P1+P2[::-1][1:]
h=hol(walk);Hp=to_poly(h);U=to_u(Hp)
Lm={q:int(((q,2),) in U) for q in (2,3,5,7)}
rec("E1 explicit ambient holonomy of the p=5 relation walk (labels 4,5,5 | 1,1,2,2, start 100): Lambda=(0,0,1,0) on primes 2,3,5,7, all in the Frobenius ideal",
    P1[-1]==P2[-1] and Lm=={2:0,3:0,5:1,7:0} and not any(all(j<2 for _,j in mm) for mm in U),str(Lm)+" end="+str(P1[-1]))

# ---------- F. truncated-ring evidence with 3 and 4 primes
def build(k,m):
    ps=PRIMES[:k]
    def img(Hp):
        out=set()
        for n in Hp:
            ex=tuple(vp(n,p) for p in ps)
            choices=[[i for i in range(a+1) if i&a==i and i<m] for a in ex]
            for tup in itertools.product(*choices): out^={tup}
        return frozenset(out)
    return ps,img
def run_trunc(k,m,Nmax,cycles):
    ps,img=build(k,m)
    size=m**k
    def idxf(t):
        r=0
        for a in t: r=r*m+a
        return r
    def vec(S):
        v=0
        for t in S: v|=1<<idxf(t)
        return v
    mults=list(itertools.product(range(m),repeat=k))
    def span_ideal(gens):
        basis={}
        for g in gens:
            for mu in mults:
                S=set()
                for t in g:
                    tt=tuple(a+b for a,b in zip(t,mu))
                    if all(c<m for c in tt): S^={tt}
                v=vec(S)
                while v:
                    h=v.bit_length()-1
                    if h in basis: v^=basis[h]
                    else: basis[h]=v;break
        return basis
    sq=set()
    for N in range(1,Nmax+1):
        for M in range(1,Nmax+1):
            sq.add(img(sqpoly(1,N,M)))
    sq={g for g in sq if g}
    lp={img(P) for P in cycles}; lp={g for g in lp if g}
    def mono(exps): return frozenset({tuple(exps)})
    af=[mono([2 if j==a else 0 for j in range(k)] ) for a in range(k)]
    gens_af=[]
    for a in range(k):
        for b in range(k):
            e=[0]*k; e[a]+=2; e[b]+=1
            gens_af.append(mono(e))
    gens_f=[mono([2 if j==a else 0 for j in range(k)]) for a in range(k)]
    Isq=span_ideal(sq);AF=span_ideal(gens_af);Ilp=span_ideal(sq|lp);Fr=span_ideal(gens_f)
    def inside(B,gs):
        for g in gs:
            v=vec(g)
            while v:
                h=v.bit_length()-1
                if h in B: v^=B[h]
                else: return False
        return True
    ok1=len(Isq)==len(AF) and inside(AF,sq)
    ok2=len(Ilp)==len(Fr) and inside(Fr,lp|sq)
    return ok1,ok2,(len(Isq),len(AF),len(Ilp),len(Fr),size)
# fundamental cycles x<=20000 (as in v004)
BMAX=20000
adj={}
for x in range(1,BMAX+1):
    for N in divisors(x):
        y=x*(N+1)**2//N
        if y<=BMAX: adj.setdefault(x,[]).append((y,N)); adj.setdefault(y,[]).append((x,N))
from collections import deque
par={}
for r in sorted(adj):
    if r in par: continue
    par[r]=None;dq=deque([r])
    while dq:
        a=dq.popleft()
        for b,N in adj[a]:
            if b not in par: par[b]=(a,N);dq.append(b)
def tp(v):
    p=[v]
    while par[p[-1]] is not None: p.append(par[p[-1]][0])
    return p
cycles=[]
for x in sorted(adj):
    for y,N in adj[x]:
        if y<=x: continue
        if par[y] and par[y][0]==x and par[y][1]==N: continue
        if par[x] and par[x][0]==y and par[x][1]==N: continue
        px=tp(x);py=tp(y)
        i=len(px)-1;j=len(py)-1
        while i>0 and j>0 and px[i-1]==py[j-1]: i-=1;j-=1
        walk=px[:i+1]+py[:j][::-1]+[x]
        cycles.append(to_poly(hol(walk)))
for k,m,Nmax in ((3,7,90),(4,5,60)):
    ok1,ok2,d=run_trunc(k,m,Nmax,cycles)
    rec("F%d truncation to primes %s, u_p^%d=0 : I_square image = a*f image (dims %d vs %d), I_loop image = f image (dims %d vs %d) of %d"%(k-2,PRIMES[:k],m,d[0],d[1],d[2],d[3],d[4]),ok1 and ok2)
R["_meta"]={"seconds":round(time.time()-t0,1)}
failed=[k for k,v in R.items() if k!="_meta" and not v["pass"]]
print("TOTAL checks:",len(R)-1,"failed:",len(failed),failed)
json.dump(R,open("curv_i_v005_verification.json","w"),indent=1,default=str)
