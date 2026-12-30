import re, json, sys
sys.path.insert(0,'.')
from fractions import Fraction as F
from sympy import factorint, Matrix
r=lambda n:F((n+1)**2,n)
orbs=[]
for line in open('scan2e7.txt'):
    m=re.match(r"ORB (\d+)/(\d+) size 2: \((\d+),(\d+)\) \((\d+),(\d+)\)",line)
    if m: orbs.append(tuple(map(int,m.groups())))
pars={}
for a,b,x1,y1,x2,y2 in orbs:
    S=tuple(sorted({x1,y1,x2,y2}))
    assert len(S)==4 and r(y1)/r(x1)==r(y2)/r(x2)==F(a,b)
    pars.setdefault(S,[]).append((a,b))
def w(n):
    f={}
    for p,e in factorint(n+1).items(): f[p]=f.get(p,0)+2*e
    for p,e in factorint(n).items(): f[p]=f.get(p,0)-e
    return f
out=[]
for S in sorted(pars,key=lambda s:s[-1]):
    P=sorted({p for n in S for p in w(n)})
    W=[[w(n).get(p,0) for p in P] for n in S]
    M=Matrix([[1]+row for row in W]); rk=M.rank()-1
    # other side ratio
    a,b,c,d=S
    ratios=set()
    for x in S:
        for y in S:
            if x<y: ratios.add(r(y)/r(x))
    cnt={}
    for x in S:
        for y in S:
            if x<y: cnt.setdefault(r(y)/r(x),[]).append((x,y))
    two=[(q,L) for q,L in cnt.items() if len(L)==2]
    out.append(dict(labels=S,rank=rk,ratios=[f"{q.numerator}/{q.denominator}" for q,L in two],found=[f"{a}/{b}" for a,b in pars[S]]))
    print(S,"rank",rk,"side ratios",[f"{q.numerator}/{q.denominator}" for q,L in two],"seen:",pars[S])
print(len(out))
json.dump(out,open('parallelograms_scan.json','w'))
