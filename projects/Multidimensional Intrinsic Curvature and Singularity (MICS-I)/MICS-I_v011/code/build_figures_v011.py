"""MICS-I version 011: figures 1-10 from the theorem formulas and the stored/exact data in data/."""
import sys, os, json, math
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import compose as K
FIG=os.path.join(HERE,'..','figures'); DATA=os.path.join(HERE,'..','data'); os.makedirs(FIG,exist_ok=True)
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
def save(f,n): f.savefig(os.path.join(FIG,'fig%d.pdf'%n),bbox_inches='tight'); plt.close(f)
def fig1():   # regularity classification a,b<=8
    fig,ax=plt.subplots(figsize=(6.2,5.2)); N=8; M=np.zeros((N,N))
    for a in range(1,N+1):
        for b in range(1,N+1):
            q=K.Qformula(a,b); M[b-1,a-1]=0 if q is None else float(q)
            ax.text(a-1,b-1,'B' if q is None else str(q),ha='center',va='center',fontsize=7,color='w' if q is None else 'k')
    cm=plt.cm.YlOrRd_r.copy(); cm.set_bad('#2a7f5b'); Mm=np.ma.masked_where(M==0,M)
    im=ax.imshow(Mm,origin='lower',cmap=cm,vmin=1,vmax=2); ax.set_xticks(range(N)); ax.set_xticklabels(range(1,N+1)); ax.set_yticks(range(N)); ax.set_yticklabels(range(1,N+1))
    ax.set_xlabel('$a$'); ax.set_ylabel('$b$'); ax.set_title('three-segment composition: B = bounded, else $q_*(a,b)$'); plt.colorbar(im,ax=ax,shrink=0.8,label='$q_*$'); save(fig,1)
def fig2():   # sector analysis
    fig,ax=plt.subplots(1,3,figsize=(9.8,3.2))
    for k,(a,b) in enumerate(((2,2),(2,3),(3,3))):
        ts=np.linspace(0.02,a/b-1e-3,600); rat=[]; 
        for t in ts:
            lv=[1,t,a-b*t]; S=sum(lv); M=max(lv); rho=S-2*M; C0=-1+(a-b)
            rat.append((sorted(lv)[0]+sorted(lv)[1])/2/rho if rho>1e-9 and C0!=0 else np.nan)
        ax[k].plot(ts,rat,'-'); ax[k].axhline(float(K.Qformula(a,b)),color='r',ls='--',lw=1); ax[k].set_ylim(1,4); ax[k].set_title('$(a,b)=(%d,%d)$, $q_*=%s$'%(a,b,K.Qformula(a,b)),fontsize=9); ax[k].set_xlabel('$t$  (ray $x=1,\\ y=-t$)')
    ax[0].set_ylabel('$V/\\rho$ along the ray'); save(fig,2)
def fig3():   # repetition law constants
    fig,ax=plt.subplots(figsize=(5.8,3.6)); ms=np.arange(1,9)
    for q,r,c in ((1.5,2,'tab:red'),(1.25,2,'tab:blue'),(2.0,2,'tab:green'),(1.5,3,'tab:purple')):
        ax.plot(ms,ms**(r/2-q),'o-',color=c,label='$q_*=%g$, $r=%d$'%(q,r))
    ax.set_xlabel('number of repeated blocks $m$'); ax.set_ylabel('$C_m/C=m^{r/2-q_*}$'); ax.legend(frameon=False,fontsize=8); ax.set_title('tail coefficient under repetition'); save(fig,3)
def fig4():   # first layer scaling
    d=json.load(open(os.path.join(DATA,'layer_scaling.json'))); fig,ax=plt.subplots(1,2,figsize=(9.6,3.6))
    for nm,rows in d.items():
        t=[r[0] for r in rows]; ax[0].plot(t,[r[1] for r in rows],'o-',label=nm.split(' (')[0] if 'pyramid' in nm else nm.replace('layer + ',''))
        if 'pyramid' not in nm: ax[1].semilogy(t,[max(abs(r[2]),1e-30) for r in rows],'o-',label=nm.replace('layer + ',''))
    ax[0].set_xlabel('$t$'); ax[0].set_ylabel('$\\varepsilon F$, $\\varepsilon=e^{-\\delta t}$'); ax[0].legend(frameon=False,fontsize=6); ax[0].set_title('$\\varepsilon F\\to$ constant')
    ax[1].set_xlabel('$t$'); ax[1].set_ylabel('$|F_{\\rm full}/F_{\\rm pyramid}-1|$'); ax[1].legend(frameon=False,fontsize=6); ax[1].set_title('decay $\\varepsilon^{\\gamma}$'); save(fig,4)
def fig5():   # block length truncated simplex rank 2 vs >=3
    fig,ax=plt.subplots(figsize=(6.4,3.8)); pairs=[(a,b) for b in range(2,10) for a in range(1,b) if math.gcd(a,b)==1]
    x=[a/(a+b) for a,b in pairs]
    ax.scatter(x,[min(a+b,2*b-a) for a,b in pairs],label='rank 2: $\\min(a+b,2b-a)$',s=24); ax.scatter(x,[a+b for a,b in pairs],marker='x',label='rank $\\geq3$: $a+b$',s=24,color='r')
    ax.set_xlabel('cut $\\lambda=a/(a+b)$'); ax.set_ylabel('minimal block length'); ax.legend(frameon=False,fontsize=8); ax.set_title('equal-cut truncated simplices'); save(fig,5)
def fig6():   # dichotomy hexagon
    fig,ax=plt.subplots(1,2,figsize=(9.2,3.8))
    A=K.three_segment(1,2); P=sorted(A)
    from scipy.spatial import ConvexHull
    H=ConvexHull(np.array(P,float)); V=[P[i] for i in H.vertices]
    for k,(pts,ttl) in enumerate(((P,'natural weighted support (all 8 sums)\n$q_*=\\infty$ (bounded)'),(V,'vertices of its hull, unit weights\n$q_*=2$'))):
        pa=np.array(pts,float); hv=np.array([P[i] for i in H.vertices],float); hv=np.vstack([hv,hv[:1]])
        ax[k].plot(hv[:,0],hv[:,1],'-',color='0.5'); ax[k].scatter(pa[:,0],pa[:,1],s=[60*float(A[p]) if k==0 else 40 for p in pts],color='tab:blue' if k==0 else 'tab:red')
        ax[k].set_aspect('equal'); ax[k].set_title(ttl,fontsize=9)
    save(fig,6)
def fig7():   # rank-3 data
    rows=json.load(open(os.path.join(DATA,'rank3_basis_plus.json'))); fig,ax=plt.subplots(figsize=(6.2,3.6))
    ax.bar(range(len(rows)),[float(F(r['q_star'])) for r in rows],color='tab:orange'); ax.set_xticks(range(len(rows))); ax.set_xticklabels([str(tuple(r['d'])) for r in rows],rotation=30)
    ax.axhline(1,color='k',lw=0.6); ax.set_ylabel('$q_*$'); ax.set_xlabel('extra direction $d$'); ax.set_title('rank 3: three unit segments $+$ one dependent segment'); save(fig,7)
def fig8():   # source 1
    import grammar as G
    L=(1,2,4,6); pr=G.product_words([[L[0],L[1],L[2]],[L[0],L[3]]]); ms=np.arange(1,8)
    fig,ax=plt.subplots(figsize=(5.8,3.6)); ax.semilogy(ms,[G.min_state_formula(pr,int(m))[0] for m in ms],'o-',label='unpadded grammar, block length 2'); ax.semilogy(ms,[1]*len(ms),'s-',label='padded by prefix $(1,1,2)$, block length 5')
    ax.set_xlabel('number of blocks $m$'); ax.set_ylabel('minimum starting state'); ax.legend(frameon=False,fontsize=8); ax.set_title('source cost versus block length'); save(fig,8)
def fig9():   # mechanisms diagram
    fig,ax=plt.subplots(figsize=(9.6,3.4)); ax.axis('off'); ax.set_xlim(0,10); ax.set_ylim(0,3.4)
    rows=[('affine equivalence, corresponding weights','preserves'),('repetition (natural weights)','preserves $q_*$, $k$; $C\\to m^{r/2-q_*}C$'),('direct product, factorized weights','$q_*=\\min$ of the factors'),('pyramidal rank lifting','creates singularity'),('overlapping segment directions','creates (three-segment) or removes (finite certificates)')]
    for i,(a,b) in enumerate(rows):
        y=3.0-i*0.65; ax.add_patch(FancyBboxPatch((0.1,y-0.22),4.6,0.5,boxstyle='round,pad=0.03',fc='#eef3fb',ec='0.4')); ax.text(2.4,y+0.03,a,ha='center',va='center',fontsize=8)
        ax.add_patch(FancyArrowPatch((4.8,y+0.03),(5.3,y+0.03),arrowstyle='->',mutation_scale=12)); ax.add_patch(FancyBboxPatch((5.4,y-0.22),4.4,0.5,boxstyle='round,pad=0.03',fc='#fbf1e6',ec='0.4')); ax.text(7.6,y+0.03,b,ha='center',va='center',fontsize=8)
    save(fig,9)
def fig10():  # square convolution certificates
    fig,ax=plt.subplots(figsize=(5.8,3.4)); d=json.load(open(os.path.join(DATA,'comp_checks.json')))['square']; labels=['$A_1$','$A_1\\circledast$square','$A_2$','$A_2\\circledast$square']; g=lambda s: 3.0 if s=='None' else float(F(s)); vals=[g(d['A1'][0]),g(d['A1'][1]),g(d['A2'][0]),g(d['A2'][1])]
    cols=['tab:red','tab:green','tab:red','tab:red']; ax.bar(range(4),vals,color=cols); ax.set_xticks(range(4)); ax.set_xticklabels(labels,fontsize=8); ax.set_ylabel('$q_*$ (bounded drawn at 3)')
    ax.set_title('finite certificates: convolution with the unit square'); save(fig,10)
if __name__=="__main__":
    for f in (fig1,fig2,fig3,fig4,fig5,fig6,fig7,fig8,fig9,fig10): f(); print(f.__name__,flush=True)
