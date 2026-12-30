import json, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size":9,"figure.dpi":150,"axes.grid":True,"grid.alpha":.25})
C="code/"; F="figures/"
ks=[];classes=[];bounded=[];allq=[]
for k in (4,5,6):
    fn=C+f"census_{k}.json"
    if not os.path.exists(fn): continue
    R=json.load(open(fn)); ks.append(k); classes.append(len(R)); bounded.append(sum(1 for r in R if r["q"] is None))
    for r in R:
        if r["q"]:
            n,d=map(int,r["q"].split("/")) if "/" in r["q"] else (int(r["q"]),1); allq.append(n/d)
fig,ax=plt.subplots(figsize=(4.4,2.9)); w=.38; i=np.arange(len(ks))
ax.bar(i-w/2,classes,w,label="affine classes"); ax.bar(i+w/2,bounded,w,label="bounded",color="C2"); ax.set_yscale("symlog")
ax.set_xticks(i); ax.set_xticklabels([str(k) for k in ks]); ax.set_xlabel("number of vertices"); ax.legend(); fig.tight_layout()
fig.savefig(F+"census_grid.pdf"); fig.savefig(F+"census_grid.png"); plt.close(fig)
fig,ax=plt.subplots(figsize=(4.4,2.9)); ax.hist(allq,bins=np.linspace(1,1.55,45),color="C1"); ax.set_xlabel(r"threshold $q$ of singular classes"); ax.set_ylabel("affine classes"); fig.tight_layout()
fig.savefig(F+"census_thresholds.pdf"); fig.savefig(F+"census_thresholds.png"); plt.close(fig)
hexs=[[(0,0),(1,0),(2,1),(2,2),(1,2),(0,1)],[(0,0),(2,0),(3,1),(3,3),(2,3),(0,1)],[(0,0),(3,0),(5,2),(5,5),(3,5),(0,2)]]
fig,axs=plt.subplots(1,3,figsize=(7,2.4))
for ax,hx,t in zip(axs,hexs,[r"$t=1$ (centrally symmetric)",r"$t=2$",r"$t=3/2$"]):
    xs=[p[0] for p in hx]+[hx[0][0]]; ys=[p[1] for p in hx]+[hx[0][1]]
    ax.plot(xs,ys,"-o",color="C0"); ax.set_aspect("equal"); ax.set_title(t,fontsize=8); ax.grid(False)
fig.tight_layout(); fig.savefig(F+"hexagons.pdf"); fig.savefig(F+"hexagons.png"); plt.close(fig)
print("figures:",ks,classes,bounded)
