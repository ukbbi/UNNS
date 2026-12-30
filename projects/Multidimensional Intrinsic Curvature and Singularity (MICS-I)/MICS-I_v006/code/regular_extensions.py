"""Rank-three extensions of all five certified planar parallelograms, labels <=15000.
A rank-three flat containing a fixed plane corresponds to a line in its quotient.
Sparse prime valuations and exact integer elimination produce primitive line keys.
"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,lcm
from pathlib import Path
import json
from labels import points
from mics2_core import Config,rank,det,inverse
from ratio_orbits import R
P=Path(__file__).resolve().parent
BASES=[(4,32,81,450),(4,27,176,825),(7,98,162,1792),(10,135,992,11253),(50,128,1849,4624)]
def spf(N):
    s=list(range(N+1))
    for p in range(2,int(N**.5)+1):
        if s[p]==p:
            for x in range(p*p,N+1,p):
                if s[x]==x:s[x]=p
    return s

def factor(n,S):
    d={}
    while n>1:
        p=S[n];d[p]=d.get(p,0)+1;n//=p
    return d

def wlabel(n,S):return {**{p:-e for p,e in factor(n,S).items()},**{p:2*e for p,e in factor(n+1,S).items()}}

def lin(A,a,B,b):
    return {p:x for p in A.keys()|B.keys() if (x:=a*A.get(p,0)+b*B.get(p,0))}

def quotient_key(w,o,e,f,p,q):
    d=lin(w,1,o,-1)
    # eliminate pivot p and q sequentially up to an integer scalar
    d=lin(d,e[p],e,-d.get(p,0));d=lin(d,f[q],f,-d.get(q,0))
    if not d:return ()
    g=gcd(*d.values());first=d[min(d)]
    return tuple((p,x//(g if first>0 else -g)) for p,x in sorted(d.items()))

def groups(base,W):
    o=W[base[0]];e=lin(W[base[1]],1,o,-1);f0=lin(W[base[2]],1,o,-1)
    p=min(e);f=lin(f0,e[p],e,-f0.get(p,0));q=min(f)
    D=defaultdict(list)
    for n,w in W.items():D[quotient_key(w,o,e,f,p,q)].append(n)
    inside=D.pop((),[]);return inside,D

def witness(A,pr,W=None):
    W=points(A,pr) if W is None else W;c=Config(W);r=len(W[0]);assert r==3
    for u in sorted((u for u in product(range(-2,3),repeat=r) if any(u)),key=lambda u:(sum(abs(x) for x in u),u)):
        rho=c.rho(u)
        if rho is not None and rho>0:return dict(u=list(u),rho=str(rho),V=str(c.V(u)),q_upper=str(c.V(u)/rho))
    for u in c.rays():
        rho=c.rho(u)
        if rho is not None and rho>0:return dict(u=list(map(str,u)),rho=str(rho),V=str(c.V(u)),q_upper=str(c.V(u)/rho))
    return None

def main(N=15000):
    S=spf(N+1);W={n:wlabel(n,S) for n in range(1,N+1)};report=[]
    for base in BASES:
        inside,D=groups(base,W);multi=[x for x in D.values() if len(x)>=2];print('base',base,'plane',inside,'groups',len(D),'multi',len(multi),flush=True)
        assert set(base)<=set(inside)
        # All nonpyramidal extensions containing the specified base require >=2 points outside plane.
        # Enumerate all with >=2 outside, every optional inside label; maximal group may contain several.
        result=[];seen=set()
        for G in sorted(multi,key=lambda a:(len(a),a)):
            for k in range(2,len(G)+1):
                for U in combinations(G,k):
                    extra=sorted(set(inside)-set(base));
                    for t in range(len(extra)+1):
                        for X in combinations(extra,t):
                            A=tuple(sorted((*base,*X,*U)))
                            if A in seen:continue
                            seen.add(A);pr=sorted(set().union(*(W[n].keys() for n in A)))
                            pts=points(A,pr);assert len(pts[0])==3
                            w=witness(A,pr,pts)
                            result.append(dict(labels=A,primes=pr,witness=w))
        report.append(dict(base=base,plane_labels=inside,quotient_lines=len(D),multi_lines=len(multi),outside_groups=multi,checked=len(result),singular=sum(x['witness'] is not None for x in result),results=result))
        print('checked',len(result),'singular',report[-1]['singular'],flush=True)
    (P/'regular_extensions.json').write_text(json.dumps(dict(N=N,report=report),indent=1)+'\n')
if __name__=='__main__':main()
