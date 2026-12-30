"""MICS-I version 009.1: new figures 7-10, drawn from exact data (the contracted cube of the polytope of type (3^6,7^6), a normalized equal-area heptagon),
from the formulas of the theorems, and from the stored checks.  Figures 1-6 of version 009 are kept unchanged (build_figures_v009.py)."""
import sys, os, json, itertools
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import nonexist20 as NE
FIG=os.path.join(HERE,'..','figures'); DATA=os.path.join(HERE,'..','data')
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def fig7():
    V,facs,tri,hep,mem,adj,inT,free,bits,node,nb=NE.combinatorics()
    fig,ax=plt.subplots(1,2,figsize=(9.6,4.2))
    # left: the contracted graph = cube, drawn in oblique projection
    pos={}
    for b in itertools.product((0,1),repeat=3): pos[b]=(b[0]+0.45*b[2],b[1]+0.35*b[2])
    for a in pos:
        for b in pos:
            if a<b and sum(x!=y for x,y in zip(a,b))==1: ax[0].plot(*zip(pos[a],pos[b]),color='0.45',lw=1.1,zorder=1)
    for b,(x,y) in pos.items():
        free_v=b in ((0,0,0),(1,1,1))
        ax[0].scatter([x],[y],s=140 if free_v else 90,marker='s' if free_v else '^',color='tab:red' if free_v else 'tab:blue',zorder=2)
    ax[0].annotate('O',pos[(0,0,0)],xytext=(-14,-12),textcoords='offset points',color='tab:red'); ax[0].annotate("O'",pos[(1,1,1)],xytext=(6,6),textcoords='offset points',color='tab:red')
    ax[0].set_title('contracted graph: the cube\n(triangles contracted to $\\triangle$, two free vertices $\\blacksquare$ antipodal)',fontsize=9); ax[0].axis('off')
    ax[0].text(0.5,-0.18,'heptagons = the six cube faces:  $L_i$ (bit $i=0$), $H_i$ (bit $i=1$)',transform=ax[0].transAxes,ha='center',fontsize=8.5)
    # right: an equal-area heptagon normalized as in the proof, exact data
    W=[(0,21),(3,30),(18,35),(24,29),(24,9),(18,0),(8,5)]; best=None
    for orient in (W,W[::-1]):
        for k in range(7):
            S=orient[k:]+orient[:k]; O=S[0]; u=sub(S[1],O); v=sub(S[-1],O); d=det(u,v)
            if d<0: continue
            p=[(F(det(sub(w,O),v),d),F(det(u,sub(w,O)),d)) for w in S]
            Oo,A,M,C,D,N,Fv=p
            ok=all(det(sub(p[i],p[i-1]),sub(p[(i+1)%7],p[i-1]))==1 for i in range(7))
            if ok and M[1]==1 and N[0]==1: best=p; break
        if best: break
    Oo,A,M,C,D,N,Fv=best; al=M[0]-1; be=N[1]-1; di=C[1]; dj=D[0]; bij=al*(di-1)-1; bji=be*(dj-1)-1
    assert di>1 and dj>1 and bij>0 and bji>0 and be*dj*bij==(di-1)*(dj-1)
    poly=[tuple(float(c) for c in q) for q in best]+[tuple(float(c) for c in best[0])]
    ax[1].plot(*zip(*poly),color='k',lw=1.2); ax[1].scatter(*zip(*poly[:-1]),color='tab:blue',zorder=3,s=25)
    for name,q in zip(('O','A','M','C','D','N','F'),poly[:-1]): ax[1].annotate(name,q,xytext=(4,4),textcoords='offset points')
    ax[1].set_aspect('equal'); ax[1].set_xlabel('$x_i$'); ax[1].set_ylabel('$x_j$')
    ax[1].set_title('a low heptagon $L_k$ in the coordinates $(x_i,x_j)$:\n$A=(1,0)$, $F=(0,1)$, all consecutive areas $=1$',fontsize=9)
    ax[1].text(0.97,0.03,'$d_i=%s,\\ d_j=%s$\n$B_{ij}=\\alpha(d_i-1)-1=%s>0$\n$B_{ji}=%s>0$'%(di,dj,bij,bji),transform=ax[1].transAxes,ha='right',va='bottom',fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(FIG,'fig7_twenty_vertex_proof.pdf')); plt.close(fig)
def fig8():
    d=json.load(open(os.path.join(DATA,'pyramid_check_out.json')))
    fig,ax=plt.subplots(1,2,figsize=(9.6,3.9))
    ex=lambda v: max(v,key=lambda x:abs(x-0.25))
    pred=[ex(r[3]) for r in d['formula_rows']]; got=[ex(r[2]) for r in d['formula_rows']]
    ax[0].scatter(pred,got,color='tab:blue',s=25); lo=min(pred+got); hi=max(pred+got)
    ax[0].plot([lo,hi],[lo,hi],color='0.4',lw=1); ax[0].set_xscale('symlog',linthresh=1); ax[0].set_yscale('symlog',linthresh=1)
    ax[0].set_xlabel('predicted $\\frac{1}{4}+(K_B-\\frac{1}{4})/\\sigma$'); ax[0].set_ylabel('computed (eigenvalue $\\neq1/4$)')
    ax[0].set_title('curvature operator of a pyramid over a pentagon,\n12 random points (max deviation %.1e)'%d['max_dev'],fontsize=9)
    qb=[(min(float(F(r[1])),2.0) if r[1]!='None' else 2.0) for r in d['min_rule']]; qp=[float(F(r[2])) for r in d['min_rule']]
    ax[1].scatter(qb,qp,color='tab:orange',s=25); xs=np.linspace(1,2,50); ax[1].plot(xs,np.minimum(xs,1.5),color='0.4',lw=1)
    ax[1].set_xlabel('$q^*$ of the base (2.0: bounded or $>3/2$ plotted at 2)'); ax[1].set_ylabel('$q^*$ of the pyramid (exact)')
    ax[1].set_title('$q^*(\\mathrm{pyramid})=\\min(q^*(B),3/2)$, 30 random bases',fontsize=9)
    fig.tight_layout(); fig.savefig(os.path.join(FIG,'fig8_pyramid.pdf')); plt.close(fig)
def fig9():
    d=json.load(open(os.path.join(DATA,'totalcurv_out.json')))
    fig,ax=plt.subplots(1,1,figsize=(5.2,3.4)); ns=[v['n'] for v in d.values()]
    xs=np.arange(min(ns),max(ns)+1); ax.plot(xs,(4-xs)*np.pi/2,'-',color='0.55',label='$(4-n)\\pi/2$')
    reg=[k for k in d if not k.startswith('irregular')]; irr=[k for k in d if k.startswith('irregular')]
    ax.plot([d[k]['n'] for k in reg],[d[k]['rows'][-1][1] for k in reg],'x',color='tab:red',ms=9,label='numerical $\\int K\\,dA$, regular polygon')
    ax.plot([d[k]['n'] for k in irr],[d[k]['rows'][-1][1] for k in irr],'+',color='tab:blue',ms=11,label='numerical, irregular polygon')
    ax.set_xlabel('number $n$ of vertices of the polygon'); ax.set_ylabel('total curvature'); ax.set_xticks(xs); ax.legend(frameon=False,fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(FIG,'fig9_total_curvature.pdf')); plt.close(fig)
def fig10():
    a=np.linspace(0.02,0.48,200); b=0.3
    fig,ax=plt.subplots(1,1,figsize=(5.2,3.4))
    ax.plot(a,a*(1-a-b),label='area at $v_{ab}$: $\\lambda_a(1-\\lambda_a-\\lambda_b)$'); ax.plot(a,b*(1-a-b),label='area at $v_{ba}$: $\\lambda_b(1-\\lambda_a-\\lambda_b)$')
    ax.axvline(b,color='0.6',lw=1,ls=':'); ax.set_xlabel('$\\lambda_a$  (with $\\lambda_b=0.3$)'); ax.set_ylabel('doubled area of consecutive triangle')
    ax.legend(frameon=False,fontsize=8); fig.tight_layout(); fig.savefig(os.path.join(FIG,'fig10_unequal_cuts.pdf')); plt.close(fig)
if __name__=="__main__":
    fig7(); fig8(); fig9(); fig10(); print("figures 7-10 built")
