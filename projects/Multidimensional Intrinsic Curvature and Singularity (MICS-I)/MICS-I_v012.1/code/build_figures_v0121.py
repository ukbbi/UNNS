"""MICS-I version 012.1: figures 2, 3, 8, 9 drawn from the exact threshold formula and verified data (figures 1, 4-7 are those of version 012)."""
import os,sys,json,itertools; sys.path.insert(0,'.'); os.chdir(os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from fractions import Fraction as F
import dep_theory as T, thresh as TH, weightwit as WW
plt.rcParams.update({'font.size':9,'pdf.fonttype':42})
os.makedirs('../figures',exist_ok=True)
# ---- Figure 2: exact q* against the lower bound 1+1/(2A) and the bound beta, all sorted triples with entries <=10
trip=[(a,b,c) for a in range(1,11) for b in range(a,11) for c in range(b,11)]
rows=[(float(TH.q_star(t)),float(T.beta_star(t)),max(t),t) for t in trip]
fig,ax=plt.subplots(figsize=(8.6,3.9))
Aa=np.arange(1,11); ax.plot(Aa,1+1/(2*Aa),'-',color='#555',lw=1,label='$1+\\frac{1}{2A}$ (proved lower bound)')
eq=[(r[2]+(.12*((i%5)-2)/2)*0+0,r[0]) for i,r in enumerate(rows)]
import random; rnd=random.Random(3)
def jit(): return rnd.uniform(-.28,.28)
same=[(r[2]+jit(),r[0]) for r in rows if abs(r[0]-r[1])<1e-12]
diff=[r for r in rows if abs(r[0]-r[1])>1e-12]
ax.plot([x for x,_ in same],[y for _,y in same],'o',ms=3.2,color='#4a7ebb',label='exact $q^*=\\beta(d)$')
ax.plot([r[2]+jit() for r in diff],[r[0] for r in diff],'s',ms=5.2,color='#c0392b',label='exact $q^*<\\beta(d)$ (14 triples)')
ax.plot([r[2]+jit() for r in diff],[r[1] for r in diff],'x',ms=4.5,color='#c0392b',alpha=.7,label='$\\beta(d)$ for those triples')
ax.annotate('$d=(2,3,6)$: $11/10<7/6$',xy=(6,1.1),xytext=(6.6,1.30),fontsize=8,arrowprops=dict(arrowstyle='-',lw=.7))
ax.axhline(1,color='k',lw=.8); ax.axhline(1.5,color='gray',lw=.8,ls=':'); ax.set_ylim(.99,1.53); ax.set_xlim(.4,10.6)
ax.set_xlabel('$A=\\max_i d_i$'); ax.set_ylabel('$q^*$'); ax.legend(loc='upper right',fontsize=8)
fig.savefig('../figures/fig2.pdf',bbox_inches='tight'); plt.close(fig)
# ---- Figure 3: exact approach to the integrability boundary
fig,ax=plt.subplots(figsize=(6.3,3.6))
Ms=list(range(1,41)); ax.plot(Ms,[float(TH.q_star((1,1,M))) for M in Ms],'o',ms=3.6,color='#4a7ebb',label='$q^*$ of $d=(1,1,M)$ (exact formula)')
xs=np.linspace(1,40,300); ax.plot(xs,1+1/(2*xs),'-',color='#c0392b',lw=1,label='$1+\\frac{1}{2M}$')
em={}
for l in open('../data/dep_exact_runs.jsonl'):
    j=json.loads(l)
    if j['d'][:2]==[1,1]: em[j['d'][2]]=float(F(j['q_star']))
ax.plot(list(em),[em[k] for k in em],'s',mfc='none',ms=6,color='#222',label='frozen evaluator ($M=3,\\dots,6$)')
ax.axhline(1,color='k',lw=.9); ax.text(40,0.978,'$q^*=1$',ha='right',fontsize=8)
ax.set_xlabel('$M$'); ax.set_ylabel('$q^*$'); ax.set_ylim(.97,1.55); ax.legend(fontsize=8)
fig.savefig('../figures/fig3.pdf',bbox_inches='tight'); plt.close(fig)
# ---- Figure 8: level polytope of d=(2,3,6): chart m=0, signs b=(2,3,-6,+1); the ratio V/rho and the witness vertex
a=[F(2),F(3),F(6),F(1)]; b=[a[0],a[1],-a[2],a[3]]; m=0
diag,mixed=TH.candidates(b,m)
def ratio(L1,L2):
    L3=6*L2-2-3*L1
    if not (0<=L3<=1): return np.nan
    L=[F(1),F(L1).limit_denominator(10**6),F(L2).limit_denominator(10**6),F(L3).limit_denominator(10**6)]
    rho,V=TH.rho_V(L,diag,mixed)
    return float(V/rho) if rho>0 else np.nan
g1=np.linspace(0,1,361); G=np.array([[ratio(x,y) for x in g1] for y in g1])
fig,ax=plt.subplots(figsize=(6.2,3.8))
im=ax.imshow(G,origin='lower',extent=[0,1,0,1],cmap='viridis_r',vmin=1.05,vmax=1.6,aspect='equal')
cb=fig.colorbar(im,ax=ax,fraction=.046,pad=.03); cb.set_label('$V(L)/\\rho(L)$')
verts=[v for v in TH.vertices(b,m)]
for v in verts:
    ax.plot(float(v[1]),float(v[2]),'o',ms=5,mfc='white',mec='k')
    rho,V=TH.rho_V(list(v),diag,mixed)
    lab=('%s'%(V/rho)) if rho>0 else 'no growth'
    ax.annotate(lab,(float(v[1]),float(v[2])),textcoords='offset points',xytext=((-52,-4) if float(v[1])>.9 else (6,-3)),fontsize=8,bbox=dict(boxstyle='round,pad=0.15',fc='white',ec='none',alpha=.85))
ax.set_xlim(-.06,1.06); ax.set_ylim(.25,1.06); ax.set_xlabel('$L_2$'); ax.set_ylabel('$L_3$')
ax.set_title('$d=(2,3,6)$, chart $m=1$, $b=(2,3,-6,1)$',fontsize=9)
fig.savefig('../figures/fig8.pdf',bbox_inches='tight'); plt.close(fig)
# ---- Figure 9: same count support, weights 1 versus (3,7,11,2,13,5,17,19)
fig,axs=plt.subplots(1,2,figsize=(9,3.4))
for ax,wts,ttl in ((axs[0],WW.UNIT,'unit weights: 8 words, regular'),(axs[1],WW.HEAVY,'natural weights 3,7,11,2,13,5,17,19: 77 words, $q^*=2$')):
    for (x,y,z),k in zip(WW.W,wts):
        px=x+0.28*z; py=y+0.28*z
        ax.scatter([px],[py],s=60+30*k,color='#4a7ebb' if z==0 else '#c0392b',alpha=.8,edgecolor='k',lw=.6)
        ax.text(px+.08,py+.12,str(k),fontsize=7)
    ax.set_title(ttl,fontsize=9); ax.set_xlabel('$x$ (+0.28 $z$)'); ax.set_ylabel('$y$ (+0.28 $z$)'); ax.set_xlim(-.4,2.9); ax.set_ylim(-.4,1.9)
fig.savefig('../figures/fig9.pdf',bbox_inches='tight'); plt.close(fig)
print('figures built')
