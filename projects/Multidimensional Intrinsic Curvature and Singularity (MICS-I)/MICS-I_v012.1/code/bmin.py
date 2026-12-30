"""MICS-I version 010: the block-length functional of the affinely independent composition model.
For a finite point set P in Q^r of affine rank r, B(P) is the least B such that P is affinely equivalent to a subset of {c in Z^{s+1}, c>=0, sum c = B}
for some s, with the equivalence injective.  Exact reduction (Theorem 10.12):
   B(P) = min over affine functions f_1..f_r, integer valued on P, nonnegative on P, linearly independent modulo constants, of max_{p in P} sum_i f_i(p)
(the last letter is the slack B - sum f_i).  Search is exhaustive over integer-valued functions with vertex values in 0..Bmax."""
import itertools, sys
from fractions import Fraction as Fr
sys.path.insert(0,'.')
import simplereg as SR
def base_and_coords(P):
    P=[tuple(Fr(x) for x in p) for p in P]; r=len(P[0])
    for S in itertools.combinations(range(len(P)),r+1):
        M=[[Fr(1)]+list(P[i]) for i in S]
        if SR.det(M)!=0: break
    else: raise ValueError("rank")
    # barycentric coordinates of every point w.r.t. the base simplex
    Minv_cols=[]
    A=[[M[j][i] for j in range(r+1)] for i in range(r+1)]       # columns are the base points
    bc=[SR.solve(A,[Fr(1)]+list(p)) for p in P]
    return S,bc
def functions(P,Bmax):
    """all integer-valued nonconstant affine functions on P with min 0, max <= Bmax, as value tuples over P"""
    S,bc=base_and_coords(P); r=len(P[0]); out=set()
    for y in itertools.product(range(Bmax+1),repeat=r+1):
        vals=tuple(sum(c*yy for c,yy in zip(b,y)) for b in bc)
        if any(v.denominator!=1 for v in vals): continue
        v=tuple(int(x) for x in vals)
        if min(v)!=0 or max(v)==0 or max(v)>Bmax: continue
        out.add(v)
    return sorted(out)
def lin_indep_mod_const(F,P):
    import sympy as sp
    M=sp.Matrix([[a-b for a,b in zip(f,f[:1]*len(f))] for f in F]) if False else sp.Matrix([list(f) for f in F]+[[1]*len(F[0])])
    return M.rank()==len(F)+1
def Bmin(P,Bmax=8):
    r=len(P[0]); best=None
    for Bt in range(1,Bmax+1):
        fs=functions(P,Bt)
        for combo in itertools.combinations(fs,r):
            if max(sum(c) for c in zip(*combo))>Bt: continue
            if lin_indep_mod_const(list(combo),P): return Bt,combo
    return None,None

def feasible(P,target,fs=None):
    """exists r integer-valued nonnegative affine functions, independent modulo constants, with max_P sum <= target ?  (pruned depth-first search)"""
    import sympy as sp
    r=len(P[0]); fs=fs or functions(P,target)
    n=len(P)
    def rec(start,chosen,cur):
        if len(chosen)==r:
            return lin_indep_mod_const(chosen,P)
        for i in range(start,len(fs)):
            f=fs[i]; new=tuple(a+b for a,b in zip(cur,f))
            if max(new)>target: continue
            if rec(i,chosen+[f],new): return True
        return False
    return rec(0,[],tuple([0]*n))
def Bmin2(P,Bmax):
    for t in range(1,Bmax+1):
        if feasible(P,t): return t
    return None
