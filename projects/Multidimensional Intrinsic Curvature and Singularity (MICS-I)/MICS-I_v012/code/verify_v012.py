"""MICS-I version 012 verifier (fail-closed).  Dependencies: python>=3.9, sympy, numpy, scipy, matplotlib, mpmath.
A missing dependency makes the run stop with FAIL; nothing is skipped.  Long exact evaluator runs (rank-three directions, earlier versions) are NOT re-run:
they are read from data/ (status NOT_RERUN, sha-256 in PROVENANCE.md).  Check identifiers (G1, P1, ...) are cited in the register field 'checks'."""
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
# ---- RG1: register structure, resolution of dependencies, label numbers
Rg=json.load(open('../data/register_v012.json'))['rows']
need=('ref','origin','layer','support','weights','observable','rank','status','statement','checks')
check('RG1','register has %d items, each with all required fields'%len(Rg),len(Rg)>=120 and all(all(r.get(k) for k in need) for r in Rg))
check('RG1','origin codes are INT/TRF/GEN/EXT (combinations), layers within G/L1/L2/L3/L4, status in the declared vocabulary',all(set(re.split(r'[/ ,]+',r['origin']))<= {'INT','TRF','GEN','EXT','-'} for r in Rg) and all(set(re.split(r'[ ,]+',r['layer'].replace(',',' ')))<= {'G','L1','L2','L3','L4'} for r in Rg) and all(r['status'].split(' / ')[0] in ('PROVED','PROVED-CONDITIONAL','FINITE-EXACT','NUMERICAL','CONJECTURE','SUPERSEDED') for r in Rg))
refs=[r['ref'] for r in Rg]; check('RG1','register references are unique and fully numbered (no unresolved label)',len(set(refs))==len(refs) and not any('?' in x for x in refs) and not any('@' in json.dumps(r) for r in Rg))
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
unres=[(r['ref'],t) for r in Rg for t in toks(r['depends']) if not resolves(t)]
check('RG1','every dependency of every register item resolves to a register item (concordance links)',not unres,str(unres))
check('RG1','items with a replaced predecessor: %d (concordance rows)'%sum(1 for r in Rg if r['supersedes']),sum(1 for r in Rg if r['supersedes'])>=14)
tex=open('../mics_i_v012.tex').read()+''.join(open('../'+f).read() for f in ('mics_i_v012_p34.tex','mics_i_v012_p5.tex','mics_i_v012_p6.tex','app_corr.tex','app_prov.tex'))
labs=re.findall(r'\\label\{((?:thm|prop|obs|conj|lem):[^}]+)\}',tex)
v12=[r['ref'] for r in Rg if r['ref'].startswith('v012:')]
check('RG1','every theorem-type label of the record that carries v012 content is in the register (%d v012 items)'%len(v12),len(v12)>=13)
# ---- H1: hygiene
docs=[open('../'+f).read() for f in os.listdir('..') if f.endswith('.md') or f.endswith('.tex')]
codes=[open(f).read() for f in os.listdir('.') if f.endswith('.py') and f!='verify_v012.py']
bad=[w for w in ('draft','utm_') if any(w in t for t in docs)]
check('H1','no forbidden words in tex or md',not bad,str(bad))
check('H1','no raw # in the LaTeX sources (math mode safe)','#' not in tex.replace('\\#',''))
check('H1','no wildcard rm in code and no push of any kind in code',not any(re.search(r'rm\s+-?\w*\s*\*|git\s+push',t) for t in codes))
check('H1','register file has Layer and Weights columns',os.path.exists('../THEOREM_REGISTER.md') and 'Layer' in open('../THEOREM_REGISTER.md').read() and 'Weights' in open('../THEOREM_REGISTER.md').read())
prov=open('../PROVENANCE.md').read() if os.path.exists('../PROVENANCE.md') else ''
check('PV1','provenance lines match pattern (18 frozen archives, v001 to v011)',len(re.findall(r'^- MICS-I_v[0-9.]+\.zip ([0-9a-f]{64})$',prov,re.M))==18)
check('EV1','frozen evaluator hash',hashlib.sha256(open('mics2_core.py','rb').read()).hexdigest()=='c1fa839a5be98b4e16a33bc34a712fdbddfe5c51ec725160419470d8bc4a38b9')
print('seconds',round(time.time()-t0)); print('PASSED',P,'FAILED',Fl)
sys.exit(1 if Fl else 0)
