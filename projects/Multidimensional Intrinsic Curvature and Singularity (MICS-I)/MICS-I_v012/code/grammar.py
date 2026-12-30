"""MICS-I version 010: the nesting model.  A state is a positive integer N; the elementary step with label n is admissible at N iff n | N,
and then N -> N (n+1)^2/n = N r_n.  The exponent vector of the step is w_n=(2 v_p(n+1)-v_p(n))_p.  A block grammar is a finite set of words
(sequences of labels) of one length B; a history of m blocks is a concatenation of m words.  The endpoint configuration of a grammar is the set of
sums of exponent vectors of its words."""
import itertools, math
from fractions import Fraction as Fr
def vp(n,p):
    k=0
    while n%p==0: n//=p; k+=1
    return k
def factor(n):
    f={}; p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def primes_of(labels):
    ps=set()
    for n in labels: ps|=set(factor(n))|set(factor(n+1))
    return sorted(ps-{1})
def wvec(n,primes): return tuple(2*vp(n+1,p)-vp(n,p) for p in primes)
def rank_affine(vs):
    import sympy as sp
    if len(vs)<2: return 0
    M=sp.Matrix([[a-b for a,b in zip(v,vs[0])] for v in vs[1:]]); return M.rank()
def endpoints(words,primes):
    return sorted({tuple(sum(c) for c in zip(*[wvec(n,primes) for n in wd])) for wd in words})
def affinely_independent(labels):
    ps=primes_of(labels); return rank_affine([wvec(n,ps) for n in labels])==len(labels)-1
def independent_labels(s,start=1,limit=400):
    """greedy list of s+1 labels with affinely independent exponent vectors"""
    L=[]
    for n in range(start,limit):
        if affinely_independent(L+[n]): L.append(n)
        if len(L)==s+1: return L
    raise ValueError
# ---- grammars
def product_words(S): return list(itertools.product(*S))
def multiset_words(counts):
    """counts: dict label->count; all distinct arrangements"""
    base=[n for n,c in counts.items() for _ in range(c)]
    return sorted(set(itertools.permutations(base)))
def apply_history(N,hist):
    for n in hist:
        if N%n: return None
        N=N*(n+1)**2//n
    return N
# ---- minimum starting state
def min_state_formula(words,m,primes=None):
    """exact: v_p(N_min)=max(0, A_p+(m-1) max(0,-mu_p)),  A_p = max over words and positions j of v_p(n_j)-sum_{s<j} w_p(x_s),
    mu_p = min over words of the block total of w_p."""
    labels={n for wd in words for n in wd}
    ps=primes or primes_of(labels)
    N=1; expo={}
    for pi,p in enumerate(ps):
        A=None; mu=None
        for wd in words:
            pref=0
            for n in wd:
                val=vp(n,p)-pref; A=val if A is None or val>A else A
                pref+=2*vp(n+1,p)-vp(n,p)
            mu=pref if mu is None or pref<mu else mu
        e=max(0,A+(m-1)*max(0,-mu)); expo[p]=e; N*=p**e
    return N,expo
def min_state_brute(words,m,limit=10**9):
    """smallest N such that every history of m blocks is admissible (search over multiples is replaced by exact per-history conditions)"""
    ps=primes_of({n for wd in words for n in wd}); need={p:0 for p in ps}
    for hist in itertools.product(words,repeat=m):
        h=[n for wd in hist for n in wd]; pref={p:0 for p in ps}
        for n in h:
            for p in ps:
                need[p]=max(need[p],vp(n,p)-pref[p]); pref[p]+=2*vp(n+1,p)-vp(n,p)
    N=1
    for p,e in need.items(): N*=p**e
    return N
def admissible_everywhere(N,words,m):
    return all(apply_history(N,[n for wd in hist for n in wd]) is not None for hist in itertools.product(words,repeat=m))
