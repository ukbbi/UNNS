"""Certified candidate enumeration: exact modular sieve, then exact products.

Equal rational products always have equal residue modulo P because 1..N
are invertible. Disk buckets bound RAM; equality is checked on every member
of each residue group; no tolerance or arbitrary neighbour window.
Full N=15000 requires about 1.8 GB temporary disk plus sorting time.
"""
import argparse, tempfile, json
from fractions import Fraction as F
from pathlib import Path
import numpy as np

def search(N, buckets=64):
    P=2147483647
    assert 1 <= N < P and buckets >= 1
    modulus=np.array([((n+1)**2*pow(n,-1,P))%P for n in range(1,N+1)],dtype=np.int64)
    dtype=np.dtype([('key','<u8'),('code','<u8')]); base=N+1
    sols=set()
    with tempfile.TemporaryDirectory(prefix='par_exact_') as d:
        paths=[Path(d)/f'{i}.bin' for i in range(buckets)]
        streams=[p.open('wb') for p in paths]
        try:
            for x in range(1,N+1):
                ys=np.arange(x,N+1,dtype=np.int64)
                kk=modulus[x-1]*modulus[x-1:]%P
                rec=np.empty(len(ys),dtype=dtype);rec['key']=kk;rec['code']=x*base+ys
                bi=kk%buckets
                for b in np.unique(bi): rec[bi==b].tofile(streams[int(b)])
        finally:
            for f in streams:f.close()
        for p in paths:
            A=np.fromfile(p,dtype=dtype); A.sort(order='key')
            if len(A)<2:continue
            idx=np.flatnonzero(A['key'][1:]==A['key'][:-1]); i=0
            while i<len(idx):
                lo=int(idx[i]);hi=lo+1;i+=1
                while i<len(idx) and idx[i]==hi:hi+=1;i+=1
                exact={}
                for c in A['code'][lo:hi+1]:
                    x,y=divmod(int(c),base);z=F((x+1)**2*(y+1)**2,x*y)
                    prior=exact.setdefault(z,[])
                    for q in prior:
                        if len({x,y,*q})==4:sols.add(tuple(sorted(((x,y),q))))
                    prior.append((x,y))
    return sorted(sols)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('N',type=int);p.add_argument('--buckets',type=int,default=64);p.add_argument('--output',type=Path)
    a=p.parse_args();S=search(a.N,a.buckets); s=json.dumps(S)
    print(a.N,len(S),s)
    if a.output:a.output.write_text(s+'\n',encoding='utf-8')
