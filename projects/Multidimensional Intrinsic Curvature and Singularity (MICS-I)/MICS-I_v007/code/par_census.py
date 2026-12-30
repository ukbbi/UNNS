"""Complete bounded integer parallelogram census; two exact modular filters.
All equal rational products share both residues and are checked exactly.
Packed uint64 array; block-wise collision detection, no floating arithmetic.
"""
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import numpy as np, json, argparse, tempfile
from ratio_orbits import orbit,R

def mod_values(N,p):return np.array([((x+1)**2*pow(x,-1,p))%p for x in range(1,N+1)],dtype=np.int64)
def search(N):
    p1,p2=2147483647,2147483629
    assert all(p%d for p in (p1,p2) for d in range(2,isqrt(p)+1))
    assert 1<=N<p2
    base=N+1; bits=(base*base).bit_length();mask=(1<<bits)-1
    assert bits+31<=64
    m1,m2=mod_values(N,p1),mod_values(N,p2);n=N*(N+1)//2
    result=set(); first_hits=second_hits=0; offset=0
    with tempfile.TemporaryDirectory(prefix='mics6_') as temp:
        path=Path(temp)/'packed.bin'
        a=np.memmap(path,dtype=np.uint64,mode='w+',shape=(n,))
        for x in range(1,N+1):
            y=np.arange(x,N+1,dtype=np.int64);codes=x*base+y
            key=(m1[x-1]*m1[y-1])%p1
            a[offset:offset+len(y)]=(key.astype(np.uint64)<<bits)|codes.astype(np.uint64);offset+=len(y)
        assert offset==n
        print('packed',N,n,flush=True);a.sort(kind='quicksort');a.flush();print('sorted',flush=True)
        # For each offset d, find all equal first residues. Stop at first empty offset;
        # no wider run could exist. Blocks prevent large intermediate arrays.
        step=2_000_000;d=1
        while d<n:
            count=0
            for lo in range(0,n-d,step):
                hi=min(n-d,lo+step)
                A=a[lo:hi];B=a[lo+d:hi+d];ix=np.flatnonzero((A>>bits)==(B>>bits));count+=len(ix)
                if not len(ix):continue
                c=(A[ix]&mask).astype(np.int64);e=(B[ix]&mask).astype(np.int64)
                x,y=c//base,c%base;z,w=e//base,e%base
                # repeated labels cannot be a four-distinct-label parallelogram.
                ix2=np.flatnonzero(((m2[x-1]*m2[y-1])%p2==(m2[z-1]*m2[w-1])%p2)&(x!=y)&(z!=w)&(x!=z)&(x!=w)&(y!=z)&(y!=w))
                second_hits+=len(ix2)
                for i in ix2:
                    ab=(int(x[i]),int(y[i]));cd=(int(z[i]),int(w[i]))
                    if R(ab[0])*R(ab[1])==R(cd[0])*R(cd[1]):result.add(tuple(sorted((ab,cd))))
            first_hits+=count
            print('offset',d,'first-residue matches',count,flush=True)
            if not count:break
            d+=1
        del A,B,a
    return dict(N=N,products=n,first_residue_collisions=first_hits,second_residue_distinct_candidates=second_hits,solutions=sorted(result))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('N',type=int);p.add_argument('--output',type=Path);args=p.parse_args()
    result=search(args.N);print(json.dumps(result),flush=True)
    if args.output:args.output.write_text(json.dumps(result,indent=1)+'\n')
