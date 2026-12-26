import numpy as np, numba as nb, sys, time
from math import gcd
@nb.njit(cache=True)
def g(a,b):
    while b: a,b=b,a%b
    return a
@nb.njit(cache=True)
def det3(x0,y0,x1,y1,x2,y2): return (x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
@nb.njit(cache=True)
def run(B, TS):
    pts=[]
    for x in range(B+1):
        for y in range(B+1-x): pts.append((x,y))
    N=len(pts); X=np.array([p[0] for p in pts]); Y=np.array([p[1] for p in pts])
    mask=TS-1; keys=np.zeros(TS,np.int64); cnt=0; ngen=0; ninf=0
    # extremes: Q = qn/qd as fractions; track min/max
    minn=0; mind=1; maxn=0; maxd=1; minc=np.zeros(4,np.int64); maxc=np.zeros(4,np.int64); first=True
    nmin=0; nmax=0
    a=np.zeros(4,np.int64)
    for i in range(N):
      for j in range(i+1,N):
        for k in range(j+1,N):
          d3=det3(X[i],Y[i],X[j],Y[j],X[k],Y[k])
          if d3==0: continue
          for l in range(k+1,N):
            a[0]=det3(X[j],Y[j],X[k],Y[k],X[l],Y[l])
            a[1]=-det3(X[i],Y[i],X[k],Y[k],X[l],Y[l])
            a[2]=det3(X[i],Y[i],X[j],Y[j],X[l],Y[l])
            a[3]=-d3
            if a[0]==0 or a[1]==0 or a[2]==0: continue
            ngen+=1
            # eta = min |a_i|/|a_j|, opposite signs
            en=-1; ed=1
            for p in range(4):
              for q in range(4):
                if p!=q and (a[p]>0)!=(a[q]>0):
                  n_=abs(a[p]); d_=abs(a[q])
                  if en<0 or n_*ed<en*d_: en=n_; ed=d_
            gg=g(en,ed); en//=gg; ed//=gg
            if en==ed: ninf+=1; continue
            qn=2*ed-en; qd=2*(ed-en); gg=g(qn,qd); qn//=gg; qd//=gg
            key=qn*(1<<31)+qd
            h=(key*0x9E3779B97F4A7C15)&0x7fffffffffffffff; h=(h>>20)&mask
            while True:
              if keys[h]==0: keys[h]=key; cnt+=1; break
              if keys[h]==key: break
              h=(h+1)&mask
            if first:
              first=False; minn=qn;mind=qd;maxn=qn;maxd=qd
              minc[0]=i;minc[1]=j;minc[2]=k;minc[3]=l; maxc[0]=i;maxc[1]=j;maxc[2]=k;maxc[3]=l
            else:
              if qn*mind<minn*qd:
                minn=qn;mind=qd; minc[0]=i;minc[1]=j;minc[2]=k;minc[3]=l
              if qn*maxd>maxn*qd:
                maxn=qn;maxd=qd; maxc[0]=i;maxc[1]=j;maxc[2]=k;maxc[3]=l
    return cnt,ngen,ninf,minn,mind,maxn,maxd,minc,maxc,X,Y,keys
if __name__=="__main__":
    out=open("../logs/enum4_spectrum.txt","w")
    for B in range(2,int(sys.argv[1])+1):
        t=time.time(); r=run(B,1<<24)
        cnt,ngen,ninf,mn,md,xn,xd,minc,maxc,X,Y,keys=r
        from fractions import Fraction as F
        cf=lambda c:[(int(X[i]),int(Y[i])) for i in c]
        mnF=F(int(mn),int(md)); xF=F(int(xn),int(xd))
        pred_min=1+F(1,2*(B*(B-1)-1)); pred_max=F(B+1,2)
        line=f"B={B} distinct={cnt} general={ngen} parallelograms={ninf} min={mnF} (pred {pred_min}) {mnF==pred_min} cfg={cf(minc)} max={xF} (pred {pred_max}) {xF==pred_max} cfg={cf(maxc)} t={time.time()-t:.1f}"
        print(line,flush=True); out.write(line+"\n"); out.flush()
        np.save(f"../logs/keys_B{B}.npy", np.sort(keys[keys>0]))
