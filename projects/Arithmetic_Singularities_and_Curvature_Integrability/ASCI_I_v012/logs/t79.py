import numpy as np, math, random, time, json
from math import gcd, sqrt
from t80 import best_for_relation
def phi(n):
    r=n;p=2;x=n
    while p*p<=x:
        if x%p==0:
            while x%p==0:x//=p
            r-=r//p
        p+=1
    if x>1:r-=r//x
    return r
random.seed(11); res=[]
t=time.time()
for trial in range(60):
    s=random.randint(300,1500)
    while True:
        r=random.randint(1,s-1)
        if gcd(r,s)==1: break
    m=s-r; ub=max(s/m, sqrt(s*m/phi(m))); lb=max(sqrt(s),s/m)
    cap=int(4*ub)+4; best=cap+1; arr=np.zeros(4,np.int64)
    for d in range(r,s):   # k=1, d in [r,s-1] (j=s-d in [1,m])
        arr[:]=(r,d+m,-s,-d)
        b=best_for_relation(arr,min(cap,best-1))
        if b<best: best=b
    res.append((s,r,m,round(lb,2),round(ub,2),best,round(best/ub,3),round(best/lb,3)))
print("time",time.time()-t)
for x in res[:60]: print(x)
print("max B/ub",max(x[6] for x in res),"max B/lb",max(x[7] for x in res),"min B/lb",min(x[7] for x in res))
json.dump(res,open("../logs/t79_sample.json","w"))
