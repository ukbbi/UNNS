"""MICS-I version 012.1: same count support, same letters, same block length, same minimum starting state, different natural weights.
Eight points W={(0,0),(0,1),(1,0),(2,0)} x {0,1} of version 002.1:7.2.  Letters 1,2,3,4.  The point (x,y,z) has letter counts (8-x-y-z, 4+x, y, z), block length 12.
A word is a sequence of letters; it is legal at source state 1 when every step n divides the current state (N -> N (n+1)^2/n).
The words of the point are all legal words with these counts whose first eight letters contain four 1's and four 2's (prefix), followed by the fixed suffix
(1^(4-x-y-z), 2^x, 3^y, 4^z); the natural weight of a point is the number of words taken."""
import itertools, sys
from collections import Counter
from fractions import Fraction as Fr
import grammar as G, compose as K
W=[(x,y,z) for (x,y) in [(0,0),(0,1),(1,0),(2,0)] for z in (0,1)]
UNIT=[1]*8; HEAVY=[3,7,11,2,13,5,17,19]
def suffix(pt):
    x,y,z=pt; c=(8-x-y-z,4+x,y,z); return (1,)*(c[0]-4)+(2,)*(c[1]-4)+(3,)*c[2]+(4,)*c[3]
def prefixes():
    out=[]
    for I in itertools.combinations(range(8),4):
        I=set(I); out.append(tuple(1 if i in I else 2 for i in range(8)))
    return out
def legal_prefixes():
    P=[p for p in prefixes() if G.apply_history(1,list(p)) is not None]; return P
def grammar(weights):
    LP=legal_prefixes(); words=[]
    for pt,k in zip(W,weights):
        sfx=suffix(pt); legal=[p+sfx for p in LP if G.apply_history(1,list(p+sfx)) is not None]
        assert len(legal)>=k,(pt,len(legal),k)
        words+=legal[:k]
    return words
def study():
    out={}
    for name,wts in (('unit',UNIT),('heavy',HEAVY)):
        ws=grammar(wts); c=Counter((w.count(2)-4,w.count(3),w.count(4)) for w in ws)
        N,_=G.min_state_formula(ws,1)
        cert=G.admissible_everywhere(N,ws,1) and all(not G.admissible_everywhere(N//p,ws,1) for p in G.factor(N)) if N>1 else G.admissible_everywhere(1,ws,1)
        q,_=K.q_star({tuple(k):Fr(v) for k,v in c.items()})
        out[name]=dict(words=len(ws),distinct=len(set(ws))==len(ws),length12=all(len(w)==12 for w in ws),counts=dict(c)==dict(zip(W,wts)),
                       N_min=N,certified=cert,q=q,letters=sorted({n for w in ws for n in w}))
    out['legal_prefixes']=len(legal_prefixes()); out['all_prefixes']=len(prefixes())
    out['max_needed_legal']={pt:len([p for p in legal_prefixes() if G.apply_history(1,list(p+suffix(pt))) is not None]) for pt in W}
    out['letters_independent']=G.affinely_independent([1,2,3,4])
    # a different grammar on the same count set whose minimum starting state differs: reverse each word
    ws=[tuple(reversed(w)) for w in grammar(UNIT)]; out['reversed_N_min']=G.min_state_formula(ws,1)[0]
    ws=[(2,)+w[:-1] for w in grammar(UNIT)]; out['shifted_unit_N_min']=G.min_state_formula(ws,1)[0]
    return out
if __name__=="__main__":
    r=study()
    for k,v in r.items(): print(k,v)
