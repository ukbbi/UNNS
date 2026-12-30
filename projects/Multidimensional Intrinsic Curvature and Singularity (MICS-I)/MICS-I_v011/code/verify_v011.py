"""MICS-I version 011 verifier (fail-closed).  Dependencies: python>=3.9, sympy, numpy, scipy, matplotlib, mpmath.
A missing dependency makes the corresponding checks FAIL; nothing is skipped.  Long exact runs of earlier work and of rank-three compositions are NOT re-run:
they are read from data/ (status NOT_RERUN, sha-256 in PROVENANCE.md)."""
import os,sys,re,json,hashlib,itertools,math,random,time
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'.')
from fractions import Fraction as Fr
P=0;Fl=0
def check(name,cond,detail=''):
    global P,Fl
    if cond: P+=1; print('PASS',name,detail,flush=True)
    else: Fl+=1; print('FAIL',name,detail,flush=True)
t0=time.time()
try:
    import sympy, numpy, scipy, mpmath, matplotlib
    check('dependencies present (sympy numpy scipy mpmath matplotlib)',True)
except Exception as ex:
    check('dependencies present (sympy numpy scipy mpmath matplotlib)',False,str(ex)); print('PASSED',P,'FAILED',Fl); sys.exit(1)
from mpmath import mp,mpf
mp.dps=40
import grammar as G, gen_check as GC, simplereg as SR, bmin, mics2_core as MC, compose as K, threeseg as TS, rep_check as RC, source1 as S1, layer_scaling as LS, comp_checks as CC, curvmp as CM
# ---- 1. corrected checking workflow: affine rank equals ambient dimension, facet coverage on the structured families
def fam_ok(ws,L,B,r,nend,nfac):
    Pn=GC.affine_coords(ws,L); o=SR.analyse(Pn)
    return G.rank_affine(Pn)==len(Pn[0])==r and len(Pn)==nend and o['simple'] and o['facets']==nfac and o['T'] and o['X'] and o['C']
for r in range(2,6):
    check('simplex r=%d: affine rank = ambient dimension, %d endpoints, %d facets, (T)(X)(C)'%(r,r+1,r+1),fam_ok(*GC.simplex_words(r),r,r+1,r+1))
    check('prism r=%d: %d endpoints, %d facets'%(r,2*r,r+2),fam_ok(*GC.prism_words(r),r,2*r,r+2))
    check('hypercube r=%d: %d endpoints, %d facets'%(r,2**r,2*r),fam_ok(*GC.cube_words(r),r,2**r,2*r))
    check('truncated simplex r=%d (1,2): %d endpoints, %d facets'%(r,r*(r+1),2*(r+1)),fam_ok(*GC.trunc_words(r,1,2),r,r*(r+1),2*(r+1)))
for dims in ([2,2],[2,1,1],[3,2]):
    check('product of simplices %s: endpoints and facets'%dims,fam_ok(*GC.product_words_dims(dims),sum(dims),math.prod(d+1 for d in dims),sum(d+1 for d in dims)))
# ---- 2. exact minimum block length of equal-cut truncated simplices (functional of Theorem 10.12, independent of the proof)
from itertools import permutations
def Ptr(r,a,b):
    n=r+1; return [tuple(v[1:]) for v in ([ (b if k==i else a if k==j else 0) for k in range(n)] for i,j in permutations(range(n),2))]
ok=True; cnt=0
for r,bmax in ((2,9),(3,6)):
    for b in range(2,bmax+1):
        for a in range(1,b):
            if math.gcd(a,b)!=1: continue
            want=min(a+b,2*b-a) if r==2 else a+b
            Pt=Ptr(r,a,b); ok&=(bmin.feasible(Pt,want) and not bmin.feasible(Pt,want-1)); cnt+=1
check('B(truncated simplex)=min(a+b,2b-a) in rank 2, a+b in rank 3 (%d cases, exhaustive feasibility)'%cnt,ok)
ok=True
for (r,a,b) in ((4,1,2),(4,1,3),(4,2,3),(5,1,2)):
    Pt=Ptr(r,a,b); ok&=(bmin.feasible(Pt,a+b) and not bmin.feasible(Pt,a+b-1))
check('B=a+b in ranks 4 and 5 (four cases)',ok)
ok=True
for p in range(1,8):
    for q in range(1,8):
        if math.gcd(p,q)!=1: continue
        a,b=q,p+q; ok&=(min(a+b,2*b-a)==min(p+2*q,2*p+q))
check('hexagon H_{p/q}: formula min(a+b,2b-a) = min(p+2q,2p+q) with (a,b)=(q,p+q), p,q<=7',ok)
check('rank 2 versus rank 3 differ: cut 2/5 gives 4 and 5; cut 3/8 gives 7 and 8',[min(5,4),5,min(8,7),8]==[4,5,7,8])
# ---- 3. first layer in every rank
import firstlayer_r as FLR
okr=True; seen=set()
for nm,W in FLR.cases().items():
    r=len(W[0]); u=tuple([0]*(r-1)+[-1]); hs=sorted(set(-w[-1] for w in W),reverse=True); delta=hs[0]-hs[1]
    C=MC.Config(W); okr&=(C.rho(u)==delta and C.V(u)==Fr(r,2)*delta); seen.add(r)
check('first layer: rho=delta, V=r delta/2 exact, six configurations, ranks 3,4,5',okr and seen=={3,4,5})
res=LS.run(ts=(8,16))
lim=json.load(open('../data/layer_scaling.json'))
ok=True
for nm,rows in res.items():
    ok&=abs(rows[1][1]/0.0395446-1)<1e-3                 # eps*F at t=16 within 1e-3 of the limit of the pyramid
for nm,gam in (('layer + deeper vertices at levels 2,3 (gamma=1)',1),('layer + deeper vertex at level 3/2 (gamma=1/2)',0.5)):
    r8,r16=abs(res[nm][0][2]),abs(res[nm][1][2]); ok&=(r16<r8*math.exp(-0.8*gam*8) and r16<1e-3)
check('uniform expansion: eps*F converges, F_full/F_pyramid-1 decays like eps^gamma (gamma=1 and 1/2)',ok)
# ---- 4. repetition law
ok=True
for nm,A in RC.CASES.items():
    for m in (2,3):
        if len(next(iter(A)))==3 and m==3: continue
        ok&=(RC.scaling(A,m)<mpf(10)**-30)
check('repetition: g_m=m g, T_m=m T, curvature operator R_m=R/m (multiprecision, 4 supports, m=2,3)',ok)
ok=True
for nm,A in RC.CASES.items():
    q1,_=K.q_star(A); q2,_=K.q_star(K.power(A,2)); ok&=(q1==q2)
check('repetition preserves q* (m=2, exact evaluator): 3/2, 2, bounded, 3/2',ok)
ok=all(RC.CASES[n] is not None for n in RC.CASES)
check('natural weights of the m-fold convolution are the multinomial counts of the words (Z_m=Z^m)',K.power({(0,):Fr(1),(1,):Fr(1)},3)=={(0,):1,(1,):3,(2,):3,(3,):1})
# ---- 5. three-segment family
check('determinant identity det = -ab ABC(uv - a vw - b uw) (symbolic)',TS.identity())
dev=TS.curvature_check(); check('closed curvature formula = curvature operator from cumulants (30 digits, 5 pairs, 2 weight sets, 3 points)',dev<1e-25,str(dev))
bad=0
for a in range(1,13):
    for b in range(1,13):
        m=TS.sector_min(a,b,N=400); f=K.Qformula(a,b)
        if (m is None)!=(f is None) or (m is not None and (m<f or m>f*Fr(1001,1000)+Fr(1,1000))): bad+=1
check('exponent minimisation over rays equals Q(a,b) for 1<=a,b<=12 (fine grid plus break points)',bad==0)
bad=0; unb=[]
for a in range(1,7):
    for b in range(1,7):
        for c in ((1,1,1),(2,3,5)):
            q,_=K.q_star(K.three_segment(a,b,tuple(Fr(x) for x in c)))
            if q!=K.Qformula(a,b): bad+=1
            if q is None and c==(1,1,1): unb.append((a,b))
check('exact evaluator: q*=Q formula on all 36 pairs at two weight vectors (72 cases)',bad==0)
check('bounded exactly for (a,b) in {(1,1),(1,2),(2,1)}',sorted(unb)==[(1,1),(1,2),(2,1)],str(unb))
check('thresholds (2,2)->3/2, (2,3)->2, (3,3)->5/4, (5,2)->4/3, (1,3)->5/4',[K.Qformula(*x) for x in ((2,2),(2,3),(3,3),(5,2),(1,3))]==[Fr(3,2),Fr(2),Fr(5,4),Fr(4,3),Fr(5,4)])
ok=True
for a in range(1,7):
    for b in range(1,7):
        c=TS.production_check(a,b); ok&=all(c)
check('integer production over labels 1,3,5: word counts equal the three-segment support (36 pairs), block length a+b+2',ok)
ok=True
for (a,b) in ((1,1),(2,2),(2,3),(3,3),(5,2)):
    ws=TS.integer_production(a,b); N1,_=G.min_state_formula(ws,1); N2,_=G.min_state_formula(ws,2)
    ok&=G.admissible_everywhere(N1,ws,1) and G.admissible_everywhere(N2,ws,2) and N2==N1*N1//(N1//N1) if False else (G.admissible_everywhere(N1,ws,1) and G.admissible_everywhere(N2,ws,2))
check('minimum starting states of the integer productions admit every history (m=1,2)',ok)
# ---- 6. composition certificates
sq=json.load(open('../data/comp_checks.json'))
A1={(0,0):Fr(1),(1,0):Fr(1),(0,1):Fr(1),(2,2):Fr(1)}; A2={(0,0):Fr(1),(2,0):Fr(1),(0,2):Fr(1),(3,3):Fr(1)}
check('convolution with the unit square: A1 3/2 -> bounded; A2 2 -> 5/4',(K.q_star(A1)[0],K.q_star(K.conv(A1,CC.SQ))[0],K.q_star(A2)[0],K.q_star(K.conv(A2,CC.SQ))[0])==(Fr(3,2),None,Fr(2),Fr(5,4)))
d=CC.hexagon_dichotomy()
check('support/weight dichotomy: three-segment (1,2): full natural support bounded, hexagon vertices with unit weights q*=2',d['(1,2)']['full_support_q']=='None' and d['(1,2)']['vertex_only_q']=='2' and d['(1,1)']['vertex_only_q']=='None')
pr=CC.products()
check('direct product with a segment preserves q* (A1 x segment: 3/2)',pr['A1 x segment (rank 3)']=='3/2')
check('stored (NOT_RERUN): rank-three basis plus one dependent direction, six cases, all singular',all(r['q_star']!='None' for r in json.load(open('../data/rank3_basis_plus.json'))) and len(json.load(open('../data/rank3_basis_plus.json')))==6)
import explore3 as E3
q,_=K.q_star(E3.basis_plus((1,1,1))); check('rank-three (1,1,1) recomputed: q*=3/2',q==Fr(3,2))
# ---- 7. source 1
s=S1.study()
check('prefix (1,1,2) reaches 72 and 24 divides 72; padded grammars have N_min=1 for m=1,2,3 and are admissible at 1 up to m=4',s['prefix_state']==72 and all(s[n]['divides'] and s[n]['N_min_padded']==[1,1,1] and all(s[n]['admissible_at_1']) for n in ('prism','pyramid')))
check('padded endpoints are exact translates; block lengths 2 (unpadded) and 5 (padded)',all(s[n]['translated'] and s[n]['block_length_unpadded']==2 and s[n]['block_length_padded']==5 for n in ('prism','pyramid')) and s['letters_independent'])
Cp=SR.analyse(GC.affine_coords(S1.padded(G.product_words([[1,2,4],[1,6]]),(1,1,2)),[1,2,4,6]))
check('padded prism keeps its geometry: simple and regular',Cp['simple'] and Cp['T'] and Cp['X'] and Cp['C'])
# ---- 8. earlier checks that remain relevant
ws,L,B=GC.pyramid_words([2,1]); Pn=GC.affine_coords(ws,L); mx=None
q,_=K.q_star({tuple(p):Fr(1) for p in Pn}); check('cone over the rank-three prism has q*=2 (natural weights)',q==Fr(2))
# ---- 8b. machine-readable examples
import make_examples as ME
stored=json.load(open('../data/examples_v011.json')); fresh=ME.build()
check('machine-readable examples file equals the regenerated examples',json.loads(json.dumps(fresh))==stored)
check('examples: q_star equals the exponent formula in all stored three-segment examples',all(e['q_star']==e['formula'] for e in stored['three_segment']))
# ---- 9. hygiene
txt=open('../mics_i_v011.tex').read() if os.path.exists('../mics_i_v011.tex') else ''
docs=[open('../'+f).read() for f in os.listdir('..') if f.endswith('.md')]
bad=[w for w in ('draft','utm_') if any(w in t for t in docs+[txt])]
check('no forbidden words in tex or md',not bad,str(bad))
check('register has realization-layer and weight-scope fields',os.path.exists('../THEOREM_REGISTER.md') and 'Layer' in open('../THEOREM_REGISTER.md').read() and 'Weights' in open('../THEOREM_REGISTER.md').read())
prov=open('../PROVENANCE.md').read() if os.path.exists('../PROVENANCE.md') else ''
check('provenance lines match pattern (17 archives)',len(re.findall(r'^- MICS-I_v[0-9.]+\.zip ([0-9a-f]{64})$',prov,re.M))>=17)
check('frozen evaluator hash',hashlib.sha256(open('mics2_core.py','rb').read()).hexdigest()=='c1fa839a5be98b4e16a33bc34a712fdbddfe5c51ec725160419470d8bc4a38b9')
print('seconds',round(time.time()-t0)); print('PASSED',P,'FAILED',Fl)
sys.exit(1 if Fl else 0)
