"""MICS-I version 008.1: orbit of a reduced ratio a/b>1 through the divisor e = b x / y.
For a pair x<y with r_y/r_x = a/b put k = b(y+2)-a(x+2), e = a-kx, f = ky+b.  Then e = bx/y, f = ay/x, ef = ab,
so e | ab, e < b, and a/e = ((y+1)/(x+1))^2 is the square of a rational number s>1.
Conversely s = sqrt(a/e), y = b(s-1)/(b-s e), x = e(s-1)/(b-s e) gives r_y/r_x = s^2 e/b = a/b automatically,
so only positivity and integrality of x,y have to be tested.  Only divisors of ab in the square class of a are enumerated."""
import itertools
from math import isqrt, gcd, prod
from fractions import Fraction
def eorbit(a,b,fa,fb):
    """a>b>=1 coprime, fa, fb their prime factorizations (dicts p->exponent). Returns (sorted list of pairs, number of divisors examined)."""
    ranges=[]
    for p,e in fa.items(): ranges.append([p**j for j in range(e%2,e+1,2)])     # v_p(e) = v_p(a) mod 2
    for p,e in fb.items(): ranges.append([p**j for j in range(0,e+1,2)])       # v_p(e) even on p | b
    out=set(); n=0
    for es in itertools.product(*ranges):
        e=prod(es); n+=1
        if e>=b: continue
        q=Fraction(a,e); u=isqrt(q.numerator); v=isqrt(q.denominator)
        assert u*u==q.numerator and v*v==q.denominator       # square class is guaranteed by the enumeration
        s=Fraction(u,v)
        if s<=1 or b-s*e<=0: continue
        y=b*(s-1)/(b-s*e); x=e*(s-1)/(b-s*e)
        if x.denominator!=1 or y.denominator!=1 or not (1<=x<y): continue
        out.add((int(x),int(y)))
    return sorted(out),n
