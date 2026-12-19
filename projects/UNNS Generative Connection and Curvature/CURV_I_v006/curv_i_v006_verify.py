# CURV-I v006 verification: radical parity, covariant calculus, connection Laplacian.
import json, random, sys, time, itertools
import numpy as np
from collections import deque
exec(open('helpers4.py').read())       # divisors, factor, vp, hol, Q, to_poly, to_u, padd, pmul, mon, ...
random.seed(20261219)
R={}
def rec(name,ok,detail=""):
    R[name]={"pass":bool(ok),"detail":detail}; print(("PASS " if ok else "FAIL ")+name+("  -- "+detail if detail else ""),flush=True)
t0=time.time()
def rad(n):
    r=1
    for p,_ in factor(n): r*=p
    return r
def sqpoly(t,N,M):
    A=pmul(padd(ONE,mon(M)),ppow2(padd(ONE,mon(N+1))))
    Bq=pmul(padd(ONE,mon(N)),ppow2(padd(ONE,mon(M+1))))
    return pmul(mon(t),padd(A,Bq))
def rad_parity_ok(S):
    c={}
    for d in S: c[rad(d)]=c.get(rad(d),0)^1
    return not any(c.values())
def pp_counts(S):                              # per prime: (#even-exponent powers p^{2j}, #odd-exponent powers p^{2j+1}), pure prime powers only
    ev={};od={}
    for d in S:
        f=factor(d)
        if len(f)==1:
            p,a=f[0]
            if a%2==0: ev[p]=ev.get(p,0)^1
            else: od[p]=od.get(p,0)^1
    return ev,od

# ============ A. gradient and gain/loss
bad=0;n=0
for x in range(1,3001):
    for N in divisors(x):
        y=x*(N+1)**2//N;n+=1
        for p in (2,3,5,7,11,13):
            if vp(y,p)-vp(x,p)!=2*vp(N+1,p)-vp(N,p): bad+=1
        for d in range(1,40):
            a=lambda s:int(s%d==0)
            G=(1-a(x))*a(y);L=a(x)*(1-a(y))
            if a(y)-a(x)!=G-L: bad+=1
rec("A1 discrete gradient: nabla v_p = 2v_p(N+1)-v_p(N) and nabla a_d = G_d-L_d (%d edges, x<=3000)"%n,bad==0,"violations=%d"%bad)

# ============ B. gauge decomposition lambda = d0(phi) + mu, phi(x)=[x]
bad=0;n=0;badf=0
for x in range(1,801):
    for N in divisors(x):
        y=x*(N+1)**2//N;g=x//N;n+=1
        lam=to_poly(Q(x,y))
        mu=pmul(mon(g),ppow2(padd(ONE,mon(N+1))))
        if lam!=padd(mon(x),mon(y),mu): bad+=1
        if any(all(j<2 for _,j in m) for m in to_u(mu)): badf+=1
rec("B1 reflection cochain = gradient of the potential [x] plus a cochain mu(e)=[g](1+[N+1])^2 with values in the Frobenius ideal (%d edges, x<=800)"%n,bad==0 and badf==0,"violations=%d / %d"%(bad,badf))

# ============ C. sign-support laws on squares and fundamental cycles
sq=[]
for x in range(1,1001):
    for N in divisors(x):
        for M in divisors(x):
            yN=x*(N+1)**2//N
            if yN%M: continue
            yM=x*(M+1)**2//M
            if yM%N: continue
            sq.append((x,N,M,yN,yM,yN*(M+1)**2//M))
nbadR=0;nbadP=0;nbadS=0;nz=0
for x,N,M,yN,yM,z in sq:
    S=hol([x,yN,z,yM,x])
    if S: nz+=1
    if not rad_parity_ok(S): nbadR+=1
    ev,od=pp_counts(S)
    if any(ev.values()): nbadS+=1                      # Lambda_p(square)=0
    if any(od.values()): nbadP+=1                      # odd-exponent parity also even (follows from radical parity)
rec("C1 radical parity + prime-power parity on all %d commuting squares (%d nonzero): even per radical class, Lambda_p=#{p^{2j}}=0, odd-power parity even"%(len(sq),nz),nbadR==0 and nbadP==0 and nbadS==0,"violations %d/%d/%d"%(nbadR,nbadP,nbadS))

BMAX=20000
adj={}
for x in range(1,BMAX+1):
    for N in divisors(x):
        y=x*(N+1)**2//N
        if y<=BMAX: adj.setdefault(x,[]).append((y,N)); adj.setdefault(y,[]).append((x,N))
par={};croot={}
for r in sorted(adj):
    if r in par: continue
    par[r]=None;croot[r]=r;dq=deque([r])
    while dq:
        a=dq.popleft()
        for b,N in adj[a]:
            if b not in par: par[b]=(a,N);croot[b]=r;dq.append(b)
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
        cycles.append((croot[x],walk))
nbadR=0;nbadL=0
cyc_sets=[]
for r,walk in cycles:
    S=hol(walk);cyc_sets.append((r,S))
    if not rad_parity_ok(S): nbadR+=1
    Hp=to_poly(S);U=to_u(Hp)
    ev,od=pp_counts(S)
    pr={p for m in U if len(m)==1 and m[0][1]==2 for p in [m[0][0]]}
    if pr!={p for p,v in ev.items() if v}: nbadL+=1
rec("C2 radical parity and Lambda_p = #{p^{2j} in S} mod 2 on all %d fundamental cycles (x<=20000)"%len(cycles),nbadR==0 and nbadL==0,"violations %d/%d"%(nbadR,nbadL))

# ============ D. membership criteria equal ideal membership (random supports)
def in_f(S):
    U=to_u(to_poly(frozenset(S)))
    return all(any(j>=2 for _,j in m) for m in U)
def in_af(S):
    U=to_u(to_poly(frozenset(S)))
    return all(any(j>=2 for _,j in m) and udeg(m)>=3 for m in U)
def sq_crit(S):
    if not rad_parity_ok(S): return False
    ev,_=pp_counts(S); return not any(ev.values())
bad1=bad2=0;npar=0;nsq=0;N_=0
for _ in range(6000):
    k=random.randint(1,8)
    pool=random.choice([range(1,40),[2,4,6,8,12,16,18,24,3,9,27,5,10,20,36],[2,3,4,6,8,9,12,16]])
    S=set(random.sample(list(pool),min(k,len(list(pool)))))
    if random.random()<0.5:                         # force radical parity by adding p*d partners
        for d in list(S):
            if d>1:
                p=factor(d)[0][0]; S^={d*p}
    N_+=1
    pc=rad_parity_ok(S); sc=sq_crit(S)
    npar+=pc; nsq+=sc
    if in_f(S)!=pc: bad1+=1
    if in_af(S)!=sc: bad2+=1
rec("D1 sign support lies in f iff radical parity; lies in a*f iff parity and Lambda_p=0 for all p (%d random supports; %d with parity, %d square-type)"%(N_,npar,nsq),bad1==0 and bad2==0,"violations %d/%d"%(bad1,bad2))
tab={(2,4):(True,False),(6,12):(True,True),(2,3):(False,False),(2,4,6):(False,False),(2,4,6,12):(True,False),(2,8):(True,True)}
ok=all((rad_parity_ok(S),sq_crit(S))==v for S,v in tab.items())
rec("D2 the examples {2,4},{6,12},{2,3},{2,4,6},{2,4,6,12} (group elements: yes,yes,no,no,yes) and {2,8} (square-generated), {2,4} not square-generated",ok)

# ============ E. explicit certificates in F2-spans
def span_solve(gens,target):
    idx={}
    def vec(P):
        v=0
        for m in P:
            if m not in idx: idx[m]=len(idx)
            v|=1<<idx[m]
        return v
    basis={}
    for gi,g in enumerate(gens):
        v=vec(g);c=1<<gi
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h][0];c^=basis[h][1]
            else: basis[h]=(v,c);break
    v=vec(target);c=0
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h][0];c^=basis[h][1]
        else: return None
    return c
sqgens=[];sqlab=[]
for N in range(1,13):
    for M in range(1,N+1):
        for t in range(1,41):
            sqgens.append(sqpoly(t,N,M));sqlab.append((t,N,M))
tgt28=from_poly  # unused
T28=to_poly(frozenset({2,8}));T24=to_poly(frozenset({2,4}))
c28=span_solve(sqgens,T28)
ok=False
if c28 is not None:
    used=[sqlab[i] for i in range(len(sqgens)) if c28>>i&1]
    tot=frozenset()
    for i in range(len(sqgens)):
        if c28>>i&1: tot=padd(tot,sqgens[i])
    ok=(from_poly(tot)==frozenset({2,8}))
rec("E1 {2,8} is a sum of square holonomies (explicit certificate, %d squares: %s)"%(len(used) if c28 is not None else 0,used[:6] if c28 is not None else None),ok)
c24=span_solve(sqgens,T24)
rec("E2 {2,4} is not in the span of the %d square holonomies S_t(N,M), N,M<=12, t<=40"%len(sqgens),c24 is None)
cyclegens=[to_poly(S) for r,S in cyc_sets]
c24b=span_solve(sqgens+cyclegens,T24)
okb=False
if c24b is not None:
    tot=frozenset()
    gl=sqgens+cyclegens
    for i in range(len(gl)):
        if c24b>>i&1: tot=padd(tot,gl[i])
    okb=from_poly(tot)==frozenset({2,4})
    ncyc_used=sum(1 for i in range(len(sqgens),len(gl)) if c24b>>i&1)
rec("E3 {2,4} is a sum of square and closed-walk holonomies from the finite generator set (explicit certificate)"+(", %d cycle holonomies used"%ncyc_used if c24b is not None else ""),okb)

# ============ F. covariant calculus
def Qs(s,t):                                    # diagonal sign map on the label window as frozenset of flipped labels
    return Q(s,t)
def apply(Sset,v):                              # v: dict label->value
    return {d:(-val if d in Sset else val) for d,val in v.items()}
def addv(a,b,sgn=1):
    r=dict(a)
    for k,val in b.items(): r[k]=r.get(k,0)+sgn*val
    return r
def path_transport(path,i,l):                   # product of Q along steps i..l-1 as flip set (xor)
    s=set()
    for k in range(i,l): s^=Q(path[k],path[k+1])
    return s
def rand_vec(keys): return {d:random.randint(-9,9) for d in keys}
bad=0;n=0
for _ in range(3000):
    x=random.randint(1,300);L=random.randint(1,7)
    path=[x]
    for _ in range(L):
        cur=path[-1]
        opts=[(cur*(N+1)**2//N) for N in divisors(cur) if cur*(N+1)**2//N<10**7]
        back=[]
        for N in range(1,200):
            if cur*N%((N+1)**2)==0 and cur//((N+1)**2)*N>=1 and cur%((N+1)**2)==0:
                back.append(cur//((N+1)**2)*N)
        c=opts+back
        if not c: break
        path.append(random.choice(c))
    if len(path)<2: continue
    keys=set(range(1,25))|set(divisors(path[0]))
    s={xv:rand_vec(keys) for xv in set(path)}
    tot={d:0 for d in keys}
    for i in range(1,len(path)):
        ds=addv(s[path[i]],apply(Q(path[i-1],path[i]),s[path[i-1]]),-1)       # d_Q^0 s(x_{i-1}->x_i)
        tr=apply(path_transport(path,i,len(path)-1),ds)                          # transport to the end
        tot=addv(tot,tr)
    expect=addv(s[path[-1]],apply(path_transport(path,0,len(path)-1),s[path[0]]),-1)
    n+=1
    if any(tot[d]!=expect[d] for d in keys): bad+=1
rec("F1 telescoping: I_Q(d_Q^0 s,gamma)=s(x_l)-Q_gamma s(x_0) on %d random walks (forward and backward steps)"%n,bad==0,"violations=%d"%bad)

def adm_set(s,labs): return {d for d in labs if s%d==0}
bad=0;bad2=0;ndir=0;badK=0
for x,N,M,yN,yM,z in sq:
    labs=divisors(x)                            # observable fibre E_x
    keys=set(labs)|{5,7,11,13,17}
    s={d:random.randint(-9,9) for d in keys}
    # route N then M, route M then N
    QNM=Q(x,yN)^Q(yN,z); QMN=Q(x,yM)^Q(yM,z)
    cNM=apply(QNM,s);cMN=apply(QMN,s)
    # d1 d0 s = (s(z)-Q_NM s(x)) - (s(z)-Q_MN s(x)) computed from the definition via transported edge fields
    def I(p,sx):
        t=set();res={d:0 for d in keys}
        for i in range(1,len(p)):
            ds=addv(sx[p[i]],apply(Q(p[i-1],p[i]),sx[p[i-1]]),-1)
            res=addv(res,apply(path_transport(p,i,len(p)-1),ds))
        return res
    sx={x:s,yN:rand_vec(keys),yM:rand_vec(keys),z:rand_vec(keys)}
    lhs=addv(I([x,yN,z],sx),I([x,yM,z],sx),-1)
    H=QNM^QMN
    rhs=apply(QMN,addv(sx[x],apply(H,sx[x]),-1))
    if any(lhs[d]!=rhs[d] for d in keys): bad+=1
    # K*K from the discrepancy of the two projection transports on E_x
    r1=adm_set(yN,labs); r1=adm_set(z,r1)
    r2=adm_set(yM,labs); r2=adm_set(z,r2)
    KK=r1^r2                                   # K=P_NM-P_MN diagonal 0/+-1 ; K*K = projection onto symmetric difference
    Hobs={d for d in labs if d in H}
    if KK!=Hobs: badK+=1
    sE={d:sx[x][d] for d in labs}
    lhsE={d:lhs[d] for d in labs}
    rhsE=apply(QMN,{d:(2*sE[d] if d in KK else 0) for d in labs})
    if any(lhsE[d]!=rhsE[d] for d in labs): bad2+=1
    ndir+=len(labs)
rec("F2 curvature identity d_Q^1 d_Q^0 s = Q_{MN}(I-H) s on %d commuting squares (ambient vectors)"%len(sq),bad==0,"violations=%d"%bad)
rec("F3 on E_x: H|E_x = I-2K*K with K=P_NM-P_MN, and d_Q^1 d_Q^0 s = 2 Q_{MN} K*K s: %d squares, %d direction checks"%(len(sq),ndir),bad2==0 and badK==0,"violations=%d/%d"%(bad2,badK))

# ============ G. connection Laplacian
def build_component(root,B):
    seen={root};dq=deque([root]);E=[]
    while dq:
        a=dq.popleft()
        for N in divisors(a):
            y=a*(N+1)**2//N
            if y<=B:
                E.append((a,y))
                if y not in seen: seen.add(y);dq.append(y)
        for N in range(1,int(B**.5)+2):
            if a%((N+1)**2)==0:
                x=a//((N+1)**2)*N
                if x>=1 and x%N==0:
                    E.append((x,a))
                    if x not in seen: seen.add(x);dq.append(x)
    return sorted(seen),sorted(set(E))
states,E=build_component(1,600)
idx={s:i for i,s in enumerate(states)}
W=list(range(1,13))                      # label window
nS=len(states);nW=len(W)
# full operator on V_window^{states}: Delta_Q s(x)=sum_{y~x}(s(x)-Q_{y->x}s(y)); d0 matrix
d0=np.zeros((len(E)*nW,nS*nW))
for ei,(a,b) in enumerate(E):
    fl=Q(a,b)
    for k,d in enumerate(W):
        row=ei*nW+k
        d0[row,idx[b]*nW+k]+=1
        d0[row,idx[a]*nW+k]-=(-1 if d in fl else 1)
Lap_adj=d0.T@d0
Lap=np.zeros((nS*nW,nS*nW))
nbr={s:[] for s in states}
for a,b in E: nbr[a].append(b);nbr[b].append(a)
for xs in states:
    for ys in nbr[xs]:
        a,b=(xs,ys) if ys>xs else (ys,xs)
        fl=Q(a,b)
        for k,d in enumerate(W):
            Lap[idx[xs]*nW+k,idx[xs]*nW+k]+=1
            Lap[idx[xs]*nW+k,idx[ys]*nW+k]-=(-1 if d in fl else 1)
rec("G1 Delta_Q (defined edgewise) equals (d_Q^0)^* d_Q^0 on the component of 1 in x<=600 (%d states, %d edges, window of %d labels), symmetric PSD"%(nS,len(E),nW),np.allclose(Lap,Lap_adj) and np.allclose(Lap,Lap.T) and np.linalg.eigvalsh(Lap).min()>-1e-9)
ev=np.linalg.eigvalsh(Lap)
nker=int(np.sum(np.abs(ev)<1e-9))
# expected: per direction d, kernel dim 1 iff all cycles balanced
parent={s:s for s in states}
def f_(a):
    while parent[a]!=a:
        parent[a]=parent[parent[a]];a=parent[a]
    return a
bal=0;unb=[]
for k,d in enumerate(W):
    # signed graph balance: BFS 2-colouring
    col={states[0]:0};dq=deque([states[0]]);ok=True
    adjl={s:[] for s in states}
    for a,b in E:
        sg=1 if d in Q(a,b) else 0
        adjl[a].append((b,sg));adjl[b].append((a,sg))
    while dq:
        a=dq.popleft()
        for b,sg in adjl[a]:
            if b not in col: col[b]=col[a]^sg;dq.append(b)
            elif col[b]!=col[a]^sg: ok=False
    if ok: bal+=1
    else: unb.append(d)
rec("G2 dim ker Delta_Q = number of window directions with trivial holonomy on the (connected) component: %d = %d; unbalanced directions %s"%(nker,bal,unb),nker==bal)
# cycle spectra
def cyc_spec(signs):
    n=len(signs);Mx=np.zeros((n,n))
    for i in range(n):
        j=(i+1)%n
        Mx[i,i]+=1;Mx[j,j]+=1
        Mx[i,j]-=signs[i];Mx[j,i]-=signs[i]
    return np.linalg.eigvalsh(Mx)
x0=6;yN=27;yM=32;z=144
cyc=[6,27,144,32,6]
res={}
H6=hol(cyc)
okS=True
for d in (1,2,3,6):
    signs=[-1 if d in Q(a,b) else 1 for a,b in zip(cyc,cyc[1:])]
    hol_d=1
    for sg in signs: hol_d*=sg
    sp=cyc_spec(signs)
    exp=[0,2,2,4] if hol_d==1 else [2-2**.5,2-2**.5,2+2**.5,2+2**.5]
    res[d]=(hol_d,[round(v,6) for v in sp])
    okS&=np.allclose(sp,exp)
rec("G3 spectrum of the four-edge cycle 6->27->144->32->6 per direction: e1,e6 holonomy +1 spectrum {0,2,2,4}; e2,e3 holonomy -1 spectrum {2-sqrt2 (x2), 2+sqrt2 (x2)}",okS and all(res[d][0]==(1 if d in (1,6) else -1) for d in res),str(res))
ok=all(np.allclose(np.sort(cyc_spec([1]*(n-1)+[-1])),np.sort([2-2*np.cos((2*k+1)*np.pi/n) for k in range(n)])) and np.allclose(np.sort(cyc_spec([1]*n)),np.sort([2-2*np.cos(2*np.pi*k/n) for k in range(n)])) for n in range(3,13))
rec("G4 cycle formulas: holonomy +1: 2-2cos(2pi k/n); holonomy -1: 2-2cos((2k+1)pi/n), lowest eigenvalue 2-2cos(pi/n) (n=3..12)",ok)

# ============ H. finite observation and parallel directions in the component of 1 (graph x<=150000)
BH=150000
adjH={}
for x in range(1,BH+1):
    for N in divisors(x):
        y=x*(N+1)**2//N
        if y<=BH: adjH.setdefault(x,[]).append((y,N)); adjH.setdefault(y,[]).append((x,N))
parH={1:None};dq=deque([1])
while dq:
    a_=dq.popleft()
    for b_,N in adjH[a_]:
        if b_ not in parH: parH[b_]=(a_,N);dq.append(b_)
def tpH(v):
    p=[v]
    while parH[p[-1]] is not None: p.append(parH[p[-1]][0])
    return p
setsH=[]
for x in sorted(parH):
    for y,N in adjH[x]:
        if y<=x or y not in parH: continue
        if parH[y] and parH[y][0]==x and parH[y][1]==N: continue
        if parH[x] and parH[x][0]==y and parH[x][1]==N: continue
        px=tpH(x);py=tpH(y)
        i=len(px)-1;j=len(py)-1
        while i>0 and j>0 and px[i-1]==py[j-1]: i-=1;j-=1
        setsH.append(hol(px[:i+1]+py[:j][::-1]+[x]))
flipped=set()
for S in setsH: flipped|=S
miss=[d for d in range(2,61) if d not in flipped]
miss50=[d for d in miss if d<=50]
rec("H1 component of 1 in x<=%d (%d states, %d fundamental cycles): label 1 never flipped; labels 2..50 all flipped by closed walks; among 2..60 not yet reached at this bound: %s"%(BH,len(parH),len(setsH),miss),1 not in flipped and len(miss50)==0)
LAB=list(range(2,51));rows=[]
for S in setsH:
    v=0
    for d in S:
        if 2<=d<=50: v|=1<<(d-2)
    rows.append(v)
basis={}
for v in rows:
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h]
        else: basis[h]=v;break
rec("H2 projection of the closed-walk holonomy group of the component of 1 (x<=%d) onto labels 2..50 has rank %d of %d"%(BH,len(basis),len(LAB)),len(basis)==len(LAB))
okW=True
for _ in range(300):
    Fw=set(random.sample(range(1,200),random.randint(1,20)))
    pat={d for d in Fw if d>1 and random.random()<0.5}
    S=set(pat)
    for d in pat:
        p=factor(d)[0][0];dd=d
        while dd in Fw or dd in S: dd*=p
        S.add(dd)
    okW&= rad_parity_ok(S) and (S&Fw)==pat
rec("H3 any sign pattern on a finite window F (1 not flipped) is the trace of a parity-satisfying support (partners p^k d outside F), 300 random windows",okW)

R["_meta"]={"seconds":round(time.time()-t0,1)}
failed=[k for k,v in R.items() if k!="_meta" and not v["pass"]]
print("TOTAL checks:",len(R)-1,"failed:",len(failed),failed)
json.dump(R,open("curv_i_v006_verification.json","w"),indent=1,default=str)
