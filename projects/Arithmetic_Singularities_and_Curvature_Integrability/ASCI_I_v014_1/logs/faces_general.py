import itertools, json, sys
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0,'.')
from faces import forms_parallelogram, enumerate_faces, vanishing_order
forms,names=forms_parallelogram()
V,faces=enumerate_faces(forms,6)
rng=np.random.default_rng(0)
xints=[(rng.dirichlet(np.ones(len(V)))@V) for _ in range(6)]
data=[]
for N,(d,idx) in faces.items():
    if len(N)==0: continue
    Vr=[[Fr(float(t)).limit_denominator(1000) for t in V[i]] for i in idx]
    x0=[sum(v[k] for v in Vr)/len(Vr) for k in range(6)]
    m=vanishing_order(x0,xints)
    cnt=[0,0,0]
    for j in N: cnt[int(names[j][1])-1]+=1
    data.append((tuple(cnt),6-d,m))
# criterion for exponents (al1,al2,al3): converge iff for every face  sum_k cnt_k*(al_k-1)+codim+m>0
def converges(al):
    worst=min(sum(c*(a-1) for c,a in zip(cnt,al))+codim+m for cnt,codim,m in data)
    return worst
# distinct constraints (reduce)
cons=sorted(set(data))
print(len(cons),"distinct face constraints")
import random
random.seed(1)
# test claim: converges iff sum(al)+min(al)>1/2
bad=0
for _ in range(20000):
    al=[random.uniform(0.01,1.2) for _ in range(3)]
    w=converges(al)>0
    pred=(sum(al)+min(al)>0.5)
    if w!=pred: bad+=1
print("mismatches with 'sum+min>1/2':",bad)
# list the binding constraints (extremal)
best=[]
for cnt,codim,m in cons:
    # constraint: sum cnt_k*al_k > sum cnt_k - codim - m
    best.append((sum(cnt)-codim-m,cnt))
# show those that are binding for some random alphas
binding=set()
for _ in range(20000):
    al=[random.uniform(0.01,0.5) for _ in range(3)]
    vals=[(sum(c*(a-1) for c,a in zip(cnt,al))+codim+m,(cnt,codim,m)) for cnt,codim,m in cons]
    binding.add(min(vals)[1])
print("binding constraints (cnt per coordinate, codim, m):")
for b in sorted(binding): print(b)
json.dump([list(map(list,[c,[codim],[m]])) for c,codim,m in cons],open('faces_general.json','w'))
