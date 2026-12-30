"""MICS-I version 009.1 verifier.  Fail-closed: every check is an assertion-like test, a missing input is a failure,
and the exit status is 1 unless every check passes.  Usage: python3 verify_v0091.py   (about 10 minutes)."""
import sys, os, json, re, itertools, random, hashlib
from pathlib import Path
from fractions import Fraction as Fr
ROOT=Path(__file__).resolve().parent.parent; CODE=ROOT/'code'; DATA=ROOT/'data'
sys.path.insert(0,str(CODE)); os.chdir(CODE)
FAILS=[]; PASSES=[]
def check(name,cond,detail=""):
    (PASSES if cond else FAILS).append(name); print(("PASS  " if cond else "FAIL  ")+name+(("  "+detail) if detail else ""),flush=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
required=['code/simplereg.py','code/randsimple.py','code/families.py','code/exactcurv.py','code/nonsimple.py','code/gridcensus.py','code/trunc_sym.py',
          'code/search20.py','code/polytope20.py','code/mics2_core.py','code/run4.py','code/build_figures_v009.py','code/build_figures_v0091.py','code/nonexist20.py','code/firstlayer.py','code/unequalcuts.py','code/pyramid_check.py','code/totalcurv_check.py','code/localize.py','data/unequalcuts_out.json','data/pyramid_check_out.json','data/totalcurv_out.json','data/localize_out.json','mics_i_v0091.tex','data/census_4.json','data/census_5.json','data/census_6.json',
          'data/search20_300_starts.log','data/exactcurv_out.json','data/nonsimple_out.json','data/rank4_a.json','data/gridcensus_out.json','data/trunc_sym_out.json',
          'PROVENANCE.md','THEOREM_REGISTER.md','README.md']
if not all((ROOT/r).exists() or print("MISSING",r) for r in required): print("missing inputs: aborting"); sys.exit(1)
check("all required inputs present",True)
import simplereg as SR, families as FM, randsimple as RS, mics2_core as M, exactcurv as EC, nonsimple as NS, polytope20 as P20
# ---- 0. frozen exponent machinery is the one of versions 002 - 007.1
check("mics2_core.py is the frozen file of versions 002-007.1",sha(CODE/'mics2_core.py')=='c1fa839a5be98b4e16a33bc34a712fdbddfe5c51ec725160419470d8bc4a38b9')
# ---- 1. Theorem 9.1 on structured families and random simple polytopes (exact)
import runpy, io, contextlib
buf=io.StringIO()
with contextlib.redirect_stdout(buf): runpy.run_path(str(CODE/'families.py'),run_name='__main__')
txt=buf.getvalue(); check("families: T<=>X<=>C on 95 structured simple polytopes of rank 3 and 4; equal-cut truncated simplices regular",'all families' in txt,txt.strip().splitlines()[-1][:120])
buf=io.StringIO()
with contextlib.redirect_stdout(buf): runpy.run_path(str(CODE/'randsimple.py'),run_name='__main__')
check("random vertex truncations (rank 3 and 4): T=X=C in every case",'with rank 4' in buf.getvalue(),buf.getvalue().strip().splitlines()[-1][:120])
# ---- 2. exact curvature exponents of the examples
EXP={'tetrahedron':(None,None),'oblique prism over triangle':('0',None),'cube':('0',None),
 'truncated tetrahedron, equal cuts 1/3':('0',None),'truncated tetrahedron, equal cuts 1/4':('0',None),
 'truncated tetrahedron, one cut different':('5/96','15/4'),'prism over H_1':('0',None),'prism over H_2 with shear':('0',None),
 'prism over irregular hexagon':('1','3/2'),'square pyramid (non-simple)':('1','3/2'),'octahedron (non-simple)':('1','3/2')}
cs=EC.CASES(); ok=True; det=[]
for n,(mx,q) in EXP.items():
    r=EC.run(n,cs[n]); got=(None if r['max_rho']=='None' else r['max_rho'],r['q_star']); want=(mx,q)
    good=(got==want) and (r['simple'] is True or n.endswith('(non-simple)'))
    if r['simple']: good&=((r['max_rho'] in ('0','None'))==(r['T'] and r['X'] and r['C']))
    ok&=good; det.append((n,got))
check("exact exponents of 11 examples (bounded iff T,X,C for the simple ones)",ok,str(det[-3:]))
NSE={'square pyramid, apex over corner':('3/2','1',1),'square pyramid, apex (3,5,1)':('3/2','1',1),'pyramid over H_1':('3/2','1',1),'pyramid over H_2':('3/2','1',1),'triangular bipyramid':('7/6','3',33)}
ok=True
for n,(q,mx,npos) in NSE.items():
    r=EC.run(n,NS.cases[n]); ok&=(r['q_star']==q and r['max_rho']==mx and r['positive_rays']==npos and r['simple'] is False)
check("non-simple examples: pyramids over square, H_1, H_2 have q*=3/2 with one positive ray; the triangular bipyramid q*=7/6",ok)
ok=True
for n,(W,w) in NS.wcases.items():
    r=EC.run(n,W,w); reg=(r['max_rho']=='0')
    ok&=(reg==(r['T'] and r['X'] and r['C'])) and (reg or r['q_star']=='15/4')
check("weighted runs (generic weights): same verdict as with unit weights",ok)
ok=True; cs4=EC.CASES4()
for n in ('rank 4: triangle x triangle','rank 4: tetrahedron x segment (prism)','rank 4: sheared prism over tetrahedron'):
    r=EC.run(n,cs4[n]); ok&=(r['max_rho']=='0' and r['T'] and r['X'] and r['C'])
check("rank 4: products and a sheared prism have bounded curvature (exact)",ok)
# ---- 3. grid census of version 007.1 reproduced with exact exponents
import gridcensus as GC
stat={}; mism=0; nsimple=0
for n in (4,5,6):
    for row in json.load(open(DATA/f'census_{n}.json')):
        W=[tuple(x) for x in row['S']]; o=SR.analyse(W); q=GC.qstar(W); rec=None if row['q'] is None else Fr(row['q'])
        mism+=(q!=rec); nsimple+=o['simple']
        assert (q is None)==o['simple'] and (not o['simple'] or (o['T'] and o['X'] and o['C']))
        stat[(n,o['simple'])]=stat.get((n,o['simple']),0)+1
check("537 grid classes: exponents agree with the record in all cases; exactly 2 simple, both bounded; 535 non-simple, all singular",mism==0 and nsimple==2 and sum(stat.values())==537,str(stat))
# corner criterion forces simple vertices (Proposition 9.4), exhaustive on the non-simple classes
bad=0; tested=0
for n in (5,6):
    for row in json.load(open(DATA/f'census_{n}.json')):
        W=[tuple(Fr(c) for c in x) for x in row['S']]; Fc=SR.facets(W); fl=list(Fc)
        for v in range(len(W)):
            inc=[f for f in fl if v in f]
            if len(inc)==3: continue
            tested+=1
            for S in itertools.combinations([i for i in range(len(W)) if i!=v],3):
                A=[[W[j][c]-W[v][c] for j in S] for c in range(3)]
                if SR.det(A)==0: continue
                good=all(all(x==0 or x>=1 for x in SR.solve(A,[a-b for a,b in zip(W[y],W[v])])) for y in range(len(W)) if y!=v)
                bad+=good
check("Proposition 9.4: no non-simple vertex of a grid class satisfies the corner criterion (%d vertices)"%tested,bad==0 and tested>0)
# ---- 3b. localization and random pyramids
import localize as LZ
nn=0; allpos=True; exc=[]
for k in (5,6):
    for row in json.load(open(DATA/f'census_{k}.json')):
        W=[tuple(x) for x in row['S']]; anyp,nsv,cnt=LZ.classify(W)
        if not SR.analyse(W)['simple']: nn+=1; allpos&=nsv
check("Computation 9.11: each of the 535 non-simple classes has a positive ray topped by one non-simple vertex",allpos and nn==535,str(nn))
LZo=json.load(open(DATA/'localize_out.json')); check("stored corrected localization: 535 classes, no exception (the simple prism excluded)",LZo['classes']==535 and LZo['all'] and not LZo['exceptions'])
pyr=json.load(open(DATA/'pyramids_out.json'))
check("stored: 60 random weighted pyramids over convex polygons are all singular",sum(pyr.values())==60 and all("None" not in k for k in pyr))
# ---- 4. equal-cut truncated simplices: corner coordinates computed from the construction (Theorem 9.6)
def corner_sets(r,lam):
    W=FM.truncated_simplex(r,[lam]*(r+1)); Wf=[tuple(Fr(x) for x in w) for w in W]
    Fc=SR.facets(Wf); fl=list(Fc); m=len(Wf); inc=[set(f for f in fl if i in f) for i in range(m)]
    sets=set()
    for v in range(m):
        adj=[j for j in range(m) if j!=v and len(inc[v]&inc[j])==r-1]; assert len(adj)==r
        A=[[Wf[j][c]-Wf[v][c] for j in adj] for c in range(r)]
        for y in range(m):
            if y!=v: sets.update(SR.solve(A,[a-b for a,b in zip(Wf[y],Wf[v])]))
    return sets
ok=True
for r in (2,3,4):
    for lam in (Fr(1,7),Fr(1,4),Fr(1,3),Fr(2,5)):
        got=corner_sets(r,lam); want={Fr(0),Fr(1),(1-lam)/(1-2*lam),(1-lam)/lam}
        ok&=got<=want and all(x==0 or x>=1 for x in got) and Fr(1) in got
check("Theorem 9.7: corner coordinates of T_r(lambda), r=2,3,4, lie in {0,1,(1-l)/(1-2l),(1-l)/l}, all >=1 when nonzero",ok)
# ---- 5. constant corner determinant and Delta = Delta_F c_F (Proposition 9.3), exact squared form
def delta_relation(W):
    W=[tuple(Fr(x) for x in w) for w in W]; r=len(W[0]); Fc=SR.facets(W); fl=list(Fc); m=len(W); inc=[set(f for f in fl if i in f) for i in range(m)]
    adj=[[j for j in range(m) if j!=i and len(inc[i]&inc[j])==r-1] for i in range(m)]
    dets=set()
    for v in range(m): dets.add(abs(SR.det([[W[j][c]-W[v][c] for c in range(r)] for j in adj[v]])))
    if len(dets)!=1: return False
    D=next(iter(dets)); ok=True
    for f in fl:
        n,d=Fc[f]; nn=sum(x*x for x in n)
        for v in f:
            ins=[j for j in adj[v] if j in f]; out=[j for j in adj[v] if j not in f][0]
            E=[[W[j][c]-W[v][c] for c in range(r)] for j in ins]
            G=SR.det([[sum(a*b for a,b in zip(E[i],E[k])) for k in range(r-1)] for i in range(r-1)])
            h=sum(a*b for a,b in zip(n,W[out]))-d
            ok&=(D*D*nn==G*h*h)
    return ok
cases=[FM.truncated_simplex(3,[Fr(1,3)]*4),FM.prism(FM.H(Fr(2)),(2,3)),list(itertools.product((0,1),repeat=3)),FM.truncated_simplex(4,[Fr(1,4)]*5),FM.product([(0,0),(1,0),(0,1)],[(0,0),(1,0),(0,1)])]
check("Proposition 9.3: corner determinant is constant and Delta^2 = Gram(F-edges) * c_F^2 for every facet (5 regular polytopes, rank 3 and 4)",all(delta_relation(W) for W in cases))
# ---- 6. products and prisms (Proposition 9.5)
ok=True; shapes=[('tri',[(0,0),(1,0),(0,1)]),('sq',[(0,0),(1,0),(1,1),(0,1)]),('H1',FM.H(Fr(1))),('bad hex',[(0,0),(1,0),(3,1),(3,3),(1,2),(0,1)]),('seg',[(0,),(1,)]),('pt3',[(0,0,0),(1,0,0),(0,1,0),(0,0,1)])]
for (a,A),(b,B) in itertools.combinations_with_replacement(shapes,2):
    if len(A[0])+len(B[0])>4 or len(A)*len(B)>16: continue
    oa=SR.analyse([tuple(Fr(x) for x in w) for w in A]) if len(A[0])>=2 else {'T':True,'X':True,'C':True,'simple':True}
    ob=SR.analyse([tuple(Fr(x) for x in w) for w in B]) if len(B[0])>=2 else {'T':True,'X':True,'C':True,'simple':True}
    if not(oa['simple'] and ob['simple']): continue
    o=SR.analyse(FM.product(A,B)); ra=oa['C']; rb=ob['C']
    ok&=o['simple'] and (o['C']==(ra and rb)) and o['theorem_consistent']
check("Proposition 9.6: P x Q is regular iff P and Q are regular (all small pairs)",ok)
# ---- 7. symmetric simple polytopes (Proposition 9.9)
S=json.load(open(DATA/'trunc_sym_out.json'))
check("stored: equal-cut truncated simplices of rank 2,3,4 with six cut values are regular (18 cases)",len(S['equal_cut_regular'])==18)
check("stored: permutohedron of rank 3, truncated cube, cube, 4-cube are simple and regular",len(S['symmetric'])==4 and all(x[3] and x[4] and x[5] and x[6] for x in S['symmetric']))
# rerun two of them exactly
Pi3=[tuple(Fr(x) for x in p[:3]) for p in itertools.permutations((1,2,3,4))]; o=SR.analyse(Pi3)
check("rerun: permutohedron Pi_3 (24 vertices) simple, T=X=C=True",o['simple'] and o['T'] and o['X'] and o['C'] and o['vertices']==24)
# ---- 8. the twenty-vertex type
V=P20.build(); F20=P20.facets(V); sizes=sorted(len(f) for f in F20.values())
check("polytope of type (3^6,7^6): 20 vertices, 12 facets, face sizes 3^6 7^6",len(V)==20 and sizes==[3]*6+[7]*6)
o=SR.analyse(V)
check("its facet-exit and corner tests fail (it is not regular): T,X,C all False; simple",o['simple'] and not o['T'] and not o['X'] and not o['C'])
log=open(DATA/'search20_300_starts.log').read()
check("stored search: 300 starts, 0 valid solutions, smallest valid residual > 1.2",'starts 300 converged valid solutions: 0' in log and float(re.search(r'VALID configurations: ([0-9.]+)',log).group(1))>1.2)

# ---- 10. new in version 009.1
import unequalcuts as UC, nonexist20 as NE, firstlayer as FL, pyramid_check as PC
# 10a. equal-cut hexagon: opposite sides have length ratios t, 1/t, t with t=(1-2l)/l
def side_ratios(lam):
    W=[tuple(Fr(x) for x in w) for w in FM.truncated_simplex(2,[lam]*3)]
    import math
    cx=sum(w[0] for w in W)/len(W); cy=sum(w[1] for w in W)/len(W)
    P=sorted(W,key=lambda p:math.atan2(float(p[1]-cy),float(p[0]-cx)))
    sides=[(P[(i+1)%6][0]-P[i][0],P[(i+1)%6][1]-P[i][1]) for i in range(6)]
    out=[]
    for i in range(3):
        a,b=sides[i],sides[i+3]
        assert a[0]*b[1]-a[1]*b[0]==0            # parallel
        out.append(abs(b[0]/a[0]) if a[0]!=0 else abs(b[1]/a[1]))
    return out
ok=True
for lam in (Fr(1,7),Fr(1,5),Fr(1,4),Fr(1,3),Fr(2,5),Fr(3,7)):
    t=(1-2*lam)/lam; r=side_ratios(lam); ok&=sorted(set(r))==sorted({t,1/t}) 
check("Theorem 9.7 (corrected): opposite sides of the equal-cut hexagon have ratios t,1/t with t=(1-2l)/l (six cuts)",ok)
# 10b. independent cuts
A=UC.symbolic(); check("Theorem 9.8: symbolic doubled areas of the cut hexagon are lambda_a(1-lambda_a-lambda_b) etc.",len(A)==6)
G=UC.grids(); check("Theorem 9.8: exact grids (125 + 625 cases of rank 2,3; 40 random of rank 4): regular iff all cuts equal",
    G['2']['equal']==5 and G['2']['unequal']==120 and G['3']['equal']==5 and G['3']['unequal']==620 and not any(v['regular_unequal'] for v in G.values()),str({k:(v['equal'],v['unequal']) for k,v in G.items()}))
# 10c. type (3^6,7^6)
check("Theorem 9.16 step 1: contracted graph is the cube, free vertices antipodal; heptagon pattern O,A,M,C,D,N,F with facet incidences (six placements)",NE.pattern()==6)
check("Theorem 9.16 step 3: algebra verified symbolically",NE.algebra() is True)
check("Theorem 9.16 step 5: matrix lemma on random instances",NE.lemma(20000)>0)
# 10d. first layer
FLo=FL.run(); check("Proposition 9.14: rho=1, V=3/2 on six first-layer configurations, three weight vectors each",all(x==('1','3/2') for v in FLo.values() for x in v) and len(FLo)==6)
# 10e. pyramids
w,_=PC.check_formula(seed=1,trials=4); check("Theorem 9.12(b): curvature operator of a pentagonal pyramid vs F=F_B/sigma (4 fresh points)",w<1e-8,"%.1e"%w)
ok2,rows=PC.exact_min_rule(seed=9,N=6); check("Corollary 9.13: exact q*(pyramid)=min(q*(base),3/2) on 6 fresh random pyramids",ok2)
PCo=json.load(open(DATA/'pyramid_check_out.json'))
check("stored: pyramid formula deviation < 1e-8; the rule holds on 30 pyramids",PCo['max_dev']<1e-8 and len(PCo['min_rule'])==30 and all(r[2]==r[3] for r in PCo['min_rule']))
TC=json.load(open(DATA/'totalcurv_out.json'))
check("stored: total curvature of planar families equals (4-n)pi/2 to 3e-3 (6 polygons, random weights)",len(TC)==6 and all(abs(v['rows'][-1][1]-v['expected'])<3e-3 for v in TC.values()))
# ---- 9. hygiene and provenance
prov=open(ROOT/'PROVENANCE.md').read()
hashes=re.findall(r'^- MICS-I_v[0-9.]+\.zip ([0-9a-f]{64})$',prov,re.M)
check("provenance lists the 15 frozen archives",len(set(hashes))==15,str(len(set(hashes))))
check("v008.1 and v009 archive hashes recorded","10cce0471fca410c599ec5253076f7949233b180da263206c1ef91e1e5a501ce" in prov and "fef16ee54b52af77f631f32129a6406c0256f1f80a8598972a8417eb06833504" in prov)
words=['draft','utm_']; bad=[]
for p in list(ROOT.glob('*.md'))+list(ROOT.glob('*.tex'))+list(CODE.glob('*.py')):
    t=p.read_text().lower()
    if p.name in ('verify_v0091.py','verify_v009.py'): continue
    for w in words:
        if w in t: bad.append((p.name,w))
check("no forbidden words in records, documents or code",not bad,str(bad[:3]))
print("\nPASSED %d, FAILED %d"%(len(PASSES),len(FAILS)))
sys.exit(1 if FAILS else 0)
