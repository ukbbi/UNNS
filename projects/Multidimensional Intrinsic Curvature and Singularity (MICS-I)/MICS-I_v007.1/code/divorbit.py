"""Fixed-ratio integer orbit via divisor pairs of ab (MICS-I v007).
r_n=(n+1)^2/n.  Pairs (x,y), x<y, with r_y/r_x=a/b (reduced, a>b).
Identity: (a-kx)(ky+b)=ab, k=b(y+2)-a(x+2) in {1,..}; with s=sqrt((a+k-b)^2+4ab)=e+f, ef=ab, f-e=a+k-b."""
from math import gcd, isqrt

def divisors_from_factors(fac):
    ds=[1]
    for p,e in fac.items():
        ds=[d*p**i for d in ds for i in range(e+1)]
    return ds

def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f

def orbit(a,b,fac_a=None,fac_b=None):
    assert gcd(a,b)==1 and a>b>=1
    fa=fac_a or factor(a); fb=fac_b or factor(b)
    fac=dict(fa)
    for p,e in fb.items(): fac[p]=fac.get(p,0)+e
    c=a-b; out=set()
    for e in divisors_from_factors(fac):
        f=a*b//e; m=f-e; k=m-c
        if k<1: continue
        for num in (a*c+m*e, a*c-m*f):
            if num>0 and num%(a*k)==0:
                x=num//(a*k); t=a*x+2*c+k
                if t%b: continue
                y=t//b
                if x>=1 and y>x and b*(y+1)**2*x==a*(x+1)**2*y: out.add((x,y))
    return sorted(out)

def orbit_bruteforce(a,b):
    out=[]
    for x in range(1,a):
        # solve b x (y+1)^2 = a y (x+1)^2 : b x y^2 + (2bx - a(x+1)^2) y + b x = 0
        A=b*x; B=2*b*x-a*(x+1)**2; disc=B*B-4*A*A
        if disc<0: continue
        s=isqrt(disc)
        if s*s!=disc: continue
        for sg in (1,-1):
            num=-B+sg*s
            if num>0 and num%(2*A)==0:
                y=num//(2*A)
                if y>x: out.append((x,y))
    return sorted(set(out))

if __name__=="__main__":
    import random
    bad=0; n=0
    for a in range(2,400):
        for b in range(1,a):
            if gcd(a,b)!=1: continue
            n+=1
            if orbit(a,b)!=orbit_bruteforce(a,b): bad+=1; print("MISMATCH",a,b,orbit(a,b),orbit_bruteforce(a,b))
    print("ratios",n,"mismatches",bad)
