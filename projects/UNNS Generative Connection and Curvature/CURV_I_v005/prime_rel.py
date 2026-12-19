import sys
from fractions import Fraction
from math import lcm
from functools import lru_cache
sys.setrecursionlimit(100000)
def factor(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def isprime(n): return n>1 and factor(n)=={n:1}
def vp(n,p):
    e=0
    while n%p==0: n//=p; e+=1
    return e
def addv(a,b,s=1):
    r=dict(a)
    for k,v in b.items():
        r[k]=r.get(k,0)+s*v
        if r[k]==0: del r[k]
    return r
@lru_cache(None)
def prime_expr(l):                     # tuple of (label,exp): prod r_label^exp == l
    if l==2: return ((1,-3),(2,1),(3,2))
    if l==3: return ((1,2),(3,-1))
    e=sq_expr(l+1)
    e=addv(e,{l:1},-1)
    return tuple(sorted(e.items()))
@lru_cache(None)
def sq_expr(n):                        # prod r^c == n^2
    e={}
    for q,k in factor(n).items(): e=addv(e,dict(prime_expr(q)),2*k)
    return tuple(sorted(e.items()))
def sq_expr_d(n): return dict(sq_expr(n))
def rel(p):
    if p==2: return {2:4,1:-1,8:-2} if False else None
    # r_{p-1} r_p^2 = (p+1)^4/(p-1)
    num=addv({},sq_expr_d(p+1),2)
    den={}
    for q,k in factor(p-1).items(): den=addv(den,dict(prime_expr(q)),k)
    target=addv(num,den,-1)            # product r^target == (p+1)^4/(p-1)
    e=addv({p-1:1,p:2},target,-1)      # r_{p-1} r_p^2 / target == 1
    return e
def prod_r(e):
    v=Fraction(1)
    for N,c in e.items(): v*=Fraction((N+1)**2,N)**c
    return v
def Lam(e,primes):
    return {q:sum(abs(c)*vp(N+1,q) for N,c in e.items())%2 for q in primes}
if __name__=="__main__":
    for p in [5,7,11,13,89,97,997]:
        e=rel(p); print(p,sum(abs(c) for c in e.values()),prod_r(e)==1, e.get(p-1), {q:v for q,v in Lam(e,[q for q in range(2,p+2) if isprime(q)]).items() if v})
