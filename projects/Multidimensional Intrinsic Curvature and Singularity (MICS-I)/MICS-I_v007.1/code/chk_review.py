import sys
from fractions import Fraction as F
from itertools import permutations, combinations
from math import isqrt
from tail import Tail
from mics2_core import Config

# 1. truncated simplex: smooth-corner coefficients (exact), several r and s
def coeffs_ok(r,s):
    W=sorted(set(permutations([s,1]+[0]*(r-1))))
    n=r+1
    bad=0
    for v in W:
        # basis at v: need a vertex v with pattern; use general: positions of s,1
        i=v.index(s); j=v.index(1)   # coordinate of s and of 1
        others=[k for k in range(n) if k not in (i,j)]
        f1=[0]*n; f1[i]=1-s; f1[j]=s-1
        fs=[f1]+[[ (1 if k==o else 0)-(1 if k==j else 0) for k in range(n)] for o in others]
        for z in W:
            if z==v: continue
            # coordinates: c1=(s-z_i)/(s-1); c_o = z_o
            c=[(s-z[i])/(s-1)]+[F(z[o]) for o in others]
            rec=[v[k]+sum(c[m]*fs[m][k] for m in range(r)) for k in range(n)]
            assert all(rec[k]==z[k] for k in range(n)),(v,z)
            if any(x!=0 and x<1 for x in c): bad+=1
        # f_k + v must be points
        for f in fs:
            assert tuple(v[k]+f[k] for k in range(n)) in W
    return bad
for r in (2,3,4,5):
    for s in (F(3,2),F(2),F(3),F(7,2),F(5)):
        assert coeffs_ok(r,s)==0
print("smooth-corner coefficients all >=1 : r=2..5, s in {3/2,2,3,7/2,5}")

# 2. hexagon perms of (s,1,0): central symmetry iff s=2 ; equal consecutive areas
def hexpts(s):
    P=sorted(set(permutations([s,1,0])))
    return P
for s in (F(2),F(3),F(3,2)):
    P=hexpts(s); c=tuple(sum(p[k] for p in P)/6 for k in range(3))
    sym=all(tuple(2*c[k]-p[k] for k in range(3)) in P for p in P)
    print("s",s,"centrally symmetric:",sym)
# 3. exact critical pair for truncated simplices (3 coordinates, r=3) at several s
def proj(W): return [list(p[:3]) for p in W]
for s in (2,3):
    W=proj(sorted(set(permutations([s,1,0,0]))))
    print("r=3 s",s,"critical pair",Tail(W).critical_pair_exact())
for s in (F(3,2),):
    W=proj(sorted(set(permutations([s,1,0,0]))))
    print("r=3 s",s,"critical pair",Tail(W).critical_pair_exact())
# 4. orbit labels below numerator: y<a
def orbit_pairs_bruteforce(a,b):
    out=[]
    # solve (x+1)^2(y)... r_y/r_x=a/b with x<y<=bound:  use orbit from divorbit
    return out
from divorbit import orbit
cnt=0;maxratio=0
for a in range(2,1500):
    for b in range(1,a):
        from math import gcd
        if gcd(a,b)!=1: continue
        for (x,y) in orbit(a,b):
            cnt+=1; assert 1<=x<y<a,(a,b,x,y)
            maxratio=max(maxratio,F(y,a))
print("pairs checked",cnt,"y<a always; max y/a =",float(maxratio))
