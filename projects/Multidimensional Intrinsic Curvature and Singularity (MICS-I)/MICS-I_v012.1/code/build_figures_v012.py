"""MICS-I version 012: figures drawn from theorem formulas and verified data."""
import os,sys,json; sys.path.insert(0,'.'); os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from fractions import Fraction as F
import dep_theory as T, explore3 as E
plt.rcParams.update({'font.size':9,'pdf.fonttype':42})
os.makedirs('../figures',exist_ok=True)
# ---- Figure 1: the commuting chain
fig,ax=plt.subplots(figsize=(9.4,4.4)); ax.axis('off'); ax.set_xlim(-1,101); ax.set_ylim(-3,52)
def box(x,y,w,h,t,fc):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.4',fc=fc,ec='#333',lw=1)); ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=8)
def arr(x1,y1,x2,y2,t='',tx=None,ty=None,col='#222',ls='-',ha='center'):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=11,lw=1.2,color=col,ls=ls))
    if t: ax.text(tx if tx is not None else (x1+x2)/2,ty if ty is not None else (y1+y2)/2+2.3,t,ha=ha,fontsize=7.3,color=col)
cA,cB,cC,cD='#e8f0fb','#eaf6ea','#fff3dc','#f9e5e5'
W=19.5
box(0,32,W,13,'legal histories\n$N\\mapsto N\\,(n{+}1)^2/n$,\n$n\\ |\\ N$; block grammar $\\Gamma$',cA)
box(27,32,W,13,'endpoints $x=\\sum w_{n_j}$,\nletter counts $c(x)$,\nweight $\\kappa(x)=\\#$words',cA)
box(54,32,W,13,'exponential family\n$Z(\\theta)=\\sum_x\\kappa(x)\\,e^{\\langle\\theta,x\\rangle}$',cB)
box(81,32,W,13,'metric and curvature\n$g=\\nabla^2\\log Z$, $T$, $\\mathrm{Rm}$,\nexcess $F$',cB)
box(81,5,W,13,'regime\nregular ($F$ bounded) or\nsingular ($q^*$, $k$, tail law)',cC)
box(54,5,W,13,'rays, levels $d_i$,\ncritical exponents $V/\\rho$,\nleading coefficients',cC)
box(27,5,W,13,'arithmetic constraints\nblock length, starting state,\naffine independence, height',cD)
box(0,5,W,13,'new legal rule or\nlabel set\n(rank raising)',cD)
arr(20.4,38.5,26.6,38.5,'Lemma',ty=41); arr(47.4,38.5,53.6,38.5,'sum',ty=41); arr(74.4,38.5,80.6,38.5,'Hessian',ty=41)
arr(90.7,31.5,90.7,18.5,'ray analysis',tx=92,ty=24.5,ha='left')
arr(80.6,11.5,74.4,11.5,'regime',ty=14); arr(53.6,11.5,47.4,11.5,'matching',ty=14)
arr(26.6,11.5,20.4,11.5,'feeds',ty=14); arr(9.7,18.5,9.7,31.5,'new histories',tx=11,ty=24.5,ha='left')
arr(36.7,31.5,36.7,18.5,'min block length,\nstarting state',tx=38,ty=23.5,ha='left',col='#a33',ls='--')
ax.text(50,49.5,'every arrow is a theorem or lemma of the register; dashed: arithmetic restricts the available count sets',ha='center',fontsize=8)
ax.text(50,-1.5,'$g$, $T$, $F$ are invariant under affine isomorphism with corresponding weights; the weights are data (the support alone does not decide)',ha='center',fontsize=7.6,color='#225')
fig.savefig('../figures/fig1.pdf',bbox_inches='tight'); plt.close(fig)
# ---- Figure 2: bound beta(d) for all sorted triples with entries <=5, with exact data
trip=[(a,b,c) for a in range(1,6) for b in range(a,6) for c in range(b,6)]
vals=sorted([(float(T.beta_star(t)),t) for t in trip])
exact={}
for l in open('../data/dep_exact_runs.jsonl'): j=json.loads(l); exact[tuple(sorted(j['d']))]=float(F(j['q_star']))
for d,v in {(1,1,1):1.5,(1,1,2):1.25,(1,2,2):1.5,(2,2,2):1.25,(1,2,3):1.25,(2,3,4):7/6}.items(): exact[d]=v
fig,ax=plt.subplots(figsize=(8.6,3.5))
xs=range(len(vals)); ax.plot(xs,[v for v,_ in vals],'o',ms=3.5,color='#4a7ebb',label='bound $\\beta(d)$ (triple and pair tubes)')
cr=[(i,float(T.ray_bound(t))) for i,(v,t) in enumerate(vals) if abs(float(T.ray_bound(t))-v)>1e-9]
ax.plot([i for i,_ in cr],[y for _,y in cr],'x',ms=5,color='#555',label='triple bound alone, where larger')
ex=[(i,exact[t]) for i,(v,t) in enumerate(vals) if t in exact]
ax.plot([i for i,_ in ex],[y for _,y in ex],'s',ms=6,mfc='none',color='#c0392b',label='exact $q^*$ (frozen evaluator)')
ax.axhline(1,color='k',lw=.8); ax.axhline(1.5,color='gray',lw=.8,ls=':'); ax.set_ylim(.95,1.56)
ax.set_xlabel('triples $d_1\\leq d_2\\leq d_3\\leq5$, sorted by the bound'); ax.set_ylabel('$q^*$'); ax.legend(loc='upper left',fontsize=8)
ax.text(len(vals)-1,1.007,'$q^*=1$ (strict lower bound)',ha='right',fontsize=8); ax.text(len(vals)-1,1.51,'$3/2$',ha='right',fontsize=8)
fig.savefig('../figures/fig2.pdf',bbox_inches='tight'); plt.close(fig)
# ---- Figure 3: approach to the integrability boundary
fig,ax=plt.subplots(figsize=(6.3,3.6))
Ms=list(range(1,13)); ax.plot(Ms,[1+1/(2*M) for M in Ms],'-',color='#4a7ebb',label='$1+\\frac{1}{2M}$ (upper bound, Theorem 12.8)')
em={1:1.5,2:1.25}
for l in open('../data/dep_exact_runs.jsonl'):
    j=json.loads(l)
    if j['d'][:2]==[1,1]: em[j['d'][2]]=float(F(j['q_star']))
ax.plot(list(em),[em[k] for k in em],'s',mfc='none',ms=6,color='#c0392b',label='exact $q^*$, $d=(1,1,M)$')
ax.axhline(1,color='k',lw=.9); ax.text(12,1.012,'$q^*=1$',ha='right',fontsize=8)
ax.set_xlabel('$M$'); ax.set_ylabel('$q^*$'); ax.set_ylim(.97,1.55); ax.legend(fontsize=8)
fig.savefig('../figures/fig3.pdf',bbox_inches='tight'); plt.close(fig)
# ---- Figure 4: tube asymptotics
fig,axs=plt.subplots(1,2,figsize=(8.6,3.2))
for (d,i,j,k,z,lab) in (((1,1,2),0,1,2,-1,'$d=(1,1,2)$'),((1,2,3),1,0,2,-1,'$d=(1,2,3)$')):
    rows=T.tube_test(d,i,j,k,z,ts=(4,6,8,10,14,20,30,40),dps=80)
    axs[0].plot([r[0] for r in rows],[r[1] for r in rows],'o-',ms=3,label=lab); axs[1].plot([r[0] for r in rows],[r[2] for r in rows],'o-',ms=3,label=lab)
axs[0].axhline(1/36,color='k',ls=':',lw=.8); axs[0].set_xlabel('$t$'); axs[0].set_ylabel('$|K_{ij}|e^{-t}$'); axs[0].legend(fontsize=8); axs[0].text(30,1/36+0.0006,'$1/36$',fontsize=8)
axs[1].set_xlabel('$t$'); axs[1].set_ylabel('$e^{Vt}\\sqrt{\\mathrm{det}\\,g}$'); axs[1].legend(fontsize=8)
fig.tight_layout(); fig.savefig('../figures/fig4.pdf',bbox_inches='tight'); plt.close(fig)
# ---- Figure 5: same letters, same block length: regular (1,2,0) and singular (1,1,1)
fig,axs=plt.subplots(1,2,figsize=(8.6,3.6))
for ax,d,ttl in ((axs[0],(1,2,0),'$d=(1,2,0)$: regular'),(axs[1],(1,1,1),'$d=(1,1,1)$: $q^*=3/2$')):
    A=E.basis_plus(d); 
    for p,w in A.items():
        x=p[0]+0.42*p[2]; y=p[1]+0.28*p[2]; ax.scatter([x],[y],s=34*float(w),color='#4a7ebb' if d[1]==2 else '#c0392b',alpha=.85,zorder=3)
    ax.set_title(ttl+' ($%d$ points)'%len(A),fontsize=9); ax.set_aspect('equal'); ax.grid(alpha=.3); ax.set_xlabel('$c_1+0.42c_3$'); ax.set_ylabel('$c_2+0.28c_3$')
fig.tight_layout(); fig.savefig('../figures/fig5.pdf',bbox_inches='tight'); plt.close(fig)
print('ok')
