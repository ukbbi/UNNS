import sys, math
from collections import defaultdict
Nmax=int(sys.argv[1])
num=[0]*(Nmax+1); den=[0]*(Nmax+1)
for N in range(1,Nmax+1): num[N]=(N+1)**2; den[N]=N
prod=defaultdict(list)
for a in range(1,Nmax+1):
    for b in range(a,Nmax+1):
        n=num[a]*num[b]; d=den[a]*den[b]; g=math.gcd(n,d)
        prod[(n//g,d//g)].append((a,b))
para=[]; col=[]
for key,lst in prod.items():
    if len(lst)>=2:
        # distinct pairs with same product: parallelogram if the four labels distinct, else collinear (a,a)=(c,d)
        for i in range(len(lst)):
            for j in range(i+1,len(lst)):
                (a,b),(c,d)=lst[i],lst[j]
                if len({a,b,c,d})==4: para.append(((a,b),(c,d)))
                elif a==b and c!=d and len({a,c,d})==3: col.append((a,c,d))
                elif c==d and a!=b and len({c,a,b})==3: col.append((c,a,b))
print("N<=%d: product-equal distinct 4-sets: %d ; collinear triples r_c^2=r_a r_b: %d"%(Nmax,len(para),len(col)))
print("parallelogram relations:",para[:20]); print("collinear:",col[:20])
