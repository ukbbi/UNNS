"""MICS-I v007 verification.  python3 verify_v007.py [--full]   (default about 1-2 minutes; --full adds the cuboctahedron test)"""
import sys, re, json, time, itertools
from fractions import Fraction as F
from math import gcd
sys.path.insert(0,'.')
from divorbit import orbit, orbit_bruteforce, factor
from quotient import spf_sieve, quotient_groups
out={}; t0=time.time()
r=lambda n:F((n+1)**2,n)
def ok(name,cond,info=""):
    out[name]={"pass":bool(cond),"info":info}; print(("PASS " if cond else "FAIL ")+name,info,flush=True)

# 1 parametrization (alpha,u,p,k) against brute force
def sqfree_split(a):
    n=a; al=1; u=1; d=2
    while d*d<=n:
        e=0
        while n%d==0: n//=d; e+=1
        al*=d**(e%2); u*=d**(e//2); d+=1
    if n>1: al*=n
    return al,u
def orbit_param(a,b):
    al,u=sqfree_split(a); res=[]
    # x = al p (u-p)/(b-al u p),  y = b x/(al p^2)
    for p in range(1,u):
        den=b-al*u*p
        if den<=0: break
        num=al*p*(u-p)
        if num%den: continue
        x=num//den
        if (b*x)%(al*p*p): continue
        y=b*x//(al*p*p)
        if y>x and b*(y+1)**2*x==a*(x+1)**2*y: res.append((x,y))
    return sorted(res)
bad=0;n=0;ne=0
for a in range(2,350):
    for b in range(1,a):
        if gcd(a,b)!=1: continue
        n+=1; A=orbit_bruteforce(a,b)
        if A: ne+=1
        if A!=orbit_param(a,b) or A!=orbit(a,b): bad+=1
        if sqfree_split(a)[1]==1 and A: bad+=1       # squarefree numerator => empty orbit
ok("orbit_parametrization_vs_bruteforce",bad==0,f"{n} reduced ratios a<350, {ne} nonempty, mismatches {bad}")

# 2 the ten v006 ratios and 4/3
pars=[(4,32,81,450),(4,27,176,825),(7,98,162,1792),(10,135,992,11253),(50,128,1849,4624)]
good=True
for P in pars:
    g={}
    for x in P:
        for y in P:
            if x<y: g.setdefault(r(y)/r(x),[]).append((x,y))
    tw=[(q,L) for q,L in g.items() if len(L)==2]
    good&=len(tw)==2
    for q,L in tw: good&=(orbit(q.numerator,q.denominator)==sorted(L)) and orbit_param(q.numerator,q.denominator)==sorted(L)
ok("ten_parallelogram_ratios_exactly_two_pairs",good)
ok("ratio_4_3_single_pair",orbit(4,3)==[(1,3)]==orbit_param(4,3))

# 3 the 26 size-2 orbits of the scan: exact re-verification with the independent divisor algorithm
rows=[]
for line in open("scan2e7.txt"):
    m=re.match(r"ORB (\d+)/(\d+) size 2: \((\d+),(\d+)\) \((\d+),(\d+)\)",line)
    if m: rows.append(tuple(map(int,m.groups())))
good=len(rows)==26
for a,b,x1,y1,x2,y2 in rows:
    good&=orbit(a,b)==sorted([(x1,y1),(x2,y2)]) and r(y1)/r(x1)==F(a,b)==r(y2)/r(x2)
tail=open("scan2e7.txt").read()
good&=("nonempty_ratios=35038790" in tail) and ("size 1 : 35038764" in tail) and ("size 2 : 26" in tail)
ok("scan_2e7_size2_orbits_reverified",good,"26 orbits; histogram 35038764 + 26, none of size >= 3")

# 4 the nineteen parallelograms; rank two
pl=json.load(open("parallelograms_scan.json")); good=len(pl)==19
for p in pl:
    a,b,c,d=p["labels"]; good&=(r(a)*r(d)==r(b)*r(c)) and p["rank"]==2 and len({a,b,c,d})==4
ok("nineteen_parallelograms",good)

# 5 census cross-check (hash census in C was run separately); small exact brute-force control at N=2000
t=time.time(); seen={}; sol=[]
N=2000
for x in range(1,N+1):
    rx=F((x+1)**2,x)
    for y in range(x,N+1):
        q=rx*F((y+1)**2,y); seen.setdefault(q,[]).append((x,y))
sol=[v for v in seen.values() if len(v)>1]
ok("census_control_N2000",sorted(sol)==sorted([[(4,450),(32,81)],[(4,825),(27,176)],[(7,1792),(98,162)]]) or sorted(map(tuple,sol))==sorted(map(tuple,[[(4,450),(32,81)],[(4,825),(27,176)],[(7,1792),(98,162)]])),f"{len(sol)} coincidences, {time.time()-t:.0f}s")
c15=open("parcensus15000.txt").read(); c30=open("parcensus30000.txt").read()
ok("census_logs",("products=112507500" in c15 and "exact_equal=5" in c15 and "products=450015000" in c30 and "exact_equal=8" in c30))

# 6 quotient control (N=3000, base 7,98,162,1792) and stored logs
spf=spf_sieve(3001); plane,groups=quotient_groups((7,98,162,1792),3000,spf)
sizes=sorted(len(v) for v in groups.values())
ok("quotient_control_N3000",plane==[7,98,162,1792] and sizes.count(2)==1 and sizes[-1]==2 and any(v==[3,32] for v in groups.values()))
q30=open("quotient30000.txt").read()
ok("quotient_log_30000",q30.count("plane labels")==8 and q30.count("group>=2")==1 and "[3, 32]" in q30)

# 7 exact tail computations
from tail import Tail
def crit(W,**k): return Tail([list(p) for p in W],**k).critical_pair_exact()
t=time.time()
tt=[p[:3] for p in sorted(set(itertools.permutations((3,1,0,0))))]
ok("truncated_tetrahedron_bounded_unit_weights",crit(tt)==(None,0),f"{time.time()-t:.0f}s")
ok("truncated_tetrahedron_bounded_weights_1_to_12",crit(tt,kappa=[1,3,1,1,1,4,3,5,3,2,1,4])==(None,0))
hexs=[[(0,0),(1,0),(2,1),(2,2),(1,2),(0,1)],[(0,0),(2,0),(3,1),(3,3),(2,3),(0,1)],[(0,1),(1,0),(4,2),(6,5),(5,6),(2,4)]]
ok("equal_area_hexagons_bounded",all(crit(h)==(None,0) for h in hexs))
prism=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1),(0,1,1)]; sqp=[(0,0,0),(1,0,0),(0,1,0),(1,1,0),(0,0,1)]
ok("prism_bounded_square_pyramid_singular",crit(prism)==(None,0) and crit(sqp)==(F(3,2),1))
hp=[(1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1)]
ok("hexagonal_prism_bounded",crit([(a,b,c) for a,b in hp for c in (0,1)])==(None,0))

# exceptional six-label flat and its pyramids (exact critical pair at unit weights)
from quotient import wvec
from mics2_core import rank
def labelpts(L):
    sp=spf_sieve(2000); ws=[wvec(n,sp) for n in L]; P=sorted({p for w in ws for p in w}); W=[[w.get(p,0) for p in P] for w in ws]
    rk=rank([[1]+w for w in W])-1; cols=[]
    for c in range(len(P)):
        if rank([[1]+[w[j] for j in cols+[c]] for w in W])-1>len(cols): cols.append(c)
        if len(cols)==rk: break
    return [[w[j] for j in cols] for w in W]
ok("exceptional_flat_q_5_4", crit(labelpts([3,7,32,98,162,1792]))==(F(5,4),1) and crit(labelpts([7,98,162,1792,3]))==(F(3,2),1) and crit(labelpts([7,98,162,1792,32]))==(F(3,2),1))
if "--full" in sys.argv:
    def ps(v):
        s=set()
        for p in set(itertools.permutations(v)):
            for sg in itertools.product((1,-1),repeat=3): s.add(tuple(a*b for a,b in zip(p,sg)))
        return sorted(s)
    ok("cuboctahedron_singular_3_2",crit(ps((1,1,0)))==(F(3,2),1))
    ok("rhombic_dodecahedron_singular_3_2",crit(sorted(set(ps((1,1,1))+ps((2,0,0)))))==(F(3,2),1))
# 8 grid census stored results
for k,bd in ((4,12),(5,0),(6,6)):
    R=json.load(open(f"poly_{k}_0.json")); ok(f"grid_census_k{k}",sum(1 for t in R if t["q"] is None)==bd,f"{len(R)} classes, {bd} bounded")
json.dump(out,open("verify_v007.json","w"),indent=1)
print("ALL PASS" if all(v["pass"] for v in out.values()) else "FAILURES", f"{time.time()-t0:.0f}s")
sys.exit(0 if all(v["pass"] for v in out.values()) else 1)
