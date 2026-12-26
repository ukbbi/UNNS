#!/usr/bin/env python3
"""ASCI-I v015 verification.  Run from anywhere:  python3 asci_i_v015_verify.py [--recompute]

Cached inputs (logs/classes400.json, logs/allclasses.json) are produced by code/build_classes.py and code/allclasses.py;
--recompute rebuilds the class list (803 classes from logs/pairs400.txt) and the first 40 class sums."""
import os, sys, json, math, subprocess, time, itertools
from fractions import Fraction as F
from math import gamma, factorial, gcd
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE); sys.path.insert(0,os.path.join(HERE,'code'))
from corner import *
import scorner
RES={}; FAIL=[]
def check(name,ok,info=""):
    RES[name]=dict(ok=bool(ok),info=info); print(("PASS " if ok else "FAIL ")+name+"  "+info,flush=True)
    if not ok: FAIL.append(name)
if '--recompute' in sys.argv:
    subprocess.run([sys.executable,'code/build_classes.py'],check=True)
cl=load()
# ---------- compile C helpers
subprocess.run(['gcc','-O3','-march=native','-o','code/exactP','code/exactP.c','-lm'],check=True)
subprocess.run(['gcc','-O3','-march=native','-o','code/exactP_corner','code/exactP_corner.c','-lm'],check=True)
c0=cl[0]; V0=c0['V']; Vr,_=reduce_basis(V0)
flat=lambda V:[str(v) for xy in V for v in xy]

# ---------- W1: classes, D = lcm of denominators, D | structure, ears, width-area
def lcm(a,b): return a*b//gcd(a,b)
bad=0; minratio=1e9; Fr=[]
for c in cl:
    a=[F(x) for x in c['a']]; L=1
    for x in a: L=lcm(L,x.denominator)
    if L!=c['D']: bad+=1
    best=min((a[i].numerator+a[i].denominator)*(a[(i+1)%7].numerator+a[(i+1)%7].denominator) for i in range(7))
    minratio=min(minratio,c['D']/best)
    V=np.array(c['V'],float); x,y=V[:,0],V[:,1]
    A=0.5*abs(np.dot(x,np.roll(y,-1))-np.dot(y,np.roll(x,-1))); Fr.append(A/c['D'])
check("W1a: 803 classes from 3834 pairs; D = lcm(denominators of a_i) in all",len(cl)==803 and bad==0,"classes=%d, exceptions=%d"%(len(cl),bad))
check("W1b: ear area: e_i^e_{i+1}=D for all i; area >= 3D/2 (3 disjoint ears)",
      all(min(Fr)>=1.5 for _ in [0]) and all(all((c['E'][i][0]*c['E'][(i+1)%7][1]-c['E'][i][1]*c['E'][(i+1)%7][0])==c['D'] for i in range(7)) for c in cl),
      "min area/D = %.3f (>=1.5), max %.1f"%(min(Fr),max(Fr)))
rng=np.random.default_rng(1); viol=0; ntest=0
for c in cl[:60]:
    for _ in range(300):
        a=rng.integers(-40,41,2); b=rng.integers(-40,41,2)
        if a[0]*b[1]-a[1]*b[0]==0: continue
        pa=[int(a[0])*x+int(a[1])*y for x,y in c['V']]; pb=[int(b[0])*x+int(b[1])*y for x,y in c['V']]
        wa=max(pa)-min(pa); wb=max(pb)-min(pb); ntest+=1
        if 2*wa*wb<3*c['D']: viol+=1
check("W1c: width-area inequality w_a w_b >= 3D/2 for independent integer a,b",viol==0,"%d random pairs, %d violations"%(ntest,viol))
check("W1d: D >= c*min_i (u_i+g_i)(u_{i+1}+g_{i+1}) in the sample (empirical, not a proof)",minratio>1.0,"min ratio %.3f"%minratio)

# ---------- W2: transfer representation vs brute force (class 120)
def brute(alpha,B,V,aut=1):
    from scipy.special import gammaln
    Va=np.array(V); R,P,w=rows(V,B)
    raw=R[:,0:1]*Va[None,:,0]+R[:,1:2]*Va[None,:,1]; mins=raw.min(1)
    lk=gammaln(3*alpha)+gammaln(B+1)-gammaln(B+3*alpha)-3*gammaln(alpha)
    lphi=lambda n: gammaln(n+alpha)-gammaln(n+1.0)
    tot=0.0; cnt=0
    for i in range(len(R)):
        for k in range(len(R)):
            if R[i,0]*R[k,1]-R[i,1]*R[k,0]==0: continue
            xr=raw[i]-mins[i]; yr=raw[k]-mins[k]
            lim=B-int((xr+yr).max())
            for t1 in range(0,lim+1):
                for t2 in range(0,lim-t1+1):
                    n3=xr+t1; n5=yr+t2; n1=B-n3-n5
                    tot+=math.exp((lphi(n1)+lphi(n3)+lphi(n5)).sum()+7*lk); cnt+=1
    return cnt/aut,factorial(7)*tot/aut
def cexact(alpha,B,V,aut=1):
    out=subprocess.run(['code/exactP',str(alpha),str(B)]+flat(V)+[str(aut)],capture_output=True,text=True).stdout.split()
    return int(out[1]),float(out[2])
for B in (46,60):
    cb,pb=brute(0.5,B,Vr); cc,pc=cexact(0.5,B,Vr)
    check("W2: brute force == C enumeration, class 120, alpha=1/2, B=%d"%B,cb==cc and abs(pb-pc)<1e-12*pc,"alphabets %d (v010 Y1: 1572 at B=60), P=%.12e"%(cc,pc))

# ---------- W3: corner reduction identity (restricted to n3,n5<=R, B->infinity)
def SR(alpha,R,V):
    from scipy.special import gammaln
    Rw,Dp,w=rows(V,R); T=np.zeros(len(Rw))
    for i,(d,wi) in enumerate(zip(Dp,w)):
        s=np.arange(R-wi+1); n=d[:,None]+s[None,:]
        T[i]=np.exp((gammaln(n+alpha)-gammaln(n+1.0)).sum(0)).sum()
    cross=Rw[:,0:1]*Rw[None,:,1]-Rw[:,1:2]*Rw[None,:,0]
    return ((T[:,None]*T[None,:])*(cross!=0)).sum()
for alpha in (0.2,0.5):
    S=SR(alpha,60,Vr); K1=factorial(7)*(gamma(3*alpha)/gamma(alpha)**3)**7; rs=[]
    for B in (1e4,1e5,1e6):
        out=subprocess.run(['code/exactP_corner',str(alpha),str(B),'60']+flat(Vr)+['1'],capture_output=True,text=True).stdout.split()
        rs.append(float(out[3])*B**(14*alpha)/K1/S)
    check("W3: corner identity P_R(B)B^{14a}/(7!(G(3a)/G(a)^3)^7) -> S_R, alpha=%.1f"%alpha,abs(rs[-1]-1)<1e-3 and (rs[0]-1)>(rs[1]-1)>(rs[2]-1)>0,"S_R=%.6e ratios at B=1e4,1e5,1e6: %s"%(S," ".join("%.6f"%r for r in rs)))

# ---------- W4: series S_c(alpha), six smallest classes, tail model
rows_out=[]
for al in (0.2,0.35,0.5):
    Ss=[]
    for c in cl[:6]:
        l1l2=None
        W=max(400,1)
        S,U,Ut,Sp,n,K=scorner.Sc(c['V'],c['a'],al,W=max(400,int(12*c['D']**0.5*2)))
        Ss.append(S)
    rows_out.append((al,Ss))
    print("   alpha=%.2f S_c (D=120,240,385,840,1680,1785):"%al,["%.4e"%s for s in Ss])
RES['S_six']={str(al):Ss for al,Ss in rows_out}
check("W4: S_120(1/2)=1.22e-3 and sum over six smallest classes 1.30e-3",abs(rows_out[2][1][0]/1.2228e-3-1)<5e-3 and abs(sum(rows_out[2][1])/1.3007e-3-1)<5e-3,"S_120=%.4e sum6=%.4e"%(rows_out[2][1][0],sum(rows_out[2][1])))

# ---------- W5: exact class-120 values vs corner constant (alpha=1/2, 0.2) : finite-B excess
K3=lambda al: 3*factorial(7)*(gamma(3*al)/gamma(al)**3)**7
Bs=(100,200,280,400)
for al in (0.5,):
    vals=[]
    for B in Bs:
        cc,pc=cexact(al,B,Vr); vals.append(pc*B**(14*al)/K3(al))
    sl=math.log(vals[3]/vals[2])/math.log(400/280)
    check("W5: class 120, alpha=1/2: scaled exact P at B=100,200,280,400 -> local slope -7.30 between 280 and 400 (v011: -7.30)",abs(-7+sl+7.30)<0.02,"scaled values "+" ".join("%.4e"%v for v in vals)+"  local exponent %.3f"%(-7+sl))

# ---------- W6: (m,r) pairs of the rank lemma for class 120 (27 pairs)
import mr_table
pr=mr_table.table(cl[0])
check("W6: 27 attained (m,r) pairs; 7r>=3m; m-r<=8",len(pr)==27 and all(7*r>=3*m and m-r<=8 for m,r in pr),"pairs attained: %d"%len(pr))

# ---------- W7: edge-normal rays: exponent of T_a
V=np.array(Vr); sl={}
for al in (0.2,0.35,0.5):
    out=[]
    for i in range(7):
        e=V[(i+1)%7]-V[i]; g=gcd(abs(int(e[0])),abs(int(e[1])))
        for sg in (1,-1):
            a0=sg*np.array([e[1],-e[0]])//g; ms=np.array([4,8,16,32,64,128]); A=ms[:,None]*a0[None,:]
            P=A@V.T; Dp=P-P.min(1)[:,None]; w=P.max(1)-P.min(1)
            if (Dp==0).sum(1)[0]==2:
                T=scorner.T_all(Dp,al); out.append(np.polyfit(np.log(w),np.log(T),1)[0])
    sl[al]=float(np.mean(out))
check("W7: T_a along inner edge normals ~ w^(5a-5) (a<1/2), log at 1/2",abs(sl[0.2]+4.0)<0.02 and abs(sl[0.35]+3.25)<0.05 and abs(sl[0.5]+2.39)<0.05,"mean slopes "+str({k:round(v,3) for k,v in sl.items()}))

# ---------- W8: all-class decay (cached; --recompute redoes the first 40)
if '--recompute' in sys.argv:
    subprocess.run([sys.executable,'code/allclasses.py','40','0.2','0.35','0.5'],check=True)
r=[x for x in json.load(open('logs/allclasses.json')) if 'S' in x]
D=np.array([x['D'] for x in r],float); fits={}
for al in ('0.2','0.35','0.5'):
    S=np.array([x['S'][al]['S'] for x in r]); ok=D>1e3
    fits[al]=float(np.polyfit(np.log(D[ok]),np.log(S[ok]),1)[0])
sigma=lambda a: min(5.5-6*a,6-7*a)
check("W8: S_c ~ D^{-sigma(alpha)}, sigma=min(11/2-6a,6-7a) (fit over %d classes)"%len(r),all(abs(fits[a]+sigma(float(a)))<0.12 for a in fits),"fitted exponents "+str({k:round(v,3) for k,v in fits.items()})+" predicted "+str({a:round(-sigma(float(a)),3) for a in fits}))
tot={al:sum(x['S'][al]['S'] for x in r) for al in ('0.2','0.35','0.5')}
RES['sums_over_classes']=tot; RES['n_classes_summed']=len(r)
check("W8b: share of class 120 in the class sum (alpha=1/2) = 0.939",abs(r[0]['S']['0.5']['S']/tot['0.5']-0.9393)<2e-3,"sum=%.5e share=%.4f"%(tot['0.5'],r[0]['S']['0.5']['S']/tot['0.5']))
json.dump(RES,open('asci_i_v015_verify.json','w'),indent=1,default=float)
print("\nchecks: %d, failed: %d"%(len([k for k in RES if k.startswith('W')]),len(FAIL)),FAIL)
