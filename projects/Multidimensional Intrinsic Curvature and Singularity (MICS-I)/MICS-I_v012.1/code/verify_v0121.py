"""MICS-I version 012.1 verifier (fail-closed).  Dependencies: python>=3.9, sympy, numpy, scipy, matplotlib, mpmath.
A missing dependency makes the run stop with FAIL; nothing is skipped.  Long exact evaluator runs (rank-three directions, earlier versions) are NOT re-run:
they are read from data/ (status NOT_RERUN, sha-256 in PROVENANCE.md).  Check identifiers (G1, P1, ...) are cited in the register field 'checks'.
Option --circuit repeats the frozen circuit evaluator on d=(2,3,6) (about 80 s); the nine fresh frozen runs of version 012.1 are otherwise read from data/dep_exact_runs_121.jsonl."""
import os,sys,re,json,hashlib,itertools,math,time
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'.')
from fractions import Fraction as Fr
P=0;Fl=0
def check(cid,name,cond,detail=''):
    global P,Fl
    if cond: P+=1; print('PASS',cid,name,detail,flush=True)
    else: Fl+=1; print('FAIL',cid,name,detail,flush=True)
t0=time.time()
try:
    import sympy, numpy, scipy, mpmath, matplotlib
    check('D0','dependencies present (sympy numpy scipy mpmath matplotlib)',True)
except Exception as ex:
    check('D0','dependencies present (sympy numpy scipy mpmath matplotlib)',False,str(ex)); print('PASSED',P,'FAILED',Fl); sys.exit(1)
from mpmath import mp,mpf
mp.dps=40
import grammar as G, gen_check as GC, simplereg as SR, bmin, mics2_core as MC, compose as K, threeseg as TS, rep_check as RC, source1 as S1, layer_scaling as LS, comp_checks as CC
import explore3 as E3, gauss_check as GA, principal_check as PC, dep_theory as DT, depgram as DG
# ---- G1: exact rational Gauss formula (independent of the cumulant-free derivation)
n,worst,sgn=GA.run()
check('G1','hypersurface sectional curvature formula equals the curvature from exact rational cumulants (%d coordinate planes, ranks 3-6, signed d, zero entries, non-unit weights)'%n,n==160 and worst==0 and sgn)
check('G1','simplex sectional curvature is exactly 1/4 in this convention',GA.simplex_convention()==Fr(1,4))
# ---- P1: curvature operator = second exterior power of the shape operator
n,w=PC.run(); check('P1','eigenvalues of the curvature operator equal products of principal curvatures (%d points, signed and real d)'%n,n==15 and w<mpf(10)**-30,str(w))
# ---- R1: real d with three nonzero entries, growth exponent epsilon along the ray of Theorem (real d)
d=(0.7,1.3,2.1); D=1.3-0.7; eps=0.05; u=[-1,1,-(D+eps)/2.1]
rows=DT.ray_test(d,u,eps,0,1,0,ts=(200,400),dps=80)
check('R1','real d=(0.7,1.3,2.1): |K_ij| e^{-eps t} tends to a positive constant (|K_ij| grows like e^{eps t})',0.05<rows[0][1]<0.1 and abs(rows[1][1]/rows[0][1]-1)<1e-2,str(rows))
# ---- T1: integer tube asymptotics: |K|e^{-t} and density constant
for (dd,i,j,k,sq) in (((1,1,2),0,1,2,3),((1,2,3),1,0,2,6)):
    r_=DT.tube_test(dd,i,j,k,-1,ts=(40,80,160),dps=60)[-1]
    check('T1','tube d=%s: |K| e^{-t} -> 1/36 and sqrt(det g) e^{Vt} -> sqrt(S), S=%d'%(dd,sq),abs(r_[1]-1/36)<1e-9 and abs(r_[2]-math.sqrt(sq))<1e-6 and abs(r_[3]-sq)<1e-6,str(r_))
# ---- PR1: two-coordinate ray of the pair bound for (1,2,4)
rows=DT.ray_test((1,2,4),(0,1,-0.75),0.75,0.875,1,2,ts=(80,160),dps=60)
check('PR1','pair tube d=(1,2,4), u=(0,1,-3/4): |K| e^{-3t/4} -> 2/25 and density e^{7t/8} sqrt(det g) -> sqrt(5)/2',abs(rows[-1][1]-0.08)<1e-8 and abs(rows[-1][2]-math.sqrt(5)/2)<1e-8,str(rows[-1]))
# ---- B1: combined bound against the 16 exact values and the review's six values
exact={}
for rr in json.load(open('../data/rank3_basis_plus.json')): exact[tuple(rr['d'])]=Fr(rr['q_star'])
for l in open('../data/dep_exact_runs.jsonl'):
    j=json.loads(l); exact[tuple(j['d'])]=Fr(j['q_star'])
check('B1','16 stored exact values present (NOT_RERUN)',len(exact)==16)
check('B1','combined bound beta(d)=min(triple,pair) equals the stored exact q* in all 16 directions',all(DT.beta_star(dd)==q for dd,q in exact.items()))
check('B1','review values: triple bound 3/2,5/4,3/2,5/4,5/4,7/6 for (1,1,1),(1,1,2),(1,2,2),(2,2,2),(1,2,3),(2,3,4)',[DT.ray_bound(x) for x in ((1,1,1),(1,1,2),(1,2,2),(2,2,2),(1,2,3),(2,3,4))]==[Fr(3,2),Fr(5,4),Fr(3,2),Fr(5,4),Fr(5,4),Fr(7,6)])
check('B1','triple bound is exact in 15 of 16 cases; (1,2,4): triple 5/4, pair 7/6, exact 7/6',sum(DT.ray_bound(dd)==q for dd,q in exact.items())==15 and DT.ray_bound((1,2,4))==Fr(5,4) and DT.pair_bound((1,2,4))==Fr(7,6))
check('B1','near-boundary family: exact q*(1,1,M)=1+1/(2M) for M=1..6; bound tends to 1; every bound for s>=3 lies in (1,3/2]',all(exact[(1,1,M)]==1+Fr(1,2*M) for M in range(1,7)) and all(1<DT.beta_star(t)<=Fr(3,2) for t in itertools.combinations_with_replacement(range(1,8),3)))
check('B1','the pair exponent is the three-segment exponent Q (definition with infinite branches): Q(1,b)=inf, Q(b+1,b)=inf, Q(2,2)=3/2, Q(3,3)=5/4, Q(4,2)=7/6',K.Q(1,5) is None and K.Q(4,3) is None and (K.Q(2,2),K.Q(3,3),K.Q(4,2))==(Fr(3,2),Fr(5,4),Fr(7,6)))
q,_=K.q_star(E3.basis_plus((1,1,1))); check('EX1','rank-three (1,1,1) recomputed with the frozen evaluator: q*=3/2',q==Fr(3,2))
# ---- PD1: integer productions and certified minimum starting states (corrected cumulative assertion)
ok=True; res={}
for dd in ((1,1,1),(1,2,0),(1,1,2),(2,-1,3),(1,1,3,0)):
    L=DG.letters(len(dd)); ws=DG.dep_words(dd,L); pk=DG.production_ok(dd,L); Nm,cert=DG.min_state_certificate(ws,1)
    ok = ok and all(pk) and cert and len(ws[0])==len(dd)+sum(abs(x) for x in dd) and G.admissible_everywhere(Nm,ws,1)
    res[dd]=(len(ws[0]),Nm)
check('PD1','integer production reproduces support and natural weights; block length r+sum|d_i|; N_min(1) certified minimal for five directions',ok,str(res))
check('PD1','(1,1,1) and (1,2,0): same letters [1,2,3,4], same block length 6, same N_min(1)=12',res[(1,1,1)]==res[(1,2,0)]==(6,12) and DG.letters(3)==[1,2,3,4])
# ---- F1: generated families (affine rank = ambient dimension, endpoints, facets)
def fam_ok(ws,L,B,r,nend,nfac):
    Pn=GC.affine_coords(ws,L); o=SR.analyse(Pn)
    return G.rank_affine(Pn)==len(Pn[0])==r and len(Pn)==nend and o['simple'] and o['facets']==nfac and o['T'] and o['X'] and o['C']
for r in range(2,6):
    check('F1','simplex r=%d: affine rank = ambient dimension, %d endpoints, %d facets, (T)(X)(C)'%(r,r+1,r+1),fam_ok(*GC.simplex_words(r),r,r+1,r+1))
    check('F1','prism r=%d: %d endpoints, %d facets'%(r,2*r,r+2),fam_ok(*GC.prism_words(r),r,2*r,r+2))
    check('F1','hypercube r=%d: %d endpoints, %d facets'%(r,2**r,2*r),fam_ok(*GC.cube_words(r),r,2**r,2*r))
    check('F1','truncated simplex r=%d (1,2): %d endpoints, %d facets'%(r,r*(r+1),2*(r+1)),fam_ok(*GC.trunc_words(r,1,2),r,r*(r+1),2*(r+1)))
for dims in ([2,2],[2,1,1],[3,2]):
    check('F1','product of simplices %s: endpoints and facets'%dims,fam_ok(*GC.product_words_dims(dims),sum(dims),math.prod(x+1 for x in dims),sum(x+1 for x in dims)))
# ---- MB1: minimum block length of equal-cut truncated simplices
from itertools import permutations
def Ptr(r,a,b):
    n=r+1; return [tuple(v[1:]) for v in ([ (b if k==i else a if k==j else 0) for k in range(n)] for i,j in permutations(range(n),2))]
ok=True; cnt=0
for r,bmax in ((2,9),(3,6)):
    for b in range(2,bmax+1):
        for a in range(1,b):
            if math.gcd(a,b)!=1: continue
            want=min(a+b,2*b-a) if r==2 else a+b
            Pt=Ptr(r,a,b); ok = ok and bmin.feasible(Pt,want) and not bmin.feasible(Pt,want-1); cnt+=1
check('MB1','B(truncated simplex)=min(a+b,2b-a) in rank 2, a+b in rank 3 (%d cases, exhaustive feasibility)'%cnt,ok)
ok=True
for (r,a,b) in ((4,1,2),(4,1,3),(4,2,3),(5,1,2)):
    Pt=Ptr(r,a,b); ok = ok and bmin.feasible(Pt,a+b) and not bmin.feasible(Pt,a+b-1)
check('MB1','B=a+b in ranks 4 and 5 (four cases)',ok)
# ---- FL1: first layer (exact rho, V; uniform expansion)
import firstlayer_r as FLR
okr=True; seen=set()
for nm,W in FLR.cases().items():
    r=len(W[0]); u=tuple([0]*(r-1)+[-1]); hs=sorted(set(-w[-1] for w in W),reverse=True); delta=hs[0]-hs[1]
    C=MC.Config(W); okr = okr and C.rho(u)==delta and C.V(u)==Fr(r,2)*delta; seen.add(r)
check('FL1','first layer: rho=delta, V=r delta/2 exact, six configurations, ranks 3,4,5',okr and seen=={3,4,5})
res=LS.run(ts=(8,16)); ok=True
for nm,rows_ in res.items(): ok = ok and abs(rows_[1][1]/0.0395446-1)<1e-3
for nm,gam in (('layer + deeper vertices at levels 2,3 (gamma=1)',1),('layer + deeper vertex at level 3/2 (gamma=1/2)',0.5)):
    r8,r16=abs(res[nm][0][2]),abs(res[nm][1][2]); ok = ok and r16<r8*math.exp(-0.8*gam*8) and r16<1e-3
check('FL1','uniform expansion: eps*F converges to the pyramid constant, relative difference decays like eps^gamma (gamma=1, 1/2)',ok)
# ---- RP1: repetition
ok=True
for nm,A in RC.CASES.items():
    for m in (2,3):
        if len(next(iter(A)))==3 and m==3: continue
        ok = ok and RC.scaling(A,m)<mpf(10)**-30
check('RP1','repetition: g_m=m g, T_m=m T, curvature operator R_m=R/m (multiprecision, 4 supports)',ok)
ok=True
for nm,A in RC.CASES.items():
    q1,_=K.q_star(A); q2,_=K.q_star(K.power(A,2)); ok = ok and q1==q2
check('RP1','repetition preserves q* (m=2, exact evaluator)',ok)
check('RP1','natural weights of the m-fold convolution are the multinomial counts (Z_m=Z^m)',K.power({(0,):Fr(1),(1,):Fr(1)},3)=={(0,):1,(1,):3,(2,):3,(3,):1})
# ---- TS1: three segments
check('TS1','determinant identity det = -ab ABC(uv - a vw - b uw) (symbolic)',TS.identity())
dev=TS.curvature_check(); check('TS1','closed curvature formula equals the cumulant curvature (30 digits)',dev<1e-25,str(dev))
bad=0
for a in range(1,13):
    for b in range(1,13):
        m=TS.sector_min(a,b,N=400); f=K.Qformula(a,b)
        if (m is None)!=(f is None) or (m is not None and (m<f or m>f*Fr(1001,1000)+Fr(1,1000))): bad+=1
check('TS1','ray minimisation equals q(a,b) for 1<=a,b<=12 (fine grid plus break points)',bad==0)
bad=0; unb=[]
for a in range(1,7):
    for b in range(1,7):
        for c in ((1,1,1),(2,3,5)):
            q,_=K.q_star(K.three_segment(a,b,tuple(Fr(x) for x in c)))
            if q!=K.Qformula(a,b): bad+=1
            if q is None and c==(1,1,1): unb.append((a,b))
check('TS1','exact evaluator: q*=q(a,b) on all 36 pairs at two positive factorized weight vectors; regular exactly for (1,1),(1,2),(2,1)',bad==0 and sorted(unb)==[(1,1),(1,2),(2,1)],str(unb))
ok=True
for a in range(1,7):
    for b in range(1,7): ok = ok and all(TS.production_check(a,b))
check('TS1','integer production over labels 1,3,5: counts equal the three-segment support (36 pairs), block length a+b+2',ok)
ok=True
for (a,b) in ((1,1),(2,2),(2,3),(3,3),(5,2)):
    ws=TS.integer_production(a,b); N1,_=G.min_state_formula(ws,1); N2,_=G.min_state_formula(ws,2)
    ok = ok and G.admissible_everywhere(N1,ws,1) and G.admissible_everywhere(N2,ws,2)
check('TS1','minimum starting states of the three-segment productions admit every history (m=1,2); cumulative assertion is a conjunction',ok)
# ---- CP1: composition certificates, support/weight dichotomy, products
A1={(0,0):Fr(1),(1,0):Fr(1),(0,1):Fr(1),(2,2):Fr(1)}; A2={(0,0):Fr(1),(2,0):Fr(1),(0,2):Fr(1),(3,3):Fr(1)}
check('CP1','convolution with the unit square: A1 3/2 -> bounded; A2 2 -> 5/4',(K.q_star(A1)[0],K.q_star(K.conv(A1,CC.SQ))[0],K.q_star(A2)[0],K.q_star(K.conv(A2,CC.SQ))[0])==(Fr(3,2),None,Fr(2),Fr(5,4)))
d=CC.hexagon_dichotomy()
check('CP1','support/weight dichotomy: three-segment (1,2): natural support bounded, hexagon vertices with unit weights q*=2',d['(1,2)']['full_support_q']=='None' and d['(1,2)']['vertex_only_q']=='2' and d['(1,1)']['vertex_only_q']=='None')
check('CP1','direct product with a segment preserves q* (A1 x segment: 3/2)',CC.products()['A1 x segment (rank 3)']=='3/2')
# ---- S1: source one
s=S1.study()
check('S1','prefix (1,1,2) reaches 72, 24 | 72; padded grammars have N_min=1 (m=1,2,3), admissible at 1',s['prefix_state']==72 and all(s[x]['divides'] and s[x]['N_min_padded']==[1,1,1] and all(s[x]['admissible_at_1']) for x in ('prism','pyramid')))
check('S1','padded endpoints are exact translates; block lengths 2 and 5',all(s[x]['translated'] and s[x]['block_length_unpadded']==2 and s[x]['block_length_padded']==5 for x in ('prism','pyramid')) and s['letters_independent'])

# ======================= version 012.1 checks =======================
import thresh as TH, chart_check as CK, fullnorm_check as FN, weightwit as WW
# ---- CH1: deleted-logit chart formula, exact rational arithmetic
cnt,four=CK.run()
check('CH1','chart identity 4 G R_y(ij,kl) = H_ik H_jl - H_il H_jk in exact rationals: all index quadruples, all deletion indices, ranks 2-5, 12 weighted rational supports (%d components)'%cnt,cnt==16206)
check('CH1','components with four distinct indices vanish identically (%d of them)'%four,four==2520)
# ---- FV1: Cauchy-Binet identity behind the finite-volume proposition
import random
def cb_check(seed):
    rng=random.Random(seed); r=3; m=7
    W=[tuple(rng.randint(-3,3) for _ in range(r)) for _ in range(m)]; p=[Fr(rng.randint(1,9)) for _ in range(m)]; s=sum(p); p=[x/s for x in p]
    import sympy
    mu=[sum(p[i]*W[i][k] for i in range(m)) for k in range(r)]
    g=sympy.Matrix(r,r,lambda a,b:sum(p[i]*(W[i][a]-mu[a])*(W[i][b]-mu[b]) for i in range(m)))
    tot=0
    for B in itertools.combinations(range(m),r+1):
        M=sympy.Matrix([[1]+list(W[i]) for i in B]); tot+=sympy.prod([p[i] for i in B])*M.det()**2
    return sympy.nsimplify(g.det())==sympy.nsimplify(tot)
check('FV1','Cauchy-Binet: det g = sum over (r+1)-subsets of prod p_i det(tilde W_B)^2, exact, 5 random supports in rank 3',all(cb_check(s) for s in range(5)))
# ---- TH1: exact threshold: formula vs linear-fractional program vs archived and fresh frozen-evaluator values
fresh={}
for l in open('../data/dep_exact_runs_121.jsonl'):
    j=json.loads(l); fresh[tuple(j['d'])]=Fr(j['q_star'])
check('TH1','nine fresh frozen-evaluator runs stored (NOT_RERUN unless --circuit)',len(fresh)==9)
check('TH1','exact formula equals the stored exact q* in all 16 archived directions',all(TH.q_star(dd)==q for dd,q in exact.items()))
check('TH1','exact formula equals the frozen evaluator in all 9 fresh directions (2,3,6),(2,5,6),(2,6,7),(4,7,10),(2,5,8),(3,4,8),(2,7,8),(3,6,10),(1,2,5)',all(TH.q_star(dd)==q for dd,q in fresh.items()))
check('TH1','linear-fractional program (floating point) agrees with the exact vertex formula on 7 directions of ranks 3 and 4',all(abs(float(TH.q_star(dd))-TH.q_star_lp(dd))<1e-7 for dd in ((1,1,1),(1,2,4),(2,3,6),(4,7,10,20),(1,1,6),(2,3,6,6),(3,5,7,9))))
check('TH1','beta(d) is larger than q*(d) in 8 of the 9 fresh directions and equal only for (1,2,5) (frozen evaluator)',sum(DT.beta_star(dd)>q for dd,q in fresh.items())==8 and [dd for dd,q in fresh.items() if DT.beta_star(dd)==q]==[(1,2,5)])
if '--circuit' in sys.argv:
    qc,_=K.q_star(E3.basis_plus((2,3,6))); check('TH1','circuit repeat: frozen evaluator d=(2,3,6) gives 11/10',qc==Fr(11,10))
else:
    print('NOT_RERUN fresh circuit runs (data/dep_exact_runs_121.jsonl); use --circuit to repeat d=(2,3,6)')
# ---- TH2: nu=2 reduces to the three-segment exponent (64 planar controls)
bad=[(a,b) for a in range(1,9) for b in range(1,9) if TH.q_star((a,b))!=K.Qformula(a,b)]
check('TH2','nu=2: exact threshold equals q(a,b) = min(Q(a,b),Q(b,a)) incl. regular cases, all 64 pairs a,b<=8',not bad,str(bad))
check('TH2','nu<=1 gives regular (None)',TH.q_star((5,))is None and TH.q_star((3,0))is None)
# ---- TH3: weights do not enter; vertex reduction; vertex shape
import itertools as it
ok=True
for dd in ((2,3,6),(1,2,4)):
    a=TH.normalise(dd); n=len(a)
    for sg in it.product((1,-1),repeat=n-1):
        sig=(1,)+sg; b=[a[i]*sig[i] for i in range(n)]
        for m in range(n):
            for L in TH.vertices(b,m): ok = ok and sum(1 for x in L if 0<x<1)<=1 and L[m]==1 and sum(bb*x for bb,x in zip(b,L))==0
check('TH3','vertices of the level polytopes have at most one fractional coordinate and satisfy the balance equation ((2,3,6),(1,2,4), all sign vectors and deletion indices)',ok)
# ---- FN1: full operator-norm growth on rays against lambda*rho(L)
n_,nz_,worst_=FN.run(seed=7,ntests=120)
check('FN1','full operator norm (all principal curvatures, 500 digits): growth exponent equals Lmax*rho(L) on %d rays (%d with positive growth); largest deviation %.1e'%(n_,nz_,worst_),n_>=60 and nz_>=15 and worst_<4e-3)
# ---- CE1, CE2: counterexamples
def numeric_V(d,u,logc,ts=(150,300),dps=300):
    """decay rate of sqrt(det g) along x=t u, from the exact cumulant covariance of the support (independent of the chart formula)"""
    mp.dps=dps; r=len(d); vals=[]
    for t in ts:
        x=[mpf(Fr(ui).numerator)/Fr(ui).denominator*t for ui in u]
        pts=[];wts=[]
        for bits in it.product((0,1),repeat=r+1):
            w=[bits[i]+(bits[r]*d[i]) for i in range(r)]
            pts.append(w); wts.append(mp.exp(sum(w[i]*x[i] for i in range(r))+sum(bits[i]*logc[i] for i in range(r+1))))
        Z=sum(wts); mu=[sum(wts[k]*pts[k][i] for k in range(len(pts)))/Z for i in range(r)]
        g=mp.matrix(r,r)
        for i in range(r):
            for j in range(r): g[i,j]=sum(wts[k]*(pts[k][i]-mu[i])*(pts[k][j]-mu[j]) for k in range(len(pts)))/Z
        vals.append(mp.sqrt(mp.det(g)))
    return float(-(mp.log(vals[1])-mp.log(vals[0]))/(ts[1]-ts[0]))
lc=[mp.mpf('0.3'),mp.mpf('-0.2'),mp.mpf('0.5'),mp.mpf('0.1')]
q,w=TH.q_star((2,3,6),witness=True)
check('CE1','d=(2,3,6): triple bound 7/6, pair bound 5/4, beta 7/6, exact q*=11/10; witness rho=5/6, V=11/12',(DT.ray_bound((2,3,6)),DT.pair_bound((2,3,6)),DT.beta_star((2,3,6)),q)==(Fr(7,6),Fr(5,4),Fr(7,6),Fr(11,10)) and w[2]>0 and w[3]/w[2]==Fr(11,10),str(w))
u=(1,1,Fr(-5,6)); g_=FN.growth((2,3,6),u,lc[:4],ts=(120,200)); V_=numeric_V((2,3,6),u,lc[:4])
check('CE1','ray (1,1,-5/6): F grows like e^{5t/6} (numerical %.5f), density decays like e^{-11 t/12} (numerical %.5f), so V/rho = 11/10'%(g_,V_),abs(g_-5/6)<4e-3 and abs(V_-11/12)<1e-6)
check('CE1','this ray has <d,u>=0 and the plane (2,3) of the chart has b-sum 2+3-6=-1 != 0',sum(Fr(a)*b for a,b in zip((2,3,6),u))==0 and 2+3-6==-1)
q,w=TH.q_star((4,7,10,20),witness=True)
check('CE2','d=(4,7,10,20): triple bound 21/20, beta 21/20, exact q*=41/40=1+1/(2*20)',DT.ray_bound((4,7,10,20))==Fr(21,20) and DT.beta_star((4,7,10,20))==Fr(21,20) and q==Fr(41,40)==1+Fr(1,40))
u=(1,1,-1,Fr(-1,20)); lc4=[mp.mpf('0.3'),mp.mpf('-0.2'),mp.mpf('0.5'),mp.mpf('0.1'),mp.mpf('0.2')]
g_=FN.growth((4,7,10,20),u,lc4,ts=(120,200)); V_=numeric_V((4,7,10,20),u,lc4,ts=(300,600),dps=600)
check('CE2','witness ray (1,1,-1,-1/20): F grows like e^{t} (numerical %.5f), density decays like e^{-41 t/40} (numerical %.5f)'%(g_,V_),abs(g_-1)<4e-3 and abs(V_-41/40)<1e-6 and sum(Fr(a)*b for a,b in zip((4,7,10,20),u))==0)
# ---- LB1: lower bound 1+1/(2A) and upper bounds
tr=list(it.combinations_with_replacement(range(1,15),3)); qs={t:TH.q_star(t) for t in tr}
check('LB1','560 sorted triples with entries <=14: all singular, 1+1/(2A) <= q* <= min(3/2, beta)',len(tr)==560 and all(q is not None and 1+Fr(1,2*max(t))<=q<=min(Fr(3,2),DT.beta_star(t)) for t,q in qs.items()))
t10=[t for t in tr if max(t)<=10]
check('LB1','220 triples with entries <=10: exactly 14 have q* < beta(d); (2,3,6) is the first in lexicographic order',len(t10)==220 and sum(qs[t]<DT.beta_star(t) for t in t10)==14 and sorted(t for t in t10 if qs[t]<DT.beta_star(t))[0]==(2,3,6))
q4={t:TH.q_star(t) for t in it.combinations_with_replacement(range(1,10),4)}
check('LB1','495 sorted quadruples with entries <=9: all singular and 1+1/(2A) <= q* <= 3/2',len(q4)==495 and all(q is not None and 1+Fr(1,2*max(t))<=q<=Fr(3,2) for t,q in q4.items()))
# ---- LB2: equality condition
def cond(t):
    rest=list(t); rest.remove(max(t)); return any(abs(rest[i]-rest[j]) in (0,2) for i,j in it.combinations(range(len(rest)),2))
eq3={t:(qs[t]==1+Fr(1,2*max(t))) for t in tr}
check('LB2','triples <=14: equality q*=1+1/(2A) holds exactly when d_2-d_1 in {0,2} (sufficiency proved, necessity verified), all 560',all(eq3[t]==(t[1]-t[0] in (0,2)) and (not cond(t) or eq3[t]) for t in tr))
eq4={t:(q4[t]==1+Fr(1,2*max(t))) for t in q4}
exc=sorted(t for t in q4 if eq4[t] and not cond(t))
check('LB2','quadruples <=9: the sufficient condition always gives equality; equality without the condition occurs in exactly 21 quadruples, incl. (2,3,6,6),(2,3,6,7),(2,5,6,6),(2,5,8,8)',all(eq4[t] for t in q4 if cond(t)) and len(exc)==21 and {(2,3,6,6),(2,3,6,7),(2,5,6,6),(2,5,8,8)}<=set(exc) and q4[(2,3,6,6)]==Fr(13,12))
# ---- M1: near-boundary law, 12 values of M, ranks 3-5
Ms=(1,2,3,4,5,6,7,10,100,1000,5000,10000)
check('M1','q*(1,1,M)=1+1/(2M) exactly for 12 values of M up to 10000',all(TH.q_star((1,1,M))==1+Fr(1,2*M) for M in Ms))
check('M1','same value in ranks 4 and 5 with zero entries (M=1,3,10,1000)',all(TH.q_star((1,1,M)+(0,)*z)==1+Fr(1,2*M) for M in (1,3,10,1000) for z in (1,2)))
check('M1','unpadded block length r+M+2 for (1,1,M,0..): production words have length r+sum|d_i|',all(len(DG.dep_words(dd)[0])==len(dd)+sum(abs(x) for x in dd)==len(dd)+2+dd[2] for dd in ((1,1,3),(1,1,4,0),(1,1,2,0,0))))
# ---- D01: d=0 semantics
w0=DG.dep_words((0,0,0)); w1=DG.dep_words((1,1,1)); w2=DG.dep_words((0,0,0,0))
check('D01','production: d=0 gives 2^r distinct words (multiset 2^(r+1)); d!=0 gives 2^(r+1) distinct words',len(w0)==16 and len(set(w0))==8 and len(w2)==32 and len(set(w2))==16 and len(set(w1))==16 and len(set(DG.dep_words((1,2,0))))==16)
# ---- WW1, WW2: same count support, different multiplicities
st=WW.study()
check('WW1','same letters 1,2,3,4 (affinely independent), same length 12, same support W of 8 count vectors; 8 versus 77 distinct words',st['letters_independent'] and st['unit']['letters']==st['heavy']['letters']==[1,2,3,4] and st['unit']['words']==8 and st['heavy']['words']==77 and st['unit']['length12'] and st['heavy']['length12'] and st['unit']['distinct'] and st['heavy']['distinct'] and st['unit']['counts'] and st['heavy']['counts'])
check('WW1','legal prefixes at N=1: 31 of 70, at least 19 needed at every point',st['legal_prefixes']==31 and st['all_prefixes']==70 and all(v>=19 for v in st['max_needed_legal'].values()))
check('WW1','N_min(1)=1 certified for both grammars; unit weights regular, heavy weights q*=2 (frozen evaluator)',st['unit']['N_min']==1 and st['heavy']['N_min']==1 and st['unit']['certified'] and st['heavy']['certified'] and st['unit']['q'] is None and st['heavy']['q']==Fr(2))
wu=WW.grammar(WW.UNIT); wh=WW.grammar(WW.HEAVY)
check('WW2','N_min(m)=1 for m=1..4 blocks for both grammars (exponent formula), and words legal at 1 are legal at every positive state tested',all(G.min_state_formula(ws,m)[0]==1 for ws in (wu,wh) for m in (1,2,3,4)) and all(G.apply_history(N,list(w)) is not None for w in wh[:20] for N in (1,2,6,12)))
check('WW2','reversing each word of the unit grammar keeps the endpoint counts and gives N_min(1)=192 (grammar, not shape, decides)',st['reversed_N_min']==192)
# ---- AU1: label audit and register
# ---- RG1 / AU1: register structure, label audit, resolution of dependencies, concordance
RJ=json.load(open('../data/register_v0121.json')); Rg=RJ['rows']
need=('ref','origin','layer','support','weights','observable','rank','status','statement','checks')
check('RG1','register has %d items (declared n_rows %d), each with all required fields'%(len(Rg),RJ['n_rows']),len(Rg)==RJ['n_rows']>=130 and all(all(r.get(k) for k in need) for r in Rg))
check('RG1','origin codes are INT/TRF/GEN/EXT (combinations), layers within G/L1/L2/L3/L4, status in the declared vocabulary',all(set(re.split(r'[/ ,]+',r['origin']))<= {'INT','TRF','GEN','EXT','-'} for r in Rg) and all(set(re.split(r'[ ,]+',r['layer']))<= {'G','L1','L2','L3','L4','n/a'} for r in Rg) and all(set(re.split(r'\s*/\s*',r['status']))<= {'PROVED','PROVED-CONDITIONAL','FINITE-EXACT','NUMERICAL','CONJECTURE','SUPERSEDED','FACT','DEFINITION'} for r in Rg))
refs=[r['ref'] for r in Rg]; check('RG1','register references are unique and fully numbered (no unresolved label)',len(set(refs))==len(refs) and not any('?' in x for x in refs) and not any('@' in json.dumps(r) for r in Rg))
cnt_status={}
for r in Rg: cnt_status[r['status']]=cnt_status.get(r['status'],0)+1
check('RG1','status counts in the register file add up to the row count and match the JSON header',sum(cnt_status.values())==len(Rg) and cnt_status==RJ['status_counts'])
def toks(t): return [x.strip() for x in re.split(r',\s*(?=v\d)',re.sub(r'\([^)]*\)','',t)) if x.strip()]
def resolves(tok):
    m=re.match(r'(v[\d.]+):(.+)$',tok)
    if not m: return False
    v,nn=m.groups()
    for rf in refs:
        mv=re.match(r'(v[\d.]+):(.+)$',rf)
        if mv.group(1)!=v: continue
        if mv.group(2)==nn: return True
        a=re.match(r'^(\d+)\.(\d+)-(\d+)\.(\d+)$',mv.group(2)); b=re.match(r'^(\d+)\.(\d+)-(\d+)$',mv.group(2)); x=re.match(r'^(\d+)\.(\d+)$',nn)
        if x:
            xx,yy=map(int,x.groups())
            if a and int(a.group(1))==int(a.group(3))==xx and int(a.group(2))<=yy<=int(a.group(4)): return True
            if b and int(b.group(1))==xx and int(b.group(2))<=yy<=int(b.group(3)): return True
    return False
v12=json.load(open('../data/v012_label_numbers.json'))
v12refs={('v012:'+n) for n in v12.values()}
unres=[(r['ref'],t) for r in Rg for t in toks(r['depends']) if not resolves(t) and t not in v12refs]
check('RG1','every dependency of every register item resolves to a register item or to a numbered item of version 012 (concordance links)',not unres,str(unres))
check('RG1','items with a replaced predecessor: %d (concordance rows)'%sum(1 for r in Rg if r['supersedes']),sum(1 for r in Rg if r['supersedes'])>=14)
AU=json.load(open('../data/label_audit.json'))
src=''.join(open('../'+f).read() for f in sorted(os.listdir('..')) if f.startswith('mics_i_v0121') and f.endswith('.tex'))
tex_labels=sorted(set(re.findall(r'\\begin\{(?:thm|prop|lem|cor|conj|rem|defn|obs|comp)\}(?:\[[^\n]*?\])?\s*\\label\{([^}]+)\}',src)))
newrows={r['label'] for r in Rg if r.get('scope')=='v012.1'}; oldrows={r['label'] for r in Rg if r.get('scope')=='v012'}
check('AU1','label audit, fail-closed: every theorem-type label of version 012.1 (%d) has a register row; the list of missing labels is empty'%len(tex_labels),AU['tex_labels']==tex_labels and len(tex_labels)==26 and AU['missing_v0121_labels']==[] and set(tex_labels)<=newrows)
check('AU1','every label of version 012 (%d) is covered by a row of version 012.1 or by a row of version 012 (the withdrawn conjecture); list of missing labels empty'%len(v12),AU['missing_v012_labels']==[] and set(v12)<=newrows|oldrows and oldrows=={'conj:exact'})
check('AU1','aliases: each restated item of version 012 (12.1, 12.2, 12.4, 12.5, 12.6) carries its version-012 number',all(next(r for r in Rg if r.get('label')==l and r['scope']=='v012.1')['aliases']=='v012:'+v12[l] for l in ('prop:inv','lem:mult','thm:tail','thm:simple','def:Q')))
check('AU1','concordance appendix lists all 19 labels of version 012',all(('v012:'+n) in open('../app_conc.tex').read() for n in v12.values()))
rs=open('../regstats.tex').read()
check('AU1','abstract count: \\regrows in regstats.tex equals the register row count and the abstract uses it',('\\newcommand{\\regrows}{%d}'%len(Rg)) in rs and '\\regrows' in open('../mics_i_v0121.tex').read())
# ---- H1: hygiene
docs=[open('../'+f).read() for f in os.listdir('..') if f.endswith('.md') or f.endswith('.tex')]
codes=[open(f).read() for f in os.listdir('.') if f.endswith('.py') and f not in ('verify_v0121.py','verify_v012.py')]
bad=[w for w in ('draft','utm_') if any(w in t for t in docs)]
check('H1','no forbidden words in tex or md',not bad,str(bad))
tex=src
check('H1','no raw # in the LaTeX sources (math mode safe)','#' not in tex.replace('\\#',''))
check('H1','no wildcard rm in code and no push of any kind in code',not any(re.search(r'rm\s+-?\w*\s*\*|git\s+push',t) for t in codes))
check('H1','register file has Layer and Weights columns',os.path.exists('../THEOREM_REGISTER.md') and 'Layer' in open('../THEOREM_REGISTER.md').read() and 'Weights' in open('../THEOREM_REGISTER.md').read())
check('H1','no link-tracking parameters and the arXiv link has no suffix',all('utm_' not in t for t in docs) and all(re.search(r'arxiv\.org/abs/2609\.18067(?![0-9v])',t) is not None for t in docs if 'arxiv.org' in t))
prov=open('../PROVENANCE.md').read() if os.path.exists('../PROVENANCE.md') else ''
check('PV1','provenance lines match pattern (19 frozen archives, v001 to v012)',len(re.findall(r'^- MICS-I_v[0-9.]+\.zip ([0-9a-f]{64})$',prov,re.M))==19 and '- MICS-I_v012.zip 185a6aeb0bee603a00b60c79b1d6323c76d6e1a2d7ce687b568f9f94ab53413a' in prov)
check('EV1','frozen evaluator hash (unchanged)',hashlib.sha256(open('mics2_core.py','rb').read()).hexdigest()=='c1fa839a5be98b4e16a33bc34a712fdbddfe5c51ec725160419470d8bc4a38b9')
total=P+Fl+1
cnt_file='../data/verifier_count.txt'
check('RG1','the check count printed in the record (regstats.tex) equals the number of checks of this run (%d)'%total,('\\newcommand{\\vernchecks}{%d}'%total) in open('../regstats.tex').read())
if Fl==0 and '--no-count' not in sys.argv: open(cnt_file,'w').write(str(P))
print('seconds',round(time.time()-t0)); print('PASSED',P,'FAILED',Fl)
sys.exit(1 if Fl else 0)
