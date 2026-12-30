import sys; sys.path.insert(0,'.')
from divorbit import orbit, orbit_bruteforce, factor
from fractions import Fraction as F
from math import gcd
r=lambda n:F((n+1)**2,n)
pars=[(4,32,81,450),(4,27,176,825),(7,98,162,1792),(10,135,992,11253),(50,128,1849,4624)]
tot=[]
for P in pars:
    # parallelogram: r_a r_d = r_b r_c  (a<b<c<d); sides pairs: (a,b)&(c,d) and (a,c)&(b,d)
    a,b,c,d=P
    assert r(a)*r(d)==r(b)*r(c)
    for (u,v),(s,t) in (((a,b),(c,d)),((a,c),(b,d))):
        q1=r(v)/r(u); q2=r(t)/r(s)
        # parallelogram means a*d=... equal ratio either r_v/r_u = r_t/r_s  (when sums match) ; find correct pairing
    # find all 2-pair groupings with equal ratio
    pairs=[(x,y) for x in P for y in P if x<y]
    from collections import defaultdict
    g=defaultdict(list)
    for x,y in pairs: g[r(y)/r(x)].append((x,y))
    for q,L in g.items():
        if len(L)==2:
            A,B=q.numerator,q.denominator
            orb=orbit(A,B)
            tot.append((P,q,L,orb))
            print(P,f"{A}/{B}",L,"orbit",orb, "OK" if sorted(L)==orb else "MISMATCH")
print(len(tot),"ratios; all size 2:", all(len(o[3])==2 for o in tot))
q=F(4,3); print("4/3:",orbit(4,3), orbit_bruteforce(4,3))
