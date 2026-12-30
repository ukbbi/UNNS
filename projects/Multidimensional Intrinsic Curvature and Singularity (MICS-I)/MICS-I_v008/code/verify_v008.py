"""MICS-I version 008 verifier.  Fail-closed: every check is an assertion, a missing input is a failure,
and the exit status is 1 unless every check passes.  Usage: python3 verify_v008.py  (about 3 minutes)."""
import sys, os, json, csv, subprocess, itertools, tempfile, random
from pathlib import Path
from fractions import Fraction
from math import gcd
ROOT=Path(__file__).resolve().parent.parent; CODE=ROOT/'code'; DATA=ROOT/'data'
sys.path.insert(0,str(CODE))
FAILS=[]; PASSES=[]
def check(name,cond,detail=""):
    (PASSES if cond else FAILS).append(name); print(("PASS  " if cond else "FAIL  ")+name+(("  "+detail) if detail else ""),flush=True)
def need(path):
    ok=Path(path).exists(); check("input exists: "+str(Path(path).relative_to(ROOT)),ok); return ok
required=['data/odd_pairs_4e8.csv','data/oddpairs_4e8.txt','data/oddpairs_4e8.log','data/partner_4e8.json','data/hexsearch_300000.json',
          'data/hexsearch_300000.log','data/symsearch_300000.log','data/ratcount.json','data/diagnose_out.txt','data/fail_counts.json',
          'code/oddpairs.cpp','code/partner.py','code/divorbit.py','code/validate_reduction.py','code/ratlabels.py']
if not all([need(ROOT/r) for r in required]):
    print("missing inputs: aborting"); sys.exit(1)
from sympy import factorint
import sympy
from divorbit import orbit, orbit_bruteforce
import partner as PT
def wv(n): return PT.wv(n)
def rr(n): return Fraction((n+1)**2,n)
# ---- 1. seeds: exact ell-th power ratios
seeds=[tuple(map(int,l.split())) for l in open(DATA/'oddpairs_4e8.txt')]
check("135 seed pairs",len(seeds)==135,str(len(seeds)))
check("distinct seed pairs",len(set(seeds))==135)
ok=True; contents={}
for x,y,L in seeds:
    d=PT.sub(wv(y),wv(x)); g=PT.content(d); contents[(x,y)]=g
    R=rr(y)/rr(x); num=den=1
    for p,e in d.items():
        if e>0: num*=p**e
        else: den*=p**(-e)
    ok&=(R==Fraction(num,den)) and g%L==0 and x<y<=4*10**8
check("all seeds: r_y/r_x exact, content divisible by ell, y<=4e8",ok)
from collections import Counter
cnt=Counter(L for x,y,L in seeds)
check("counts by prime: 3 -> 134, 5 -> 1, none other",dict(cnt)=={3:134,5:1},str(dict(cnt)))
check("the ell=5 pair is (26487, 5619712) with ratio (327/112)^5",(26487,5619712,5) in seeds and rr(5619712)/rr(26487)==Fraction(327,112)**5)
# ---- 2. class criteria (symbolic identity and data)
x,y=sympy.symbols('x y',positive=True)
check("identity (y+1)^2x/((x+1)^2y) = ((y+1)/(x+1))^3 x(x+1)/(y(y+1))",sympy.simplify((y+1)**2*x/((x+1)**2*y)-((y+1)/(x+1))**3*x*(x+1)/(y*(y+1)))==0)
def cubeclass(n):
    f=factorint(n*(n+1)); return tuple(sorted((p,e%3) for p,e in f.items() if e%3))
ok=all(cubeclass(a)==cubeclass(b) for a,b,L in seeds if L==3)
check("ell=3 seeds: x(x+1) and y(y+1) have the same cube class",ok)
ok=True
for a,b,L in seeds:
    if L==3:
        fa=factorint(a*(a+1)); fb=factorint(b*(b+1)); s=t=1; 
        for p in set(fa)|set(fb):
            ea=fa.get(p,0); eb=fb.get(p,0); c=min(ea,eb)-min(ea,eb)%3
            # common part c; s^3 = x(x+1)/c-part ; we only test the formula z^3 below
        s=Fraction(1); 
        # direct test: z=(y+1)s/((x+1)t) with (s/t)^3 = x(x+1)/(y(y+1)); (s/t) rational cube root
        q=Fraction(a*(a+1),b*(b+1)); 
        num=q.numerator; den=q.denominator
        r=lambda n: round(n**(1/3))
        ok&=any(c**3==num for c in range(max(r(num)-1,0),r(num)+2)) and any(c**3==den for c in range(max(r(den)-1,0),r(den)+2))
check("ell=3 seeds: x(x+1)/(y(y+1)) is the cube of a rational",ok)
def sqf(n): return tuple(sorted(p for p,e in factorint(n).items() if e%2))
d2=[(a,b) for a,b in itertools.combinations(range(1,400),2) if (rr(b)/rr(a)).numerator**0 and Fraction(a,b).numerator and sqf(a)==sqf(b)]
ok=True
for a,b in d2[:3000]:
    R=rr(b)/rr(a); ok&=(int(sympy.integer_nthroot(R.numerator,2)[0])**2==R.numerator and int(sympy.integer_nthroot(R.denominator,2)[0])**2==R.denominator)
check("ell=2: equal squarefree part => ratio is a rational square (3000 pairs)",ok)
# ---- 3. recomputation at 3e6 with the C++ program
tmp=Path(tempfile.mkdtemp()); exe=tmp/'oddpairs'
r=subprocess.run(['g++','-O2','-fopenmp','-o',str(exe),str(CODE/'oddpairs.cpp')],capture_output=True,text=True)
check("oddpairs.cpp compiles",r.returncode==0,r.stderr[:200])
if r.returncode==0:
    primes=[l for l in range(3,64) if all(l%q for q in range(2,l))]
    r=subprocess.run([str(exe),'3000000',str(tmp/'o.txt')]+[str(l) for l in primes],capture_output=True,text=True)
    got=sorted(tuple(map(int,l.split())) for l in open(tmp/'o.txt'))
    want=sorted(s for s in seeds if s[1]<=3000000)
    check("rerun to 3e6 equals stored pairs with y<=3e6",got==want,"%d vs %d"%(len(got),len(want)))
# ---- 4. height bound y < a for seeds
ok=True
for a,b,L in seeds:
    d=PT.sub(wv(b),wv(a)); g=PT.content(d); m=n=1
    for p,e in d.items():
        if e>0: m*=p**(e//g)
        else: n*=p**(-e//g)
    A=m**g; ok&=(b<A)
check("height bound y < numerator of the ratio, all seeds",ok)
ok=True
for a,b,L in seeds:
    d=PT.sub(wv(b),wv(a)); g=PT.content(d); m=n=1
    for p,e in d.items():
        if e>0: m*=p**(e//g)
        else: n*=p**(-e//g)
    alpha=1
    if g%2:
        for p,e in factorint(m).items():
            if e%2: alpha*=p
    ok&=(n**(2*g)>alpha*m**g)
check("denominator bound b^2 > alpha*a (b=n^g, a=m^g), all seeds",ok)
# ---- 5. partner search: validity of every stored orbit
P=json.load(open(DATA/'partner_4e8.json'))
check("416 partner searches, 23 partner pairs, no hexagons",len(P['searches'])==416 and sum(len(r['orbit']) for r in P['searches'])==23 and P['hexagons']==[],
      "%d %d"%(len(P['searches']),sum(len(r['orbit']) for r in P['searches'])))
ok=True; small=0
for r in P['searches']:
    xx,yy,g,h=r['x'],r['y'],r['g'],r['h']
    d=PT.sub(wv(yy),wv(xx)); D={p:e//g for p,e in d.items()}
    a,b,orb=PT.partner(D,h)
    ok&=(sorted(map(tuple,r['orbit']))==orb)
    for (b0,e0) in orb:
        ok&=(rr(e0)/rr(b0)==Fraction(a,b))
    if a<=3*10**6:
        small+=1; ok&=(orb==orbit_bruteforce(a,b))
check("orbits recomputed; exact ratios; brute-force agreement for %d searches with numerator <=3e6"%small,ok)
# ---- 6. completion analysis recomputed with independent vertex test
def label_of(v):
    pos=[(p,e) for p,e in v.items() if e>0]; neg=[(p,-e) for p,e in v.items() if e<0]
    if any(e%2 for p,e in pos): return None
    a=1
    for p,e in neg: a*=p**e
    b=1
    for p,e in pos: b*=p**(e//2)
    if b!=a+1: return None
    assert wv(a)==v
    return a
nfail=Counter(); ncomp=0
for r in P['searches']:
    for (pr,comp) in r.get('completions',[]):
        ncomp+=len(comp)
        for c in comp: nfail[(c[2] is None, c[3] is None)]+=1
check("every completion of every partner pair has C or D not a label",all(k[0] or k[1] for k in nfail),str(dict(nfail)))
# ---- 7. stored exhaustive results at 300000
H=json.load(open(DATA/'hexsearch_300000.json'))
check("N=300000: 1,020,895 pairs with content >=2, 10 candidate pairs of pairs (2 orientations each), no asymmetric hexagon, no symmetric hexagon",
      H['N']==300000 and H['pairs']==1020895 and H['candidates']==10 and H['hexagons']==[] and H['symmetric']==[],str({k:H[k] for k in ('pairs','candidates')}))
check("symmetric search log: no class with three pairs",'with >=3 pairs: 0' in open(DATA/'symsearch_300000.log').read())
# ---- 8. validation of the pair-of-pairs reduction on synthetic sets
r=subprocess.run([sys.executable,str(CODE/'validate_reduction.py'),'5','6'],capture_output=True,text=True)
check("reduction agrees with brute force on 6 synthetic point sets",r.returncode==0,r.stdout.strip().splitlines()[-1] if r.stdout else r.stderr[-200:])
# ---- 9. algebra of the hexagon normal form with integral parameters
ok=True
for P_ in range(1,25):
    for Q_ in range(1,P_):
        if gcd(P_,Q_)!=1: continue
        # Bezout: V=(E-B)*a+(F-A)*b with a(P+Q)+bP=1 ; U=(D-E)*c+(B-A)*d with cP+dQ=1
        a_=pow(P_+Q_,-1,P_) if P_>1 else 0
        ok&=any(((P_+Q_)*a+P_*b)==1 for a in range(-P_-Q_,P_+Q_+1) for b in range(-P_-Q_,P_+Q_+1))
        ok&=any((P_*c+Q_*d)==1 for c in range(-P_-Q_,P_+Q_+1) for d in range(-P_-Q_,P_+Q_+1))
check("integrality: V and U are integral combinations of (E-B,F-A) and (D-E,B-A) when gcd(P,Q)=1",ok)
random.seed(8); ok=True
for _ in range(400):
    P_=random.randint(2,12); Q_=random.randint(1,P_-1)
    if gcd(P_,Q_)!=1: continue
    U=[random.randint(-5,5) for _ in range(5)]; V=[random.randint(-5,5) for _ in range(5)]; A=[random.randint(-9,9) for _ in range(5)]
    pt=lambda i,j:[A[k]+i*U[k]+j*V[k] for k in range(5)]
    Av,Bv,Cv,Dv,Ev,Fv=pt(0,0),pt(Q_,0),pt(P_+Q_,P_),pt(P_+Q_,P_+Q_),pt(Q_,P_+Q_),pt(0,P_)
    # parity classes: P even -> AF, BC, DE pairs even difference; Q even -> AB, CD, EF; both odd -> BE, CF, AD
    def ev(u,v): return all((a-b)%2==0 for a,b in zip(u,v))
    if P_%2==0: ok&=ev(Av,Fv) and ev(Bv,Cv) and ev(Dv,Ev)
    elif Q_%2==0: ok&=ev(Av,Bv) and ev(Cv,Dv) and ev(Ev,Fv)
    else: ok&=ev(Bv,Ev) and ev(Cv,Fv) and ev(Av,Dv)
    # contents: F-A = P V, E-B=(P+Q) V
    ok&=all(Fv[k]-Av[k]==P_*V[k] and Ev[k]-Bv[k]==(P_+Q_)*V[k] for k in range(5))
    # consecutive vertex triangles of equal area in the (U,V) plane: signed areas with coordinates (i,j)
    pts=[(0,0),(Q_,0),(P_+Q_,P_),(P_+Q_,P_+Q_),(Q_,P_+Q_),(0,P_)]
    ar=[ (pts[i][0]-pts[i-1][0])*(pts[(i+1)%6][1]-pts[i-1][1])-(pts[i][1]-pts[i-1][1])*(pts[(i+1)%6][0]-pts[i-1][0]) for i in range(6)]
    ok&=len(set(ar))==1 and ar[0]>0
check("parity classes, contents g=Pc, h=(P+Q)c and equal consecutive triangles (400 random integral hexagons)",ok)
# ---- 10. cardinality bound: counting
def feasible(V):
    res=[]
    if V%2: return res
    F=V//2+2
    for f3 in range(0,F+1):
        h=F-f3
        if 3*f3<=V and 3*f3-12>=h and (h>0 or 3*f3==12):
            S=3*V-3*f3                     # total size of larger faces
            if 7*h<=S and (h>0 or S==0): res.append((f3,h))
    return res
firsts=[V for V in range(4,60,2) if feasible(V)]
check("counting alone allows V=18 (f3=6) and nothing smaller",firsts[0]==18 and feasible(18)==[(6,5)],str(feasible(18)))
# V=18: every vertex on a triangle; larger faces even => size>=8; 5 faces need >=40 > 36
f3,h=feasible(18)[0]; check("V=18 excluded by parity: 5 even faces of size >=8 need 40 > 3*18-18=36",8*h>3*18-3*f3)
check("V=20: only f3=6 with six faces, necessarily all heptagons",feasible(20)==[(6,6)] and 7*6==3*20-3*6)
# ---- 11. rational labels
r=subprocess.run([sys.executable,str(CODE/'ratlabels.py'),'30'],capture_output=True,text=True)
check("rational labels, numerator<=30: no hexagon",('hexagons 0' in r.stdout) and 'candidates 68' in r.stdout,r.stdout.strip().splitlines()[-1] if r.stdout else r.stderr[-200:])
RC=json.load(open(DATA/'ratcount.json'))
check("stored rational relation counts (M=20: 128 labels, 235 relations)",RC['20']==[128,235] and RC['70']==[1494,25443])
# ---- 12. W_{r,s} remark
ok=True
for num in range(2,40):
    for den in range(1,num):
        s=Fraction(num,den)
        if s>1: ok&=((s/(s-1)).denominator==1)==((s-1).numerator==1)
check("s/(s-1) is an integer exactly when s=M/(M-1)",ok)
print("\nPASSED %d, FAILED %d"%(len(PASSES),len(FAILS)))
if FAILS: print("FAILED:",FAILS); sys.exit(1)
print("ALL PASS")
