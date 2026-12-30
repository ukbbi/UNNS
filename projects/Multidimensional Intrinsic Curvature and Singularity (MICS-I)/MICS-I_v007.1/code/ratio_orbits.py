from fractions import Fraction as F
from math import isqrt,gcd
from itertools import combinations
from pathlib import Path
import json
R=lambda n:F((n+1)**2,n)
def root_for_x(a,b,x):
    # r_y = (a/b) r_x, reduced y+1/y via exact discriminant.
    D=b*x; N=a*(x+1)**2-2*D
    disc=N*N-4*D*D
    if disc<0:return None
    s=isqrt(disc)
    if s*s==disc and (N+s)%(2*D)==0:
        y=(N+s)//(2*D)
        if y>x:return y
    return None

def orbit(a,b):
    assert a>b>=1 and gcd(a,b)==1
    t=isqrt(a); out=set()
    for x in range(1,t+1):
        y=root_for_x(a,b,x)
        if y is not None:out.add((x,y))
    for k in range(1,t+1):
        c=2*(a-b)+k
        H=k*c-a*a+b*b
        disc=H*H+4*k*a*a*c
        h=isqrt(disc)
        if h*h!=disc or (-H+h)%(2*k*a):continue
        x=(-H+h)//(2*k*a)
        if x<=t:continue
        if (a*x+c)%b:continue
        y=(a*x+c)//b
        if y>x and R(y)/R(x)==F(a,b):out.add((x,y))
    return sorted(out)
if __name__=='__main__':
    A=[[4,32,81,450],[4,27,176,825],[7,98,162,1792],[10,135,992,11253],[50,128,1849,4624]]
    Q=sorted({R(v)/R(a[0]) for a in A for v in a[1:3]});data=[]
    for q in Q:
        ls=orbit(q.numerator,q.denominator); print(q,len(ls),ls,flush=True);data.append(dict(ratio=str(q),pairs=ls))
    Path(__file__).with_name('known_orbits.json').write_text(json.dumps(data,indent=1)+'\n')
