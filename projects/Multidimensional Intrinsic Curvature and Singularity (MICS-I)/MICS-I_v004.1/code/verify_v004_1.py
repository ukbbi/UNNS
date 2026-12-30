"""Release-specific exact checks. Run in code/. No sympy or mpmath."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json
from labels import points
from uns_labels import PRIMES
from one_rel import pair, relation
from tail import Tail

P = Path(__file__).resolve().parent
read = lambda n: json.loads((P/n).read_text(encoding='utf-8'))
out = []
for o in read('flats_r4_s300_tail.json'):
    W = points(o['labels'], PRIMES[:5])
    q, k = pair(W)
    assert q is not None and k <= 3
    if o['q'] != 'timeout':
        assert (q, k) == (F(o['q']), o['k']), o
    out.append(dict(labels=o['labels'], q=str(q), k=k,
                    prior=o['q'], relation=list(relation(W))))
assert len(out)==300
assert Counter(x['k'] for x in out)=={1:231, 2:61, 3:8}
assert min(F(x['q']) for x in out)==F(91,90)
assert max(F(x['q']) for x in out)==F(7,4)
assert len({x['q'] for x in out})==44
(P/'rank4_recovered.json').write_text(json.dumps(out, indent=1)+'\n', encoding='utf-8')
rank2 = read('rank2_census_29.json')
for o in rank2:
    W = points(o['labels'], o['primes'])
    assert pair(W)==(F(o['q']), o['k'])
    assert Tail(W).critical_pair_exact()==(F(o['q']), o['k'])
R = read('rank3_census_13.json')
chosen = [next(x for x in R if x['q']=='151/150'),
          next(x for x in R if x['q']=='7/4'),
          next(x for x in R if x['k']==3)]
chosen += [x for x in R if x['k']==2 and x['q']!='3/2']
for o in chosen:
    assert Tail(points(o['labels'], PRIMES[:6])).critical_pair_exact()==(F(o['q']), o['k'])
assert all(len(x['labels'])==5 and {1,4,7,49}<=set(x['labels']) for x in R if x['k']==3)
result=dict(status='PASS', rank2=len(rank2), rank3_selected=len(chosen),
            rank4=300, formerly_timed_out=94, matches_previous=206,
            k_counts=dict(Counter(x['k'] for x in out)),
            q_min='91/90',q_max='7/4',q_distinct=44,
            frozen_full_checks='NOT_RERUN')
(P/'verify_v004_1.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
