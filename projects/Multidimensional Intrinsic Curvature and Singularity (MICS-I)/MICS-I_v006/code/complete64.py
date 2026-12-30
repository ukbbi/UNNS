"""Complete 64-flat classification, support-only and same-sign directional certificates.
Raw search uses gcd first and tests affine independence only after a support match.
"""
from itertools import combinations,combinations_with_replacement
from fractions import Fraction as F
from math import gcd
from pathlib import Path
from collections import Counter
import json
from uns_labels import PRIMES,displacement
from labels import points
from uniform64 import determinant,Universal,solve
P=Path(__file__).resolve().parent

def raw(A,pr):
    W=points(A,pr);r=len(W[0]);m=len(W);D=[displacement(n,pr) for n in A];l=len(pr)
    S={tuple(2*sum(x) for x in zip(*(D[i] for i in J))) for J in combinations(range(m),r+2)}
    out=set();gmax=0;positive=0
    for B in combinations(range(m),r+1):
        sumB=tuple(map(sum,zip(*(D[i] for i in B))))
        valid=None
        for t in B:
            V=tuple((r+1)*x-y for x,y in zip(D[t],sumB));g=gcd(*V)
            if g<=1:continue
            # rank is checked exactly only for gcd-eligible bases.
            if valid is None:valid=bool(determinant([[1,*W[i]] for i in B]))
            if not valid:break
            positive+=1;gmax=max(gmax,g)
            prim=tuple(x//g for x in V);others=[i for i in B if i!=t];pp=list(combinations(others,2));base=tuple(2*(x-y) for x,y in zip(sumB,D[t]))
            off={tuple(a+b+c+d+e for a,b,c,d,e in zip(base,D[p[0]],D[p[1]],D[q[0]],D[q[1]])) for p,q in combinations_with_replacement(pp,2)}
            for h in range(1,g):
                v=tuple(h*x for x in prim)
                if any(tuple(x+y for x,y in zip(v,o)) in S for o in off):out.add(F(g,h))
    return W,sorted(out),positive,gmax

