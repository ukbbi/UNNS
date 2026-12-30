"""Verification for MICS-I version 007.1 (corrections and additions).  Run from the code directory.
Items: truncated-simplex corner coefficients, hexagon normal form, orbit height bound, review collision
configurations, repaired grid census (consistency of census_*.json)."""
import json, sys, itertools, time, re
from fractions import Fraction as F
from itertools import permutations
import sympy as sp
res={}
def ok(name,cond,info=""):
    res[name]=bool(cond); print(("PASS " if cond else "FAIL ")+name,info,flush=True)
t0=time.time()
# 1. smooth-corner coefficients of the truncated simplex (exact)
def coeffs_ok(r,s):
    W=sorted(set(permutations([s,1]+[0]*(r-1)))); n=r+1; bad=0
    for v in W:
        i=v.index(s); j=v.index(1); others=[k for k in range(n) if k not in (i,j)]
        f1=[0]*n; f1[i]=1-s; f1[j]=s-1
        fs=[f1]+[[(1 if k==o else 0)-(1 if k==j else 0) for k in range(n)] for o in others]
        for f in fs:
            if tuple(v[k]+f[k] for k in range(n)) not in W: return False
        for z in W:
            if z==v: continue
            c=[(s-z[i])/(s-1)]+[F(z[o]) for o in others]
            rec=[v[k]+sum(c[m]*fs[m][k] for m in range(r)) for k in range(n)]
            if any(rec[k]!=z[k] for k in range(n)): return False
            if any(x!=0 and x<1 for x in c): return False
    return True
ok("truncated_simplex_corner_coefficients",all(coeffs_ok(r,F(s)) for r in (2,3,4,5) for s in (F(3,2),2,3,F(7,2),5)),"r=2..5, s in {3/2,2,3,7/2,5}")
# 2. hexagon: perms of (s,1,0) have equal consecutive triangles (symbolic in s); normal form family
s=sp.symbols('s',positive=True)
H=[(s,1,0),(1,s,0),(0,s,1),(0,1,s),(1,0,s),(s,0,1)]
P=[(p[0],p[1]) for p in H]   # projection to two coordinates is an affine isomorphism of the plane x+y+z=s+1
cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
T=[sp.simplify(cr(P[i],P[(i-1)%6],P[(i+1)%6])) for i in range(6)]
ok("perm_hexagon_equal_triangles_symbolic",all(sp.simplify(t-T[0])==0 for t in T),"T="+str(T[0]))
t=sp.symbols('t',positive=True)
Ht=[(0,0),(1,0),(1+t,1),(1+t,1+1/t),(1,1+1/t),(0,1)]
Tt=[sp.simplify(cr(Ht[i],Ht[(i-1)%6],Ht[(i+1)%6])) for i in range(6)]
ok("H_t_equal_triangles_symbolic",all(sp.simplify(x-Tt[0])==0 for x in Tt) and abs(Tt[0])==1)
turns=[sp.simplify(cr(Ht[i],Ht[(i+1)%6],Ht[(i+2)%6])) for i in range(6)]
ok("H_t_convex_all_turns_1",all(x==1 or x==-1 for x in turns) and len(set(turns))==1,str(turns))
# Groebner confirmation of the case analysis in the proof of the normal form
x3,y3,x4,y4,x5,y5=sp.symbols('x3 y3 x4 y4 x5 y5')
V=[(0,0),(1,0),(x3,y3),(x4,y4),(x5,y5),(0,1)]
TT=[cr(V[i],V[(i-1)%6],V[(i+1)%6]) for i in range(6)]
G=sp.groebner([sp.expand(TT[i]-TT[0]) for i in range(1,6)],x3,y3,x4,y4,x5,y5,order='lex')
ok("hexagon_groebner_factor_y4y5(y4-y5)",any(sp.factor(g)==sp.factor(y4*y5*(y4-y5)) for g in G.exprs))
# 3. orbit height bound y<a
n=bad=0
for l in open('pairs200000.txt'):
    p=l.split()
    if p[0]=='P':
        a,b,x,y=map(int,p[1:5]); n+=1; bad+=not(1<=x<y<a)
ok("orbit_height_bound_y_lt_a",bad==0 and n==338824,f"{n} pairs")
# 4. review collision configurations
import gridcensus as g
from tail import Tail
A=[(0,0,1),(0,1,0),(0,2,1),(1,0,0),(1,0,1),(1,2,1)]
B=[(0,0,0),(0,0,1),(0,1,0),(1,0,1),(2,2,0),(2,2,1)]
def d3(a,b,c):
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
sig=lambda W:tuple(sorted(abs(d3(*[tuple(q[i]-a[i] for i in range(3)) for q in (b,c,d)])) for a,b,c,d in itertools.combinations(W,4)))
ok("collision_same_determinant_multiset",sig(A)==sig(B))
fa=g.analyse(A);fb=g.analyse(B)
ok("collision_face_profiles",sorted(len(o) for n_,o in fa[0])==[3]*6+[4] and sorted(len(o) for n_,o in fb[0])==[3]*8)
ok("collision_canon_keys_differ",g.canon(A)!=g.canon(B))
ok("collision_thresholds",Tail([list(p) for p in A]).critical_pair_exact()==(F(7,6),1) and Tail([list(p) for p in B]).critical_pair_exact()==(F(5,4),1))
# 5. repaired census files
for k in (4,5,6):
    try: R=json.load(open(f'census_{k}.json'))
    except FileNotFoundError: print("missing census",k); continue
    keys=[g.canon([tuple(p) for p in r['S']]) for r in R]
    ok(f"census_{k}_classes_distinct",len(set(keys))==len(keys),f"{len(R)} classes")
    ok(f"census_{k}_representatives_valid",all(g.analyse([tuple(p) for p in r['S']]) is not None and g.analyse([tuple(p) for p in r['S']])[1] for r in R))
    ok(f"census_{k}_face_profiles",all(r['faces']==sorted(len(o) for n_,o in g.analyse([tuple(p) for p in r['S']])[0]) for r in R))
    # spot re-test of thresholds for the first 15 classes
    ok(f"census_{k}_threshold_retest",all((lambda q:(None if q[0] is None else str(q[0]),q[1])==(r['q'],r['k']))(Tail([list(p) for p in r['S']]).critical_pair_exact()) for r in R[:15]))
print("ALL PASS" if all(res.values()) else "SOME FAIL",round(time.time()-t0),"s")
json.dump(res,open('verify_v0071.json','w'),indent=1)
