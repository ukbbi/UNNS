from pathlib import Path
from collections import Counter
from math import gcd
from fractions import Fraction as F
from uns_labels import PRIMES,storm_labels,displacement
from mics2_core import rank
import json
P=Path(__file__).resolve().parent
L=storm_labels(PRIMES);print('labels',len(L),'max',max(L),flush=True)
R=[(x,(x+1)**2) for x in L]; D={}; repeated={}
for i,(a,aa) in enumerate(R):
    for j in range(i+1,len(R)):
        b,bb=R[j];p=a*bb;q=b*aa;g=gcd(p,q);K=(p//g,q//g)
        if K in D:
            if K not in repeated:repeated[K]=[D[K]]
            repeated[K].append((a,b))
        else:D[K]=(a,b)
    if i%200==0:print(i,len(D),len(repeated),flush=True)
triples=[dict(ratio=str(F(*q)),pairs=p) for q,p in repeated.items() if len(p)>=3]
allrep=[dict(ratio=str(F(*q)),pairs=p) for q,p in sorted(repeated.items())]
print('repeated',len(repeated),'triple',len(triples),flush=True)
(P/'ratio_pool47.json').write_text(json.dumps(dict(primes=PRIMES,bound=10**13,labels=len(L),max_label=max(L),pairs=len(L)*(len(L)-1)//2,multiplicity_counts=dict(Counter(map(len,repeated.values()))),repeated=allrep,triples=triples),indent=1)+'\n')
(P/'labels47.json').write_text(json.dumps(L)+'\n')
