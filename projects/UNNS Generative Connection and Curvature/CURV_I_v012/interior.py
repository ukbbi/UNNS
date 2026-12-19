import math
from fractions import Fraction as F
from collections import defaultdict
Nm=1000
r=[None]+[F((N+1)**2,N) for N in range(1,Nm+1)]
pair=defaultdict(list)
for a in range(1,Nm+1):
    for b in range(a,Nm+1): pair[r[a]*r[b]].append((a,b))
hits=[]
for c in range(1,Nm+1):
    for d in range(1,Nm+1):
        if c==d: continue
        t=r[d]**3/r[c]
        for (a,b) in pair.get(t,()):
            if len({a,b,c,d})==4 and a<=b: hits.append((a,b,c,d))
print("r_a r_b r_c = r_d^3 distinct labels N<=%d:"%Nm,hits[:10],len(hits))
