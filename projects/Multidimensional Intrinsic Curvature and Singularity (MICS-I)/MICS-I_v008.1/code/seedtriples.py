"""MICS-I version 008.1: triples of pairwise disjoint odd-power seeds (labels <= 4e8) whose displacement vectors satisfy the
long-edge matching relation  d_BC = d_AF + d_ED  (any assignment of the three seeds and any orientation), and the test of the
remaining normal-form conditions  B = A + Q U  for every admissible (P,Q).  Exact integer vectors; output is a log."""
import sys, itertools, json
from math import gcd
sys.path.insert(0,'.')
import partner as PT
seeds=[tuple(map(int,l.split())) for l in open('../data/oddpairs_4e8.txt')]
W={}
for x,y,L in seeds: W[x]=PT.wv(x); W[y]=PT.wv(y)
d={(x,y):PT.sub(W[y],W[x]) for x,y,L in seeds}
S=[(x,y) for x,y,L in seeds]
relation=[]; completing=[]
for tri in itertools.combinations(S,3):
    if len(set(sum(tri,())))<6: continue
    for perm in itertools.permutations(range(3)):
      for fl in itertools.product((0,1),repeat=3):
        seg=[tri[perm[i]][::-1] if fl[i] else tri[perm[i]] for i in range(3)]
        (a,f),(b,c),(e,dd)=seg            # AF = P V, BC = P(U+V), ED = P U   (oriented A->F, B->C, E->D)
        vAF=PT.sub(W[f],W[a]); vBC=PT.sub(W[c],W[b]); vED=PT.sub(W[dd],W[e])
        if PT.sub(vBC,PT.add(vAF,vED))!={}: continue
        g=PT.content(vBC)
        relation.append((tri,perm,fl)); 
        # P must divide the contents of all three vectors; try every P>=2 dividing gcd of the three contents, every Q<P coprime
        G=gcd(gcd(PT.content(vAF),PT.content(vED)),PT.content(vBC))
        for P_ in range(2,G+1):
            if G%P_: continue
            V={p:x//P_ for p,x in vAF.items()}; U={p:x//P_ for p,x in vED.items()}
            for Q_ in range(1,P_):
                if gcd(P_,Q_)!=1: continue
                B=PT.add(W[a],U,Q_)
                E=PT.add(PT.add(W[a],U,Q_),V,P_+Q_)
                if B==W[b] and E==W[e]: completing.append((tri,P_,Q_))
rel_tri={r[0] for r in relation}
print("triples of pairwise disjoint seeds satisfying the long-edge relation d_BC = d_AF + d_ED:",len(rel_tri))
for t in sorted(rel_tri): print("  ",t,"contents",[PT.content(d[s]) for s in t])
print("of these, assignments that also satisfy B = A + QU and E = A + QU + (P+Q)V for some admissible (P,Q):",len(completing))
