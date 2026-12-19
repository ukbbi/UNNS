import sys,itertools
sys.path.insert(0,'.')
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"helpers4.py")).read())
from conn_cert import connect,is_edge
def _sieve(n):
    b=bytearray([1])*(n+1);b[0]=b[1]=0
    for i in range(2,int(n**.5)+1):
        if b[i]: b[i*i::i]=bytearray(len(b[i*i::i]))
    return [i for i in range(n+1) if b[i]]
PR=_sieve(3000000)
def factorint(n):
    f={}
    for p in PR:
        if p*p>n: break
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
    if n>1: f[n]=f.get(n,0)+1
    return f
# faster divisors for large states
_dv={}
def divisors_big(n):
    if n in _dv: return _dv[n]
    f=factorint(n); ds=[1]
    for p,e in f.items(): ds=[d*p**k for d in ds for k in range(e+1)]
    ds=tuple(sorted(ds)); _dv[n]=ds; return ds
def Qb(s,t):
    u,v=(s,t) if s<t else (t,s)
    return frozenset(d for d in divisors_big(u) if v%d)
def holb(path):
    h=set()
    for s,t in zip(path,path[1:]): h^=Qb(s,t)
    return frozenset(h)
def sqpoly(t,N,M):
    A=pmul(padd(ONE,mon(M)),ppow2(padd(ONE,mon(N+1))))
    Bq=pmul(padd(ONE,mon(N)),ppow2(padd(ONE,mon(M+1))))
    return pmul(mon(t),padd(A,Bq))
from collections import deque
CB=int(sys.argv[1])
adj={}
for x in range(1,CB+1):
    for N in divisors(x):
        y=x*(N+1)**2//N
        if y<=CB: adj.setdefault(x,[]).append((y,N)); adj.setdefault(y,[]).append((x,N))
par={}
for r in sorted(adj):
    if r in par: continue
    par[r]=None;dq=deque([r])
    while dq:
        a=dq.popleft()
        for b,N in adj[a]:
            if b not in par: par[b]=(a,N);dq.append(b)
def tp(v):
    p=[v]
    while par[p[-1]] is not None: p.append(par[p[-1]][0])
    return p
cycles=[]
for x in sorted(adj):
    for y,N in adj[x]:
        if y<=x: continue
        if par[y] and par[y][0]==x and par[y][1]==N: continue
        if par[x] and par[x][0]==y and par[x][1]==N: continue
        px=tp(x);py=tp(y)
        i=len(px)-1;j=len(py)-1
        while i>0 and j>0 and px[i-1]==py[j-1]: i-=1;j-=1
        cycles.append(px[:i+1]+py[:j][::-1]+[x])
loops=[]
for N in range(1,13):
    for M in range(1,N+1):
        for t in range(1,41):
            x=t*N*M
            yN=x*(N+1)**2//N; yM=x*(M+1)**2//M
            if yN%M or yM%N: continue
            loops.append([x,yN,yN*(M+1)**2//M,yM,x])
loops+=cycles
polys=[to_poly(hol(l)) for l in loops]
idx={}
def vec(P):
    v=0
    for m in P:
        if m not in idx: idx[m]=len(idx)
        v|=1<<idx[m]
    return v
basis={}
for gi,g in enumerate(polys):
    v=vec(g);c=1<<gi
    while v:
        h=v.bit_length()-1
        if h in basis: v^=basis[h][0];c^=basis[h][1]
        else: basis[h]=(v,c);break
target=to_poly(frozenset(map(int,sys.argv[2].split(','))))
v=vec(target);c=0
ok=True
while v:
    h=v.bit_length()-1
    if h in basis: v^=basis[h][0];c^=basis[h][1]
    else: ok=False;break
print("certificate found" if ok else "not found", len(loops))
if ok:
    used=[loops[i] for i in range(len(loops)) if c>>i&1]
    print("loops used",len(used),[ (l[0],len(l)-1) for l in used])
    walk=[1]
    for l in used:
        b=l[0]
        w=connect(b)                     # b ... 1
        to=list(reversed(w))             # 1 ... b
        walk+=to[1:]+l[1:]+list(w)[1:]
    assert all(is_edge(a,b) for a,b in zip(walk,walk[1:])), "invalid walk"
    h=holb(walk)
    print("single closed walk at base 1: edges",len(walk)-1,"max state",max(walk),"support",sorted(h))
