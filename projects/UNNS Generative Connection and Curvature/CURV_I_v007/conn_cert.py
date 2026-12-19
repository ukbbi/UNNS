import sys
from functools import lru_cache
sys.setrecursionlimit(100000)
def factor(n):
    f=[];p=2
    while p*p<=n:
        while n%p==0: f.append(p); n//=p
        p+=1
    if n>1: f.append(n)
    return f
def is_edge(a,b):
    """elementary edge between a and b (either orientation)"""
    u,v=(a,b) if a<b else (b,a)
    # v = u (N+1)^2 / N , N | u
    from math import gcd
    # N = u / g where g=gcd(u,v) ? v/g = (N+1)^2, u/g = N
    g=gcd(u,v)
    N=u//g; q=v//g
    return N>=1 and (N+1)**2==q and u%N==0
@lru_cache(None)
def connect(x):
    """walk x -> ... -> 1 as a tuple of states, consecutive states joined by an elementary edge in some direction"""
    if x==1: return (1,)
    if x==3: return (3,16,4,1)
    if x==2: return (2,)+connect(9)
    fs=factor(x)
    if len(fs)>1:
        a=fs[0]; b=x//a                # x=a*b ; walk of a to 1 scaled by b gives x -> b
        wa=connect(a)
        return tuple(s*b for s in wa)+connect(b)[1:]
    p=x                                 # prime >=5
    return (p,)+connect((p+1)**2)
if __name__=="__main__":
    bad=0;mx=0
    for x in range(1,3001):
        w=connect(x)
        assert w[0]==x and w[-1]==1
        for a,b in zip(w,w[1:]):
            if not is_edge(a,b): bad+=1
        mx=max(mx,len(w)-1)
    print("states<=3000 invalid steps",bad,"longest",mx)
    for p in (1229,1999):
        w=connect(p); print(p,len(w)-1,max(w),all(is_edge(a,b) for a,b in zip(w,w[1:])))
