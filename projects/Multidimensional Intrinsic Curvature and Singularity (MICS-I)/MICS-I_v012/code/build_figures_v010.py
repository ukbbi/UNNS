"""MICS-I version 010: figures 1-9, drawn from the grammar definitions, exact data in data/, and the formulas of the theorems."""
import sys, os, json, itertools, math
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import grammar as G, gen_check as GC, families as FM
FIG=os.path.join(HERE,'..','figures'); DATA=os.path.join(HERE,'..','data'); os.makedirs(FIG,exist_ok=True)
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
def save(f,n): f.savefig(os.path.join(FIG,'fig%d.pdf'%n),bbox_inches='tight'); plt.close(f)
def fig1():
    fig,ax=plt.subplots(figsize=(9.6,2.6)); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,2.6)
    boxes=[('integer steps\n$N\\to N(n+1)^2/n$\nadmissible iff $n\\mid N$',0.1),('block grammar\nwords of length $B$\nover an alphabet',2.6),('endpoint set\n$\\{\\sum w_{n_j}\\}$\nin $\\mathbf{Z}^r$',5.1),('exponential family\nFisher metric\ncurvature excess $F$',7.6)]
    for t,x in boxes:
        ax.add_patch(FancyBboxPatch((x,0.7),2.2,1.5,boxstyle='round,pad=0.05',fc='#eef3fb',ec='0.3')); ax.text(x+1.1,1.45,t,ha='center',va='center')
    for x in (2.35,4.85,7.35): ax.add_patch(FancyArrowPatch((x,1.45),(x+0.3,1.45),arrowstyle='->',mutation_scale=14,color='0.2'))
    for x,t in ((1.2,'Thm 10.10: minimum state'),(3.7,'Thms 10.12, 10.13: block length'),(6.2,'Lemma 10.4'),(8.7,'Thm 10.5, Props 10.6, 10.8')): ax.text(x,0.35,t,ha='center',fontsize=8,color='0.3')
    save(fig,1)
def fig2():
    L=[1,3,5,7]; pr=G.product_words([[1,3,5],[1,7]]); py=G.product_words([[1,3],[5,7]])+[(1,1)]
    fig=plt.figure(figsize=(9.6,4.2))
    for k,(nm,ws,tt) in enumerate((('prism',pr,'rule A: $\\{1,3,5\\}\\times\\{1,7\\}$\nsix endpoints, bounded, $q_*=\\infty$'),('pyramid',py,'rule B: $\\{1,3\\}\\times\\{5,7\\}\\cup\\{(1,1)\\}$\nfive endpoints, $q_*=3/2$, $k=1$'))):
        ax=fig.add_subplot(1,2,k+1,projection='3d'); P=np.array(GC.affine_coords(ws,L),float)
        ax.scatter(*P.T,s=40,color='tab:red' if k else 'tab:blue')
        from scipy.spatial import ConvexHull
        H=ConvexHull(P)
        for s in H.simplices:
            for a,b in itertools.combinations(s,2): ax.plot(*zip(P[a],P[b]),color='0.5',lw=0.8)
        ax.set_title(tt,fontsize=9); ax.set_xticks([]);ax.set_yticks([]);ax.set_zticks([])
    save(fig,2)
def fig3():
    fig,ax=plt.subplots(1,2,figsize=(9.6,3.6)); rs=np.arange(2,9)
    ax[0].plot(rs,[1]*len(rs),'o-',label='simplex'); ax[0].plot(rs,[2]*len(rs),'s-',label='simplex prism'); ax[0].plot(rs,rs,'^-',label='hypercube'); ax[0].plot(rs,[3]*len(rs),'d-',label='truncated simplex $(a,b)=(1,2)$')
    ax[0].set_xlabel('rank $r$'); ax[0].set_ylabel('block length $B$'); ax[0].legend(frameon=False,fontsize=8); ax[0].set_title('block length of the generated families')
    ax[1].semilogy(rs,[r+1 for r in rs],'o-',label='simplex $r+1$'); ax[1].semilogy(rs,[2*r for r in rs],'s-',label='prism $2r$'); ax[1].semilogy(rs,[2**r for r in rs],'^-',label='hypercube $2^r$'); ax[1].semilogy(rs,[r*(r+1) for r in rs],'d-',label='truncated $r(r+1)$')
    ax[1].set_xlabel('rank $r$'); ax[1].set_ylabel('distinct endpoints'); ax[1].legend(frameon=False,fontsize=8); ax[1].set_title('number of endpoints')
    save(fig,3)
def fig4():
    fig,ax=plt.subplots(1,3,figsize=(9.6,3.2))
    for k,(a,b) in enumerate(((1,2),(1,3),(2,3))):
        ws,L,B=GC.trunc_words(2,a,b); P=np.array(GC.affine_coords(ws,L),float)
        # affine image: barycentric (1-lam)e_i+lam e_j in the plane with multiplicity coordinates (c1,c2)
        from scipy.spatial import ConvexHull
        H=ConvexHull(P); v=H.vertices; ax[k].fill(P[v,0],P[v,1],alpha=0.25); ax[k].plot(*np.append(P[v],P[v][:1],axis=0).T,'-',color='0.3'); ax[k].scatter(*P.T,s=30,color='tab:red'); ax[k].set_aspect('equal')
        ax[k].set_title('$(a,b)=(%d,%d)$, $B=%d$, cut $\\lambda=%d/%d$'%(a,b,a+b,a,a+b),fontsize=9); ax[k].set_xticks([]);ax[k].set_yticks([])
    save(fig,4)
def fig5():
    tab=json.load(open(os.path.join(DATA,'block_tables.json')))['hexagons']
    fig,ax=plt.subplots(1,2,figsize=(9.6,3.8))
    Bs=[v['B'] for v in tab.values()]; pr=[int(k.split('/')[0])+2*int(k.split('/')[1]) for k in tab]
    ax[0].plot(pr,Bs,'o',label='exhaustive search'); ax[0].plot([0,20],[0,20],'-',color='0.4',label='$B=p+2q$'); ax[0].set_xlabel('$p+2q$ ($t=p/q\\geq1$ in lowest terms)'); ax[0].set_ylabel('$B(H_t)$'); ax[0].legend(frameon=False,fontsize=8); ax[0].set_title('block length of the hexagon $H_t$')
    # symmetry t <-> 1/t : cuts lambda and lambda' give the same B
    lam=np.array([q/(p+2*q) for p,q in [tuple(map(int,k.split('/'))) for k in tab]]); lamp=[(1-2*l)/(2-3*l) for l in lam]
    ax[1].scatter(lam,Bs,color='tab:blue',label='$\\lambda=q/(p+2q)$',s=22); ax[1].scatter(lamp,Bs,color='tab:red',marker='x',label="$\\lambda'=(1-2\\lambda)/(2-3\\lambda)$ ($t\\to1/t$)",s=22)
    ax[1].set_xlabel('cut parameter'); ax[1].set_ylabel('$B$'); ax[1].legend(frameon=False,fontsize=8); ax[1].set_title('cuts $\\lambda$ and $\\lambda\'$ give one hexagon class')
    save(fig,5)
def fig6():
    L=[1,3,5,7]; pr=G.product_words([[1,3,5],[1,7]]); ms=np.arange(1,9)
    fig,ax=plt.subplots(1,2,figsize=(9.6,3.6))
    Ns=[math.log10(G.min_state_formula(pr,int(m))[0]) for m in ms]; ax[0].plot(ms,Ns,'o-',label='formula (prism, labels 1,3,5,7)')
    ax[0].plot(ms[:3],[math.log10(G.min_state_brute(pr,int(m))) for m in ms[:3]],'x',color='tab:red',ms=9,label='exhaustive over all histories')
    ax[0].set_xlabel('number of blocks $m$'); ax[0].set_ylabel('$\\log_{10}N_{\\min}(m)$'); ax[0].legend(frameon=False,fontsize=8); ax[0].set_title('minimum starting state grows as $105^m$')
    gr={'(1,2),(2,1)':[(1,2),(2,1)],'(3,8),(8,3)':[(3,8),(8,3)],'(1,3),(3,1)':[(1,3),(3,1)],'(2,3),(3,2)':[(2,3),(3,2)]}
    for nm,ws in gr.items(): ax[1].plot(ms,[math.log10(G.min_state_formula(ws,int(m))[0]) for m in ms],'o-',label=nm)
    ax[1].set_xlabel('number of blocks $m$'); ax[1].legend(frameon=False,fontsize=8,title='words'); ax[1].set_title('constant iff every block multiplier is an integer')
    save(fig,6)
def fig7():
    import firstlayer_r as FLR, mics2_core as MC
    rows=[];names=[]
    for nm,W in FLR.cases().items():
        r=len(W[0]); u=tuple([0]*(r-1)+[-1]); hs=sorted(set(-w[-1] for w in W),reverse=True); d=hs[0]-hs[1]; C=MC.Config(W); rows.append((r,float(d),float(C.rho(u)),float(C.V(u)))); names.append(nm)
    fig,ax=plt.subplots(1,2,figsize=(9.6,3.8)); x=np.arange(len(rows))
    ax[0].bar(x-0.2,[r[1] for r in rows],0.4,label='gap $\\delta$'); ax[0].bar(x+0.2,[r[2] for r in rows],0.4,label='$\\rho(u)$ (exact)'); ax[0].set_xticks(x); ax[0].set_xticklabels(['r=%d'%r[0] for r in rows]); ax[0].legend(frameon=False,fontsize=8); ax[0].set_title('$\\rho(u)=\\delta$')
    ax[1].plot([r[0] for r in rows],[r[3]/r[2] for r in rows],'o',label='$V/\\rho$ (exact)'); xs=np.arange(3,6); ax[1].plot(xs,xs/2,'-',color='0.4',label='$r/2$'); ax[1].set_xlabel('rank $r$'); ax[1].legend(frameon=False,fontsize=8); ax[1].set_title('exponent $V/\\rho=r/2$')
    save(fig,7)
def fig8():
    import tailcheck, mpmath
    fig,ax=plt.subplots(figsize=(6.4,3.8)); ns=[10,20,40,80,160,320,640]
    for (C,k,q) in ((1,1,1.5),(3,2,2),(0.5,3,2.5)):
        ax.plot(ns,[float(tailcheck.ratio(mpmath.mpf(C),k,mpmath.mpf(q),mpmath.mpf(10)**n)) for n in ns],'o-',label='$k_B=%d$'%k)
    ax.axhline(1,color='0.4'); ax.set_xlabel('$\\log_{10}T$'); ax.set_ylabel('$\\mathrm{Vol}\\{F>T\\}\\,/\\,[(C_B/k_B)T^{-r/2}(\\log T)^{k}]$'); ax.legend(frameon=False,fontsize=8); ax.set_title('resonance constant $C_B/k_B$')
    save(fig,8)
def fig9():
    fig,ax=plt.subplots(figsize=(6.4,3.6))
    dims=[[1],[2],[1,1],[2,1],[3,1],[2,2],[1,1,1],[2,1,1],[1,1,1,1]]
    ax.bar(range(len(dims)),[len(d) for d in dims],color='tab:blue'); ax.set_xticks(range(len(dims))); ax.set_xticklabels([str(d).replace(' ','') for d in dims],rotation=45,fontsize=8)
    ax.set_ylabel('minimal block length'); ax.set_xlabel('dimensions $(d_1,\\dots,d_k)$'); ax.set_title('$B(\\Delta_{d_1}\\times\\cdots\\times\\Delta_{d_k})=k$')
    save(fig,9)
if __name__=="__main__":
    for f in (fig1,fig2,fig3,fig4,fig5,fig6,fig7,fig8,fig9): f(); print(f.__name__,flush=True)
