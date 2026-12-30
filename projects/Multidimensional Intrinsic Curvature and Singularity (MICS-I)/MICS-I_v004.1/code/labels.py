import sys
def fac(n,P):
    v=[]
    for p in P:
        k=0
        while n%p==0: n//=p;k+=1
        v.append(k)
    return v if n==1 else None
from mics2_core import rank
def points(labels,primes=(2,3,5,7,11,13,17,19,23,29,31,37,41)):
    D=[[2*a-b for a,b in zip(fac(N+1,primes),fac(N,primes))] for N in labels]
    D0=[[x-y for x,y in zip(w,D[0])] for w in D]
    cols=[]
    for c in range(len(primes)):
        if rank([[row[i] for i in cols+[c]] for row in D0])==len(cols)+1: cols.append(c)
    return [[D0[i][c] for c in cols] for i in range(len(labels))]
