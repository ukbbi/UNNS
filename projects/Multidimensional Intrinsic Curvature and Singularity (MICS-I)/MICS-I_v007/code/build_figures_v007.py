import json, re, os, itertools, math
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from collections import Counter
plt.rcParams.update({"font.size":9,"figure.dpi":150,"axes.grid":True,"grid.alpha":.25})
C="code/"; F="figures/"
# 1 orbit counts
cp=[tuple(map(int,l.split()[1:])) for l in open(C+"scan2e7_cp.txt") if l.startswith("CP")]
A=np.array([c[0] for c in cp]); N=np.array([c[1] for c in cp]); S2=np.array([c[2] for c in cp])
fig,ax=plt.subplots(1,2,figsize=(7.2,2.9))
ax[0].loglog(A,N,"o-",ms=3,label="nonempty orbits"); ax[0].loglog(A,1.75*A,"--",label=r"$1.75\,A$")
ax[0].set_xlabel("numerator bound A"); ax[0].set_ylabel("count"); ax[0].legend()
ax[1].semilogx(A,S2,"s-",ms=3,color="C3"); ax[1].set_xlabel("numerator bound A"); ax[1].set_ylabel("orbits of size 2")
fig.tight_layout(); fig.savefig(F+"orbit_counts.pdf"); fig.savefig(F+"orbit_counts.png"); plt.close(fig)
# 2 scatter
P=[tuple(map(int,l.split()[1:])) for l in open(C+"pairs200000.txt") if l.startswith("P ")]
a=np.array([p[0] for p in P]); b=np.array([p[1] for p in P]); x=np.array([p[2] for p in P]); y=np.array([p[3] for p in P])
cnt=Counter((p[0],p[1]) for p in P); two=[i for i,p in enumerate(P) if cnt[(p[0],p[1])]>=2]
fig,ax=plt.subplots(figsize=(4.6,4.0))
ax.scatter(np.log10(x),np.log10(y),s=.3,alpha=.35,color="0.4",rasterized=True)
ax.scatter(np.log10(x[two]),np.log10(y[two]),s=22,color="C3",zorder=3,label="orbits of size 2")
ax.set_xlabel(r"$\log_{10}x$ (smaller label)"); ax.set_ylabel(r"$\log_{10}y$ (larger label)"); ax.legend(loc="upper left")
fig.tight_layout(); fig.savefig(F+"orbit_scatter.pdf",dpi=200); fig.savefig(F+"orbit_scatter.png",dpi=200); plt.close(fig)
# 3 parallelograms
pl=json.load(open(C+"parallelograms_scan.json")); mx=[max(p["labels"]) for p in pl]
fig,ax=plt.subplots(figsize=(5.4,3.1))
ax.scatter(range(1,len(mx)+1),mx,color="C0"); ax.set_yscale("log")
for v,lab in ((15000,"census N=15000"),(30000,"census N=30000")): ax.axhline(v,color="C3",ls="--",lw=.8); ax.text(1,v*1.15,lab,color="C3",fontsize=7)
ax.set_xlabel("parallelograms ordered by largest label"); ax.set_ylabel("largest label"); fig.tight_layout()
fig.savefig(F+"parallelograms.pdf"); fig.savefig(F+"parallelograms.png"); plt.close(fig)
# 4/5 polytope census
ks=[];tested=[];bounded=[];qs=[]
for k in (4,5,6,7,8):
    fn=C+f"poly_{k}_0.json"
    if not os.path.exists(fn): continue
    r=json.load(open(fn)); ks.append(k); tested.append(len(r)); bounded.append(sum(1 for t in r if t["q"] is None))
    qs+=[eval(t["q"].replace("/","/")) if t["q"] else None for t in r]
fig,ax=plt.subplots(figsize=(4.4,2.9)); w=.38; i=np.arange(len(ks))
ax.bar(i-w/2,tested,w,label="distinct classes tested"); ax.bar(i+w/2,bounded,w,label="bounded",color="C2"); ax.set_yscale("symlog")
ax.set_xticks(i); ax.set_xticklabels([str(k) for k in ks]); ax.set_xlabel("number of vertices"); ax.legend(); fig.tight_layout()
fig.savefig(F+"census_grid.pdf"); fig.savefig(F+"census_grid.png"); plt.close(fig)
allq=[]
for k in (5,6,7,8):
    fn=C+f"poly_{k}_0.json"
    if os.path.exists(fn):
        for t in json.load(open(fn)):
            if t["q"]:
                n,d=map(int,t["q"].split("/")) if "/" in t["q"] else (int(t["q"]),1); allq.append(n/d)
fig,ax=plt.subplots(figsize=(4.4,2.9)); ax.hist(allq,bins=np.linspace(1,1.55,45),color="C1"); ax.set_xlabel(r"threshold $q$ of singular configurations"); ax.set_ylabel("classes"); fig.tight_layout()
fig.savefig(F+"census_thresholds.pdf"); fig.savefig(F+"census_thresholds.png"); plt.close(fig)
# 6 truncated tetrahedron
import sys; sys.path.insert(0,"code")
from polycensus import faces
pl_=[tuple(int(v) for v in p[:3]) for p in sorted(set(itertools.permutations((3,1,0,0))))]
pts=np.array(pl_,float)
edges=set()
for n_,d_,idx in faces(pl_):
    m=len(idx); c=pts[idx].mean(0); P_=pts[idx]
    e1=P_[0]-P_[1]; e2=np.cross(np.array(n_,float),e1)
    order=sorted(range(m),key=lambda t: math.atan2(np.dot(P_[t]-c,e2),np.dot(P_[t]-c,e1)))
    for t in range(m): 
        i,j=idx[order[t]],idx[order[(t+1)%m]]; edges.add((min(i,j),max(i,j)))
print("edges",len(edges))
fig=plt.figure(figsize=(4.2,3.6)); ax=fig.add_subplot(111,projection="3d")
for i,j in edges: ax.plot(*zip(pts[i],pts[j]),color="0.3",lw=1)
ax.scatter(*pts.T,color="C3",s=18); ax.set_axis_off(); ax.view_init(20,35); fig.tight_layout()
fig.savefig(F+"truncated_tetrahedron.pdf"); fig.savefig(F+"truncated_tetrahedron.png"); plt.close(fig)
# 7 hexagons
hexs=[[(0,0),(1,0),(2,1),(2,2),(1,2),(0,1)],[(0,0),(2,0),(3,1),(3,3),(2,3),(0,1)],[(0,1),(1,0),(4,2),(6,5),(5,6),(2,4)]]
fig,axs=plt.subplots(1,3,figsize=(7,2.4))
for ax,hx,t in zip(axs,hexs,["affine-regular","area 2, not symmetric","area 5, not symmetric"]):
    xs=[p[0] for p in hx]+[hx[0][0]]; ys=[p[1] for p in hx]+[hx[0][1]]
    ax.plot(xs,ys,"-o",color="C0"); ax.set_aspect("equal"); ax.set_title(t,fontsize=8); ax.grid(False)
fig.tight_layout(); fig.savefig(F+"hexagons.pdf"); fig.savefig(F+"hexagons.png"); plt.close(fig)
# 8 quotient group sizes
txt=open(C+"quotient30000.txt").read()
fig,ax=plt.subplots(figsize=(4.8,2.8))
rows=re.findall(r"\((\d+), (\d+), (\d+), (\d+)\) plane labels.*?groups (\d+) sizes (\{.*?\})",txt)
for i,r_ in enumerate(rows):
    s=eval(r_[5]); ax.bar([i-.2,i+.2],[s.get(1,0),s.get(2,0)],.4,color=["C0","C3"])
ax.set_yscale("symlog"); ax.set_xticks(range(len(rows))); ax.set_xticklabels([f"{r_[0]}" for r_ in rows],rotation=45,fontsize=7)
ax.set_ylabel("quotient lines"); ax.set_xlabel("least label of base parallelogram"); fig.tight_layout()
fig.savefig(F+"quotient.pdf"); fig.savefig(F+"quotient.png"); plt.close(fig)
print("figures ok")
