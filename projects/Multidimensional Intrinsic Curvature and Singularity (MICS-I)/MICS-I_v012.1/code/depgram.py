"""MICS-I version 012: integer production of the basis-plus-one-direction family and exact certificates of minimum starting states.
Letters L_0..L_r (affinely independent labels).  Word = r binary slots (L_0 or L_i), then a binary block of length sum|d_i|:
option 0 puts |d_i| copies of L_i for each d_i<0, option 1 puts d_i copies of L_i for each d_i>0, both padded with L_0."""
import sys,itertools; sys.path.insert(0,'.')
from collections import Counter
from fractions import Fraction as F
import grammar as G, explore3 as E
def letters(r): return G.independent_labels(r)
def dep_words(d,L=None):
    r=len(d); L=L or letters(r); L0=L[0]; words=[]
    tot=sum(abs(x) for x in d)
    for slots in itertools.product((0,1),repeat=r):
        head=[L[i+1] if slots[i] else L0 for i in range(r)]
        for opt in (0,1):
            blk=[]
            for i in range(r):
                if (d[i]<0 and opt==0): blk+= [L[i+1]]*(-d[i])
                if (d[i]>0 and opt==1): blk+= [L[i+1]]*d[i]
            blk+=[L0]*(tot-len(blk)); words.append(tuple(head+blk))
    return words
def counts(words,L,d):
    r=len(d); C=Counter()
    shift=[max(0,-x) for x in d]
    for wd in words: C[tuple(wd.count(L[i+1])-shift[i] for i in range(r))]+=1
    return {k:F(v) for k,v in C.items()}
def production_ok(d,L=None):
    r=len(d); L=L or letters(r); ws=dep_words(d,L)
    A=E.basis_plus(d)
    return counts(ws,L,d)=={k:F(v) for k,v in A.items()}, G.affinely_independent(L), all(len(w)==r+sum(abs(x) for x in d) for w in ws), len(ws)==2**(r+1)
def min_state_certificate(words,m):
    """N from the exponent formula, certified minimal: admissible, and every prime divisor lowered by one exponent breaks admissibility
    (the admissible states form {N: v_p(N)>=e_p for all p}, so this identifies the unique minimum)."""
    N,_=G.min_state_formula(words,m)
    ok=G.admissible_everywhere(N,words,m)
    for p in G.factor(N):
        ok = ok and (not G.admissible_everywhere(N//p,words,m))
    return N,ok
if __name__=="__main__":
    for d in ((1,1,1),(1,2,0),(1,1,2),(2,-1,3),(1,1,3,0)):
        L=letters(len(d)); print(d,L,production_ok(d,L), len(dep_words(d,L)[0]))
        ws=dep_words(d,L); print('  N_min(1)',min_state_certificate(ws,1))
