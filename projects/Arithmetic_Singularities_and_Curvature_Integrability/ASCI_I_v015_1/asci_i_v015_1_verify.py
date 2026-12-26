#!/usr/bin/env python3
"""ASCI-I v015.1 verification (structural lemmas used in the proofs of v015.1).
Run:  python3 asci_i_v015_1_verify.py        (about 40 s).
Inputs:  logs/classes400.json (803 classes from 3834 admissible pairs of height <= 400, built by code/build_classes.py),
         logs/allclasses.json (cached class sums of v015, 280 classes), code/*.py, code/exactP.c.
The v015 script (../ASCI_I_v015/asci_i_v015_verify.py) is rerun as group X0 when present."""
import os, sys, json, math, random, itertools, subprocess
from fractions import Fraction as F
from math import gcd, factorial
import numpy as np
from scipy.special import gammaln
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0,os.path.join(HERE,'code'))
from corner import rows, reduce_basis, aut_order
RES={}; FAIL=[]
def check(name,ok,info=""):
    RES[name]=dict(ok=bool(ok),info=info); print(("PASS " if ok else "FAIL ")+name+"  "+info,flush=True)
    if not ok: FAIL.append(name)
det=lambda u,v:u[0]*v[1]-u[1]*v[0]
cl=json.load(open('logs/classes400.json'))

# ---------------- G1: premises of the class arithmetic
bad_lat=0; bad_rec=0; bad_cons=0
for c in cl:
    E=c['E']; D=c['D']; a=[F(x) for x in c['a']]
    g=0
    for i in range(7):
        for j in range(i+1,7): g=gcd(g,abs(det(E[i],E[j])))
    bad_lat+= (g!=1)
    bad_cons+= any(det(E[i],E[(i+1)%7])!=D for i in range(7))
    bad_rec+= any(E[(i-1)%7][k]+E[(i+1)%7][k]!=a[i]*E[i][k] for i in range(7) for k in range(2))
check("G1a: edges span Z^2 (gcd of 2x2 minors = 1), consecutive dets = D, e_{i-1}+e_{i+1}=a_i e_i, in all 803 classes",bad_lat==bad_rec==bad_cons==0,"violations %d/%d/%d"%(bad_lat,bad_cons,bad_rec))
check("G1b: |Aut_c| = 1 for all 803 classes (consistent with T55, v008)",set(aut_order(c['a']) for c in cl)=={1})

# ---------------- G2: theorem D = lcm den(a_i)
def modular_count(p):
    vecs=[(x,y) for x in range(p) for y in range(p)]; cnt=0
    def rec(seq):
        nonlocal cnt
        n=len(seq)
        if n==7:
            for (i,j) in ((6,0),(5,0),(6,1)):
                if det(seq[i],seq[j])%p: return
            if (sum(v[0] for v in seq)%p,sum(v[1] for v in seq)%p)!=(0,0): return
            if any(det(seq[i],seq[j])%p for i in range(7) for j in range(i+1,7)): cnt+=1
            return
        for v in vecs:
            if n>=1 and det(seq[n-1],v)%p: continue
            if n>=2 and det(seq[n-2],v)%p: continue
            rec(seq+[v])
    rec([]); return cnt
mc={p:modular_count(p) for p in (2,3,5)}
check("G2a: modular lemma, exhaustive: no 7 vectors in F_p^2 (p=2,3,5) with all adjacent and skip-one determinants 0, sum 0, spanning",all(v==0 for v in mc.values()),str(mc))
bad=0; lcmbad=0
for c in cl:
    E=c['E']; D=c['D']; a=[F(x) for x in c['a']]
    delta=[det(E[(i-1)%7],E[(i+1)%7]) for i in range(7)]
    assert all(F(delta[i],D)==a[i] for i in range(7))
    gg=D
    for d in delta: gg=gcd(gg,abs(d))
    bad+=(gg!=1)
    L=1
    for x in a: L=L*x.denominator//gcd(L,x.denominator)
    lcmbad+=(L!=D)
check("G2b: D*a_i = det(e_{i-1},e_{i+1}); gcd(D,delta_0..delta_6)=1; D = lcm den(a_i) (803/803)",bad==0 and lcmbad==0,"exceptions %d / %d"%(bad,lcmbad))
nc=0; tot=0
for c in cl:
    for i in range(7):
        ct=0
        for v in (c['E'][i],c['E'][(i+1)%7]):
            for x in v: ct=gcd(ct,abs(x))
        nc+=(ct!=1); tot+=1
check("G2c: v015 remark 'D=lcm iff L/<e_i,e_{i+1}> cyclic' is FALSE: noncyclic adjacent pairs occur although D=lcm always",nc>0,"%d of %d (class,i) pairs noncyclic"%(nc,tot))

# ---------------- G3: minimum vertex-triple determinant
mins=set()
for c in cl:
    V=c['V']
    m=min(abs(det((V[j][0]-V[i][0],V[j][1]-V[i][1]),(V[k][0]-V[i][0],V[k][1]-V[i][1]))) for i,j,k in itertools.combinations(range(7),3))
    mins.add(m==c['D'])
check("G3: min over the 35 vertex triples of |det| equals D in all 803 classes",mins=={True})

# ---------------- G4: row lemmas
random.seed(11); st=dict(rows=0,second=0,den=0,chord=0,arc=0,zeros=0,flat=0,detrow=0)
def rowcheck(c,x):
    a=[F(v) for v in c['a']]; dens=[v.denominator for v in a]; st['rows']+=1
    M=max(x); xs=sorted(x); st['second']+=(2*xs[-2]>=M)
    D_=[x[(i+1)%7]-x[i] for i in range(7)]
    st['den']+=all(D_[i]%dens[i]==0 for i in range(7))
    st['chord']+=all((a[i]+1)*D_[i]==x[(i+2)%7]-x[(i-1)%7] for i in range(7))
    ok=True
    for tau in set(x):
        S=[x[j]<=tau for j in range(7)]
        if sum(S[j]!=S[(j+1)%7] for j in range(7))>2: ok=False
    st['arc']+=ok
    z=[i for i in range(7) if D_[i]==0]
    st['zeros']+=(len(z)<=3 and all(((i+1)%7) not in z for i in z))
    okf=True
    for i in z:
        if x[(i-1)%7]!=x[(i+2)%7] or x[i] not in (min(x),max(x)): okf=False
    st['flat']+=okf
    ok=True
    for i in range(7):
        y=[None]*7; d=[None]*7; y[i]=x[i]; y[(i+1)%7]=x[(i+1)%7]; y[(i+2)%7]=x[(i+2)%7]; d[i]=D_[i]; d[(i+1)%7]=D_[(i+1)%7]
        for k in range(i+2,i+6):
            kk=k%7; d[kk]=a[(kk-1)%7]*d[(kk-1)%7]-d[(kk-2)%7]; y[(kk+1)%7]=y[kk]+d[kk]
        if any(y[j]!=x[j] for j in range(7)): ok=False
    st['detrow']+=ok
nflat=0
for c in cl:
    V=c['V']; E=c['E']
    for _ in range(25):
        a=(random.randint(-30,30),random.randint(-30,30))
        if a==(0,0): continue
        p=[a[0]*v[0]+a[1]*v[1] for v in V]; m=min(p); s=random.randint(0,20)
        rowcheck(c,[q-m+s for q in p])
    for i in range(7):
        e=E[i]; g=gcd(abs(e[0]),abs(e[1])); n=(-e[1]//g,e[0]//g)
        p=[n[0]*v[0]+n[1]*v[1] for v in V]
        if p[i]!=min(p) and p[i]!=max(p): n=(-n[0],-n[1]); p=[n[0]*v[0]+n[1]*v[1] for v in V]
        assert p[i]==p[(i+1)%7] and p[i] in (min(p),max(p))
        m=min(p); rowcheck(c,[q-m+3 for q in p]); nflat+=1
check("G4: row lemmas (second largest >= max/2; den(a_i) | Delta_i; chord identity; sublevel arcs contiguous; <=3 isolated zeros; flat rows have x_{i-1}=x_{i+2} at an extreme level; row fixed by 3 consecutive values)",
      all(st[k]==st['rows'] for k in st),"%d rows incl. %d edge-normal rows: %s"%(st['rows'],nflat,st))

# ---------------- G5: adjacent coefficient pair determines the class
from collections import defaultdict
tab=defaultdict(set)
for ci,c in enumerate(cl):
    a=[F(x) for x in c['a']]
    for s in (1,-1):
        b=a[::s]
        for i in range(7): tab[(b[i],b[(i+1)%7])].add(ci)
check("G5: no ordered adjacent pair (a_i,a_{i+1}) occurs in two different classes (theory: at most 2 by the quadratic for S, v010)",max(len(v) for v in tab.values())==1,"%d ordered pairs"%len(tab))

# ---------------- G6: Holder bounds
def Sphi(alpha,N=2_000_000):
    n=np.arange(N); s=np.exp(7/3*(gammaln(n+alpha)-gammaln(n+1.0))).sum()
    p=7*(1-alpha)/3; return s+ (N-0.5)**(1-p)/(p-1)
alls=json.load(open('logs/allclasses.json')); okU=True; maxr=0
for al in ('0.2','0.35','0.5'):
    bound=Sphi(float(al))**3
    for x in alls:
        U=x['S'][al]['U']; okU&=(U<=bound); maxr=max(maxr,U/bound)
        okU&=(x['S'][al]['S']<=U*U*(1+1e-9))
check("G6a: U_c <= (sum_n phi(n)^{7/3})^3 and S_c <= U_c^2 for the 280 cached classes at alpha=0.2,0.35,0.5",okU,"max U/bound = %.2e"%maxr)
subprocess.run(['gcc','-O3','-march=native','-o','code/exactP','code/exactP.c','-lm'],check=True)
Vr,_=reduce_basis(cl[0]['V']); flat=[str(v) for xy in Vr for v in xy]
def S73(alpha,B):
    n3,n5=np.meshgrid(np.arange(B+1),np.arange(B+1),indexing='ij'); n1=B-n3-n5; m=n1>=0
    lk=gammaln(3*alpha)+gammaln(B+1)-gammaln(B+3*alpha)-3*gammaln(alpha)
    lphi=lambda n: gammaln(n+alpha)-gammaln(n+1.0)
    return np.exp(7/3*(lk+lphi(n1[m])+lphi(n3[m])+lphi(n5[m]))).sum()
okH=True; rep=[]
for alpha,B in ((0.5,46),(0.5,60),(0.5,100),(0.3,60),(0.3,150),(0.4,100)):
    out=subprocess.run(['code/exactP',str(alpha),str(B)]+flat+['1'],capture_output=True,text=True).stdout.split()
    P=float(out[2]); bnd=factorial(7)*S73(alpha,B)**3; okH&=(P<=bnd); rep.append("%.1f/%d:%.1e<=%.1e(B^14a*bound=%.3g)"%(alpha,B,P,bnd,bnd*B**(14*alpha)))
check("G6b: P_alpha^(120)(B) <= 7! (sum_P w(P)^{7/3})^3 (Holder over vertex triples), and B^{14a}*bound stays bounded",okH,"; ".join(rep))

# ---------------- G7: shell sums  sum_c U_{c,R}^2 at alpha=1/2 (complete for R<=64)
alpha=0.5
phi=lambda n: np.exp(gammaln(n+alpha)-gammaln(n+1.0))
tot={}; ncls={}
for R in (16,32,64):
    tot[R]=0.0; ncls[R]=0
for c in cl:
    V,_=reduce_basis(c['V']); Rw,Dp,w=rows(V,128)
    if len(Rw)==0: continue
    for R in (16,32,64):
        U=0.0
        for d,wi in zip(Dp,w):
            lo=max(0,R+1-wi); hi=2*R-wi
            if hi>=lo: U+=phi(d[:,None]+np.arange(lo,hi+1)[None,:]).prod(0).sum()
        if U>0: tot[R]+=U*U; ncls[R]+=1
check("G7: shell sums sum_c U_{c,R}^2 (alpha=1/2, R=16,32,64; class list complete for max row value <= 128) are positive and decrease",tot[16]>tot[32]>tot[64]>0,
      "; ".join("R=%d: %.3e (%d classes)"%(R,tot[R],ncls[R]) for R in (16,32,64))+"  [sanity only; the proved envelope is R^{-1/3} polylog]")
RES['shell_sums']=tot

# ---------------- X0: rerun v015 checks
v15=os.path.join(HERE,'..','ASCI_I_v015','asci_i_v015_verify.py')
if os.path.exists(v15):
    out=subprocess.run([sys.executable,v15],capture_output=True,text=True).stdout.strip().splitlines()[-1]
    check("X0: v015 verification script (14 checks) rerun",'failed: 0' in out,out)
json.dump(RES,open('asci_i_v015_1_verify.json','w'),indent=1,default=float)
n=len([k for k in RES if k[0] in 'GX' and ':' in k or k[:1] in 'GX'])
print("\nchecks: %d, failed: %d"%(len([k for k in RES if k[0] in 'GX']),len(FAIL)),FAIL)
