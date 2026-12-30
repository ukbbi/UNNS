"""Uniform rational UNNS simplex-prism ladder: exact arithmetic witnesses."""
from fractions import Fraction as F
from pathlib import Path
import json
from mics2_core import rank, inverse

def fac(n):
    d=2; out={}
    while d*d<=n:
        while n%d==0:out[d]=out.get(d,0)+1;n//=d
        d+=1
    if n>1:out[n]=1
    return out

def multiplier(x):return (x+1)**2/x
def prime_vector(x):
    y=multiplier(x); a=fac(y.numerator);b=fac(y.denominator)
    return {p:a.get(p,0)-b.get(p,0) for p in a.keys()|b.keys()}

def prime(p):return p>=2 and all(p%d for d in range(2,int(p**0.5)+1))
def parallel_pair(t):
    assert t>2
    D=3*t*t-4
    X=F(1,2)+F(4,D);Y=F(4*t,D)
    assert 0<X<1 and 0<Y<1 and 4*X*X-3*Y*Y==1
    high=(1+X)/(1-X);low=(1+Y)/(1-Y)
    assert multiplier(high)/multiplier(low)==F(4,3)
    return low,high

def ladder(R=6):
    assert R>=2
    pairs=[(F(1),F(3))];seen={2,3}; records=[]
    for r in range(2,R+1):
        p=next(x for x in range(5,10**6) if x not in seen and prime(x))
        low,high=parallel_pair(p+2)
        wl,wh=prime_vector(low),prime_vector(high)
        assert wl.get(p)==wh.get(p)==-1
        pairs.append((low,high));seen|=wl.keys()|wh.keys()
        W=[prime_vector(x) for pair in pairs for x in pair];P=sorted(seen)
        assert rank([[1]+[w.get(q,0) for q in P] for w in W])==r+1
        assert len({x for pair in pairs for x in pair})==2*r
        # Corner coordinates of the affinely equivalent Delta_(r-1) x segment.
        V=[tuple(int(i==j) for j in range(1,r))+(b,) for i in range(r) for b in (0,1)]
        for i,v in enumerate(V):
            J=[j for j in range(len(V)) if j!=i and (i//2==j//2 or i%2==j%2)]
            E=[[a-b for a,b in zip(V[j],v)] for j in J]; I=inverse(E)
            for w in V:
                x=[a-b for a,b in zip(w,v)];c=[sum(x[j]*I[j][k] for j in range(r)) for k in range(r)]
                assert all(z in (0,1) for z in c)
        records.append(dict(rank=r,labels=2*r,fresh_prime=p,ratio='4/3',pairs=[[str(a),str(b)] for a,b in pairs],q=None,curvature_bounded=True))
    return records

if __name__=='__main__':
    out=ladder(); print(json.dumps(out,indent=1));Path(__file__).with_name('rational_ladder.json').write_text(json.dumps(out,indent=1)+'\n',encoding='utf-8');print('PASS')
