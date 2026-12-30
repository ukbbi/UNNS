"""Figures 9 and 10 of version 008.1, drawn from the normal-form formulas (Theorem 8.4) and from the exact polytope of polytope20.py."""
import sys, itertools
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
sys.path.insert(0,'.')
import polytope20 as PT
# ---- figure 9: the two matchings of a hexagon in normal form (P=3,Q=1 as example)
P,Q=3,1
pts={'A':(0,0),'B':(Q,0),'C':(P+Q,P),'D':(P+Q,P+Q),'E':(Q,P+Q),'F':(0,P)}
order='ABCDEF'
fig,ax=plt.subplots(1,2,figsize=(9,4.3))
def draw(a,pairs,color,title):
    xs=[pts[k][0] for k in order+'A']; ys=[pts[k][1] for k in order+'A']
    a.plot(xs,ys,color='0.75',lw=1.2,zorder=1)
    for (u,v) in pairs:
        a.plot([pts[u][0],pts[v][0]],[pts[u][1],pts[v][1]],color=color,lw=2.4,zorder=2)
    for k,(x,y) in pts.items():
        a.scatter([x],[y],color='k',s=22,zorder=3); a.annotate(k,(x,y),textcoords='offset points',xytext=(-9 if x==0 else 7,5),fontsize=11)
    a.set_title(title,fontsize=10); a.set_aspect('equal'); a.axis('off')
draw(ax[0],[('A','F'),('B','C'),('D','E')],'#1b6ca8',r'long-edge matching: $AF,\ BC,\ DE$ (content divisible by $P$)')
draw(ax[1],[('B','E'),('A','D'),('C','F')],'#b5532a',r'diagonal matching: $BE,\ AD,\ CF$ (content divisible by $P+Q$)')
plt.tight_layout(); plt.savefig('../figures/fig9_matchings.pdf'); plt.close()
# ---- figure 10: the (3^6,7^6) polytope and a heptagonal face
V=PT.build(); F=PT.facets(V)
fig=plt.figure(figsize=(9.5,4.6)); a3=fig.add_subplot(1,2,1,projection='3d')
for (n,d),f in F.items():
    poly=PT.cyclic(f,n); col='#e3b23c' if len(f)==3 else '#9ec1de'
    a3.add_collection3d(Poly3DCollection([poly],facecolor=col,edgecolor='k',linewidths=0.7,alpha=0.9))
arr=np.array(V,float); a3.scatter(arr[:,0],arr[:,1],arr[:,2],color='k',s=8)
a3.set_xlim(0,3);a3.set_ylim(0,3);a3.set_zlim(0,3);a3.set_box_aspect((1,1,1));a3.view_init(24,35);a3.set_title('twenty vertices, six triangles, six heptagons',fontsize=10)
a3.set_xticks([0,1,2,3]);a3.set_yticks([0,1,2,3]);a3.set_zticks([0,1,2,3])
a2=fig.add_subplot(1,2,2)
for (n,d),f in F.items():
    if len(f)==7:
        poly=PT.cyclic(f,n); ar=PT.twice_areas(poly,n)
        # planar coordinates: project along the dominant axis of n
        ax_=max(range(3),key=lambda i:abs(n[i])); keep=[i for i in range(3) if i!=ax_]
        xy=[(p[keep[0]],p[keep[1]]) for p in poly]
        xs=[p[0] for p in xy]+[xy[0][0]]; ys=[p[1] for p in xy]+[xy[0][1]]
        a2.plot(xs,ys,'-o',color='#1b6ca8',ms=4)
        cx=sum(p[0] for p in xy)/7; cy=sum(p[1] for p in xy)/7
        for (p,t) in zip(xy,ar):
            a2.annotate(str(t//1),(p[0]+(cx-p[0])*0.22,p[1]+(cy-p[1])*0.22),ha='center',va='center',fontsize=10,color='#b5532a')
        break
a2.set_aspect('equal'); a2.axis('off'); a2.set_title('a heptagonal face: twice the area of the triangle at each vertex',fontsize=10)
plt.tight_layout(); plt.savefig('../figures/fig10_polytope20.pdf'); plt.close()
print("figures written")
