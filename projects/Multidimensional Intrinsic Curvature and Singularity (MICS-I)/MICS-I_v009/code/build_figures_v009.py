"""MICS-I version 009: figures, drawn from exact data produced by the code of this package or from the formulas of the theorems."""
import sys, os, json, itertools
from fractions import Fraction as Fr
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
import simplereg as SR, families as FM
FIG=os.path.join(HERE,'..','figures'); DATA=os.path.join(HERE,'..','data'); os.makedirs(FIG,exist_ok=True)
plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False})
def geometry(W):
    W=[tuple(Fr(x) for x in w) for w in W]; r=len(W[0]); F=SR.facets(W); fl=list(F); m=len(W)
    inc=[[f for f in fl if i in f] for i in range(m)]
    adj=[{j for j in range(m) if j!=i and len(set(inc[i])&set(inc[j]))==r-1} for i in range(m)]
    return W,F,fl,adj
def exit_heights(W):
    W,F,fl,adj=geometry(W); out=[]
    for f in sorted(fl,key=lambda f:(-len(f),f)):
        n,d=F[f]; nn=float(sum(x*x for x in n))**.5
        hs=[]
        for i in f:
            o=[j for j in adj[i] if j not in f][0]
            hs.append(float(sum(a*b for a,b in zip(n,W[o]))-d)/nn)
        out.append((len(f),hs))
    return out
def corner_coords(W):
    W,F,fl,adj=geometry(W); r=len(W[0]); vals=[]
    for v in range(len(W)):
        e=[[a-b for a,b in zip(W[j],W[v])] for j in sorted(adj[v])]
        A=[[e[i][c] for i in range(r)] for c in range(r)]
        for y in range(len(W)):
            if y!=v:
                for x in SR.solve(A,[a-b for a,b in zip(W[y],W[v])]):
                    if x!=0: vals.append(float(x))
    return vals
# ---- Figure 1: exit heights
reg=FM.truncated_simplex(3,[Fr(1,3)]*4); irr=FM.truncated_simplex(3,[Fr(1,3)]*3+[Fr(1,4)])
fig,ax=plt.subplots(1,2,figsize=(9,3.2),sharey=False)
for a,(W,t) in zip(ax,((reg,'equal cuts $1/3$: regular'),(irr,'one cut $1/4$: not regular'))):
    for k,(sz,hs) in enumerate(exit_heights(W)):
        a.scatter([k]*len(hs),hs,s=14,color='#1f4e79' if sz==6 else '#b8541c')
    a.set_title(t); a.set_xlabel('facet (hexagons blue, triangles orange)'); a.set_ylabel('exit height of its vertices')
    a.set_ylim(bottom=0)
plt.tight_layout(); plt.savefig(f'{FIG}/fig1_exit_heights.pdf'); plt.close()
# ---- Figure 2: corner coordinates
fig,ax=plt.subplots(1,2,figsize=(9,3.2),sharey=True)
for a,(W,t) in zip(ax,((reg,'equal cuts $1/3$'),(irr,'one cut $1/4$'))):
    vals=sorted(corner_coords(W)); a.hist(vals,bins=np.linspace(0,max(vals),60),color='#1f4e79')
    a.axvline(1,color='#b8541c',lw=1.5); a.set_title(t); a.set_xlabel('corner coordinate $n_i(y)>0$'); a.set_yscale('log')
ax[0].set_ylabel('count (all vertices, all corners)')
plt.tight_layout(); plt.savefig(f'{FIG}/fig2_corner_coordinates.pdf'); plt.close()
# ---- Figure 3: q* distribution over the 537 classes
g=json.load(open(f'{DATA}/gridcensus_out.json')); qd=g['q_distribution']
keys=sorted(qd,key=lambda s:Fr(s)); fig,ax=plt.subplots(figsize=(8,3.2))
ax.bar(range(len(keys)),[qd[k] for k in keys],color='#1f4e79'); ax.set_xticks(range(len(keys))); ax.set_xticklabels(keys,rotation=60)
ax.set_xlabel('exact tail exponent $q^*$ of the singular classes'); ax.set_ylabel('number of classes')
ax.text(0.98,0.9,'535 singular (non-simple) classes\n2 simple classes: bounded, $q^*=\\infty$',transform=ax.transAxes,ha='right',va='top')
plt.tight_layout(); plt.savefig(f'{FIG}/fig3_q_distribution.pdf'); plt.close()
# ---- Figure 4: maximal slope by example (exact)
rows=json.load(open(f'{DATA}/exactcurv_out.json'))+json.load(open(f'{DATA}/nonsimple_out.json'))+json.load(open(f'{DATA}/rank4_a.json'))
seen=set(); R=[]
for r in rows:
    if r['name'] in seen or 'weights' in r['name'] or 'weighted' in r['name']: continue
    seen.add(r['name']); mx=r['max_rho']; R.append((r['name'],0.0 if mx in ('None','0') else float(Fr(mx)),r['simple'],r['positive_rays']))
R.sort(key=lambda t:(t[1],t[0]))
fig,ax=plt.subplots(figsize=(8,0.28*len(R)+1.2))
cols=['#1f4e79' if (s and v==0) else ('#b8541c' if s else '#6b6b6b') for _,v,s,_ in R]
ax.barh(range(len(R)),[max(v,0.0) for _,v,_,_ in R],color=cols); ax.set_yticks(range(len(R))); ax.set_yticklabels([n for n,_,_,_ in R],fontsize=7)
for i,(n,v,s,p) in enumerate(R): ax.text(v+0.01,i,('%.3g'%v)+f'  ({p} positive rays)',va='center',fontsize=7)
ax.set_xlabel('largest curvature slope $\\rho$ over all critical rays (0: bounded)'); ax.set_xlim(0,1.5)
plt.tight_layout(); plt.savefig(f'{FIG}/fig4_max_slope.pdf'); plt.close()
# ---- Figure 5: corner coordinates of equal-cut truncated simplices (Theorem 9.6)
lam=np.linspace(0.02,0.48,200)
fig,ax=plt.subplots(figsize=(6,3.2))
ax.plot(lam,(1-lam)/(1-2*lam),label='$n_0=(1-\\lambda)/(1-2\\lambda)$'); ax.plot(lam,(1-lam)/lam,label='$n_k=(1-\\lambda)/\\lambda$')
ax.axhline(1,color='#b8541c'); ax.set_ylim(0,8); ax.set_xlabel('cut $\\lambda$'); ax.set_ylabel('corner coordinate'); ax.legend(frameon=False)
ax.text(0.03,1.15,'forbidden gap $(0,1)$: no coordinate below',fontsize=7,color='#b8541c')
plt.tight_layout(); plt.savefig(f'{FIG}/fig5_truncated_simplex.pdf'); plt.close()
# ---- Figure 6: twenty-vertex search
d=json.load(open(os.path.join(DATA,'search20_residuals_60.json'))); d.sort()
fig,ax=plt.subplots(figsize=(6.5,3.2))
for k,(c,ok) in enumerate(d): ax.scatter(k,c,s=14,color='#1f4e79' if ok else '#b8541c')
ax.axhline(1e-6,color='k',lw=0.8); ax.set_yscale('log'); ax.text(1,1.6e-6,'solution threshold $10^{-6}$',fontsize=7)
ax.set_xlabel('start (sorted by final residual)'); ax.set_ylabel('equal-area residual of the six heptagons')
ax.set_title('blue: combinatorial type kept; orange: left the type (degenerate)',fontsize=8)
plt.tight_layout(); plt.savefig(f'{FIG}/fig6_search20.pdf'); plt.close()
print("figures done")
