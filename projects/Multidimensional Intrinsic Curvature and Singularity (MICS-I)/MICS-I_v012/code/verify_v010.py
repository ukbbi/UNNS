"""MICS-I version 010 verifier (fail-closed).  Dependencies: python>=3.9, sympy, numpy, scipy, matplotlib, mpmath.
Without sympy the checks that need it are reported FAIL, never skipped.  Slow exact runs of the earlier data (hypercube of rank 4: ten minutes)
are NOT re-run here; their recorded outputs are read from data/ and checked for consistency (status NOT_RERUN, with sha-256 in PROVENANCE.md)."""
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
import grammar as G, gen_check as GC, simplereg as SR, bmin, mics2_core as MC, tailcheck
# 1 label arithmetic
ok=True
for n in range(1,400):
    q=Fr((n+1)**2,n); ps=G.primes_of([n]); w=G.wvec(n,ps)
    val=Fr(1)
    for p,e in zip(ps,w): val*=Fr(p)**e
    ok&=(val==q)
check('w_n reproduces (n+1)^2/n for n<400',ok)
ok=True
for n in range(1,300):
    ps=G.primes_of([n]); w=G.wvec(n,ps); A=1;B=1
    for p,e in zip(ps,w):
        if e<0: A*=p**(-e)
        if e>0: ok&=(e%2==0); B*=p**(e//2)
    ok&=(A==n and B==A+1)
check('inverse criterion A=n, B=A+1, positive coordinates even (n<300)',ok)
# 2 multiplicity lemma: sum vectors and multiplicity vectors are affinely equivalent (bijection, equal affine rank)
def lemma(words,letters):
    P1=GC.affine_coords(words,letters); E=GC.sum_vectors(words,letters)
    return len(P1)==len(E) and G.rank_affine(P1)==G.rank_affine(E) and G.affinely_independent(letters)
fams={'simplex r=4':GC.simplex_words(4),'prism r=4':GC.prism_words(4),'cube r=4':GC.cube_words(4),'trunc r=3 (1,2)':GC.trunc_words(3,1,2),
      'products [2,2,1]':GC.product_words_dims([2,2,1]),'pyramid [2,1]':GC.pyramid_words([2,1])}
for nm,(ws,L,B) in fams.items(): check('multiplicity lemma: '+nm,lemma(ws,L))
# 3 generated families: counts, block lengths, regularity (T,X,C exact), ranks 2..6
for r in range(2,7):
    ws,L,B=GC.simplex_words(r); Pn=GC.affine_coords(ws,L); o=SR.analyse(Pn)
    check('simplex r=%d: endpoints r+1, block 1, regular'%r,len(Pn)==r+1 and B==1 and o['simple'] and o['T'] and o['X'] and o['C'])
    ws,L,B=GC.prism_words(r); Pn=GC.affine_coords(ws,L); o=SR.analyse(Pn)
    check('prism r=%d: endpoints 2r, block 2, regular'%r,len(Pn)==2*r and B==2 and G.rank_affine(Pn)==r and o['simple'] and o['T'] and o['X'] and o['C'])
    ws,L,B=GC.cube_words(r); Pn=GC.affine_coords(ws,L); o=SR.analyse(Pn)
    check('hypercube r=%d: endpoints 2^r, block r, regular'%r,len(Pn)==2**r and B==r and G.rank_affine(Pn)==r and o['simple'] and o['T'] and o['X'] and o['C'])
    ws,L,B=GC.trunc_words(r,1,2); Pn=GC.affine_coords(ws,L); o=SR.analyse(Pn)
    check('truncated simplex r=%d (a,b)=(1,2): endpoints r(r+1), block 3, regular'%r,len(Pn)==r*(r+1) and B==3 and G.rank_affine(Pn)==r and o['simple'] and o['T'] and o['X'] and o['C'])
for dims in ([2,2],[3,2],[2,1,1],[3,3],[2,2,1]):
    ws,L,B=GC.product_words_dims(dims); Pn=GC.affine_coords(ws,L); o=SR.analyse(Pn)
    check('product of simplices %s: endpoints prod(d+1), block k, regular'%dims,len(Pn)==math.prod(d+1 for d in dims) and B==len(dims) and G.rank_affine(Pn)==sum(dims) and o['simple'] and o['T'] and o['X'] and o['C'])
for (a,b) in ((1,3),(2,3)):
    for r in (2,3):
        ws,L,B=GC.trunc_words(r,a,b); Pn=GC.affine_coords(ws,L); o=SR.analyse(Pn)
        check('truncated simplex r=%d (a,b)=(%d,%d) regular, block a+b'%(r,a,b),len(Pn)==r*(r+1) and B==a+b and o['simple'] and o['T'] and o['X'] and o['C'])
# exact curvature (rho) on the fast cases, stored data for the slow ones
def qstar(Pn,w=None):
    C=MC.Config(Pn,w); mx=None; q=None
    for u in C.rays():
        rho=C.rho(u)
        if rho is None: continue
        if mx is None or rho>mx: mx=rho
        if rho>0:
            v=C.V(u)/rho; q=v if q is None or v<q else q
    return mx,q
for nm,(ws,L,B) in {'prism r=3':GC.prism_words(3),'cube r=3':GC.cube_words(3),'truncated tetrahedron r=3 (1,2)':GC.trunc_words(3,1,2),'products [2,2]':GC.product_words_dims([2,2])}.items():
    for w in (None,[(i*7)%11+1 for i in range(64)]):
        Pn=GC.affine_coords(ws,L); ww=None if w is None else w[:len(Pn)]
        mx,q=qstar(Pn,ww); check('exact rho: %s weights %s bounded (max rho = 0)'%(nm,'1' if w is None else 'varied'),mx==0)
stored=json.load(open('../data/gen_check_out.json'))
slow=[r_ for r_ in stored if r_.get('seconds',0)>30]
check('stored slow exact runs (NOT_RERUN, %d rows over 30 s) are bounded (max rho 0)'%len(slow),len(slow)>=1 and all(r_.get('max_rho')=='0' for r_ in slow))
check('stored runs: every regular row has max_rho 0 or no exact run',all((r_.get('max_rho') in ('0','None',None)) for r_ in stored if r_['regular']))
# 4 the same four labels 1,3,5,7 with block length 2
L=[1,3,5,7]; ps=G.primes_of(L)
prism=G.product_words([[1,3,5],[1,7]]); pyr=G.product_words([[1,3],[5,7]])+[(1,1)]
check('labels 1,3,5,7 affinely independent',G.affinely_independent(L))
Pp=GC.affine_coords(prism,L); Py=GC.affine_coords(pyr,L)
check('prism: six endpoints, simple, regular',len(Pp)==6 and SR.analyse(Pp)['simple'] and SR.analyse(Pp)['T'] and SR.analyse(Pp)['X'] and SR.analyse(Pp)['C'])
mx,q=qstar(Pp); check('prism over labels 1,3,5,7: bounded (q*=infinity)',mx==0)
check('pyramid: five endpoints, not simple',len(Py)==5 and not SR.analyse(Py)['simple'])
mx,q=qstar(Py); check('pyramid over labels 1,3,5,7: q*=3/2',q==Fr(3,2),str(q))
mx,q=qstar(GC.affine_coords(*GC.pyramid_words([2,1])[:1],GC.pyramid_words([2,1])[1])); check('rank-4 pyramid over a prism: q*=2=r/2',q==2)
ws,Lw,Bw=GC.pyramid_words([3]); Pn=GC.affine_coords(ws,Lw); o=SR.analyse(Pn)
check('pyramid over a simplex is a simplex (F_B=0): regular, r+1 points',len(Pn)==5 and o['simple'] and o['T'] and o['X'] and o['C'])
# 5 minimum starting state
random.seed(10); bad=0; tests=0
for trial in range(120):
    Bk=random.choice([1,2,3]); nw=random.choice([1,2,3]); words=list({tuple(random.randint(1,30) for _ in range(Bk)) for _ in range(nw)})
    for m in (1,2,3):
        if len(words)**m>300: continue
        Nf,e=G.min_state_formula(words,m); Nb=G.min_state_brute(words,m); tests+=1
        if Nf!=Nb or not G.admissible_everywhere(Nf,words,m): bad+=1
        for p,x in e.items():
            if x>0 and G.admissible_everywhere(Nf//p,words,m): bad+=1
check('minimum starting state: formula = brute force, admissible, minimal (%d random cases)'%tests,bad==0)
Nf,e=G.min_state_formula(prism,5); check('prism 1,3,5,7: N_min(m)=105^m, m=5',Nf==105**5,str(e))
Nf,e=G.min_state_formula(pyr,5); check('pyramid 1,3,5,7: N_min(m)=105^m, m=5',Nf==105**5,str(e))
uni=[(1,2),(3,8)]  # totals: 1:(2),2:(-1+... )
check('uniform admissibility: constant minimum state iff every block total multiplier is an integer',
      all((G.min_state_formula(ws,m)[0]==G.min_state_formula(ws,1)[0]) == all(all(x>=0 for x in [sum(G.wvec(n,G.primes_of({n for w in ws for n in w}))[i] for n in wd) for i in range(len(G.primes_of({n for w in ws for n in w})))]) for wd in ws)
          for ws in ([(1,3),(3,1)],[(1,2),(2,1)],[(3,8),(8,3)],[(1,),(2,)],[(2,3),(3,2)],[(1,8)],[(7,48)]) for m in (4,)))
# 6 block-length functional
tab=json.load(open('../data/block_tables.json'))
def simplex(d): return [tuple([0]*d)]+[tuple(1 if i==j else 0 for i in range(d)) for j in range(d)]
def prodP(A,B): return [a+b for a in A for b in B]
ok=True
for dims in ([1],[2],[1,1],[2,1],[1,1,1],[3,1]):
    Pn=simplex(dims[0])
    for d in dims[1:]: Pn=prodP(Pn,simplex(d))
    ok&=(bmin.Bmin(Pn,len(dims)+1)[0]==len(dims)==tab['products'][str(dims)]['B'])
check('B(product of k simplices)=k exactly (exhaustive search, rank<=4 list)',ok)
check('B([2,2])=2 (stored) and B(cube r=3)=3',tab['products']['[2, 2]']['B']==2 and bmin.Bmin([(a,b,c) for a in (0,1) for b in (0,1) for c in (0,1)],3)[0]==3)
ok=True
for key,v in tab['hexagons'].items():
    p,q=map(int,key.split('/')); ok&=(v['B']==p+2*q==v['predicted'])
check('hexagon H_{p/q}: B=p+2q for all coprime q<=p<=7 (stored exhaustive table, %d cases)'%len(tab['hexagons']),ok)
ok=True
for (p,q) in ((1,1),(2,1),(3,1),(3,2),(4,1),(5,2)):
    lam=Fr(q,p+2*q); b=bmin.Bmin(FM_t:=__import__('families').truncated_simplex(2,[lam]*3),p+2*q+1)[0]; ok&=(b==p+2*q)
check('hexagon block lengths recomputed for six cases',ok)
import families as FM
b1=bmin.Bmin(FM.truncated_simplex(2,[Fr(2,5)]*3),6)[0]; b2=bmin.Bmin(FM.truncated_simplex(2,[Fr(1,4)]*3),6)[0]
check('cut 2/5 (t=1/2) has block length 4 < 5 = a+b of the symmetric word family; equals that of cut 1/4 (t=2)',b1==4==b2)
check('truncated tetrahedron: B(cut 1/3)=3, B(1/4)=4, B(1/5)=5',[tab['truncated_tetra'][k] for k in ('1/3','1/4','1/5')]==[3,4,5])
# 7 resonance constant
rr=[tailcheck.ratio(mpmath.mpf(c),k,mpmath.mpf(q),mpmath.mpf(10)**640) for (c,k,q) in ((1,1,1.5),(3,2,2),(0.5,3,2.5))]
check('pyramid tail at resonance: ratio to (C/k)T^{-r/2}(log T)^k within 1% at T=1e640',all(abs(x-1)<0.01 for x in rr),str([float(x) for x in rr]))
rr2=[tailcheck.ratio(mpmath.mpf(c),k,mpmath.mpf(q),mpmath.mpf(10)**640)*k for (c,k,q) in ((1,1,1.5),(3,2,2),(0.5,3,2.5))]
check('the constant C_B (without division by k) is wrong when k_B>1',abs(rr2[1]-2)<0.05 and abs(rr2[2]-3)<0.05)
# 8 first layer in arbitrary rank
import firstlayer_r as FLR
okr=True; seen=set()
for nm,W in FLR.cases().items():
    r=len(W[0]); u=tuple([0]*(r-1)+[-1]); top=max(-w[-1] for w in W)
    levels=sorted(set(-w[-1] for w in W)); delta=levels[-2]-levels[-1] if False else None
    hs=sorted(set(-w[-1] for w in W),reverse=True); delta=hs[0]-hs[1]
    C=MC.Config(W); rho=C.rho(u); V=C.V(u); okr&=(rho==delta and V==Fr(r,2)*delta); seen.add(r)
check('first layer: rho=delta, V=r delta/2 exactly on 6 configurations of ranks 3,4,5',okr and seen=={3,4,5},str(sorted(seen)))
# 9 hygiene
txt=open('../mics_i_v010.tex').read() if os.path.exists('../mics_i_v010.tex') else ''
docs=[open('../'+f).read() for f in os.listdir('..') if f.endswith('.md')]
bad=[w for w in ('draft','utm_') if any(w in t for t in docs+[txt])]
check('no forbidden words in tex or md',not bad,str(bad))
prov=open('../PROVENANCE.md').read() if os.path.exists('../PROVENANCE.md') else ''
check('provenance lines match pattern',len(re.findall(r'^- MICS-I_v[0-9.]+\.zip ([0-9a-f]{64})$',prov,re.M))>=16)
mh=hashlib.sha256(open('mics2_core.py','rb').read()).hexdigest()
check('frozen evaluator hash',mh=='c1fa839a5be98b4e16a33bc34a712fdbddfe5c51ec725160419470d8bc4a38b9')
print('seconds',round(time.time()-t0)); print('PASSED',P,'FAILED',Fl)
sys.exit(1 if Fl else 0)
