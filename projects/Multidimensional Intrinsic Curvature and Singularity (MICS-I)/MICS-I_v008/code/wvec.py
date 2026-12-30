from sympy import factorint
from math import gcd
def wv(n):
    d={}
    for p,e in factorint(n).items(): d[p]=d.get(p,0)-e
    for p,e in factorint(n+1).items(): d[p]=d.get(p,0)+2*e
    return {p:e for p,e in d.items() if e}
def diff(x,y):
    a=wv(x); b=wv(y); d={}
    for p in set(a)|set(b):
        t=b.get(p,0)-a.get(p,0)
        if t: d[p]=t
    return d
def content(d):
    g=0
    for e in d.values(): g=gcd(g,abs(e))
    return g
