import json, math, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from collections import Counter
from math import gcd
sys.path.insert(0,'.')
plt.rcParams.update({'font.size':9,'axes.grid':True,'grid.alpha':.25,'figure.dpi':150})
OUT='../figures/'
seeds=[tuple(map(int,l.split())) for l in open('oddpairs_4e8.txt')]
P=json.load(open('partner_4e8.json'))
# Fig 1: seeds scatter
fig,ax=plt.subplots(figsize=(4.6,3.6))
for l,c,mk in ((3,'#1f5f8b','o'),(5,'#c0392b','D')):
    pts=[(x,y) for x,y,L in seeds if L==l]
    ax.scatter([math.log10(x) for x,y in pts],[math.log10(y) for x,y in pts],s=14 if l==3 else 40,c=c,marker=mk,label=r'$\ell=%d$ (%d pairs)'%(l,len(pts)),zorder=3)
ax.plot([0,9],[0,9],'k:',lw=.8); ax.axhline(math.log10(4e8),color='gray',lw=.8,ls='--')
ax.set_xlabel(r'$\log_{10}x$'); ax.set_ylabel(r'$\log_{10}y$'); ax.legend(loc='lower right'); ax.set_title(r'Pairs with $r_y/r_x\in \mathrm{Q}^{\ell}$, $y\leq4\cdot10^8$')
fig.tight_layout(); fig.savefig(OUT+'fig1_seeds.pdf'); plt.close()
# Fig 2: cumulative counts
ys=np.sort([y for x,y,L in seeds if L==3]); Ns=np.logspace(2,8.6,60)
cum=[np.searchsorted(ys,N,side='right') for N in Ns]
fig,ax=plt.subplots(figsize=(4.6,3.4))
ax.loglog(Ns,np.maximum(cum,0.8),'o-',ms=3,color='#1f5f8b')
ax.set_xlabel(r'label bound $N$'); ax.set_ylabel(r'number of cube-ratio pairs with $y\leq N$')
ax.set_title('Cumulative cube-ratio pairs'); fig.tight_layout(); fig.savefig(OUT+'fig2_cumulative.pdf'); plt.close()
# Fig 3: partner reach
sx=[];px=[]
for r in P['searches']:
    for (pr,comp) in r.get('completions',[]):
        sx.append(max(r['x'],r['y'])); px.append(max(pr))
fig,ax=plt.subplots(figsize=(4.4,3.6))
ax.scatter(np.log10(sx),np.log10(px),s=18,c='#1f5f8b',zorder=3)
ax.plot([0,10],[0,10],'k:',lw=.8); ax.axhline(math.log10(4e8),color='gray',ls='--',lw=.8); ax.axvline(math.log10(4e8),color='gray',ls='--',lw=.8)
ax.set_xlabel(r'$\log_{10}$ (largest seed label)'); ax.set_ylabel(r'$\log_{10}$ (largest partner label)')
ax.set_title('Partner pairs found without a height bound'); fig.tight_layout(); fig.savefig(OUT+'fig3_partner_reach.pdf'); plt.close()
# Fig 4: partner exponent table
cnt=Counter(); ne=Counter()
for r in P['searches']:
    k=(r['g'],r['h']); cnt[k]+=1
    if r['orbit']: ne[k]+=len(r['orbit'])
ks=sorted(cnt,key=lambda k:(k[0],k[1]))
fig,ax=plt.subplots(figsize=(6.2,3.3))
xs=np.arange(len(ks)); ax.bar(xs-.2,[cnt[k] for k in ks],.4,label='searches',color='#9db8cc'); ax.bar(xs+.2,[ne[k] for k in ks],.4,label='partner pairs found',color='#1f5f8b')
ax.set_xticks(xs); ax.set_xticklabels(['(%d,%d)'%k for k in ks],rotation=60); ax.set_xlabel('(content of seed, content of partner)'); ax.set_yscale('symlog'); ax.legend()
ax.set_title('Partner searches by exponent pair'); fig.tight_layout(); fig.savefig(OUT+'fig4_exponents.pdf'); plt.close()
# Fig 5: failure types
import subprocess
fail=Counter()
for line in open('diagnose_out.txt'):
    line=line.strip()
    if "'C: " in line:
        parts=line.split("'C: ")[1].split(", 'D: ")
        c=parts[0].strip("')\"") ; d=parts[1].strip("')\"")
        for s in (c,d):
            fail['odd positive exponent' if s.startswith('odd') else 'consecutive-integer test fails'] +=1
fig,ax=plt.subplots(figsize=(4.2,3.0))
ax.bar(list(fail),[fail[k] for k in fail],color=['#1f5f8b','#c0392b'][:len(fail)])
ax.set_ylabel('vertices $C$, $D$ (46 completions $\\times$ 2)'); ax.set_title('Why completions fail'); plt.setp(ax.get_xticklabels(),rotation=15)
fig.tight_layout(); fig.savefig(OUT+'fig5_failures.pdf'); plt.close()
json.dump(fail,open('fail_counts.json','w'))
# Fig 6: rational vs integer
rc=json.load(open('ratcount.json'))
fig,ax=plt.subplots(figsize=(4.6,3.5))
ax.loglog([rc[k][0] for k in rc],[rc[k][1] for k in rc],'o-',color='#c0392b',label=r'rational labels $m/n$, $m\leq M$')
ax.loglog([15000,30000],[5,8],'s-',color='#1f5f8b',label=r'integer labels $\leq N$')
ax.set_xlabel('number of labels'); ax.set_ylabel('four-label sum relations'); ax.legend(); ax.set_title('Rational versus integer labels')
fig.tight_layout(); fig.savefig(OUT+'fig6_rational_vs_integer.pdf'); plt.close()
# Fig 7: hexagons H_t
fig,axs=plt.subplots(1,3,figsize=(7.4,2.6))
for ax,(Pp,Qq) in zip(axs,((3,2),(2,1),(3,1))):
    t=Pp/Qq; U=np.array([1,0]); V=np.array([0,1.]) ; M=np.array([[1,0],[0,1]])
    # normal form H_t: (0,0),(1,0),(1+t,1),(1+t,1+1/t),(1,1+1/t),(0,1)
    pts=np.array([(0,0),(1,0),(1+t,1),(1+t,1+1/t),(1,1+1/t),(0,1)])
    q=np.vstack([pts,pts[0]]); ax.plot(q[:,0],q[:,1],'-',color='#1f5f8b')
    for n,(x,y) in zip('ABCDEF',pts): ax.text(x+.05,y+.05,n,fontsize=9)
    ax.plot(*zip(pts[0],pts[5]),'-',color='#c0392b',lw=2); ax.plot(*zip(pts[1],pts[4]),'--',color='#c0392b',lw=2)
    ax.set_aspect('equal'); ax.set_title(r'$H_t$, $t=%d/%d$ ($P=%d,Q=%d$)'%(Pp,Qq,Pp,Qq),fontsize=8); ax.set_xticks([]); ax.set_yticks([])
fig.suptitle('Edge $FA$ (length $P$) and parallel diagonal $BE$ (length $P+Q$)',fontsize=8); fig.tight_layout(); fig.savefig(OUT+'fig7_hexagons.pdf'); plt.close()
# Fig 8: cardinality
V=np.arange(10,40)
fig,ax=plt.subplots(figsize=(4.6,3.4))
ax.plot(V,(V/2+14)/4,'-',color='#c0392b',label=r'$f_3\geq(V/2+14)/4$')
ax.plot(V,V/3,'-',color='#1f5f8b',label=r'$f_3\leq V/3$')
Ve=[v for v in V if v%2==0]
ok=[(v,f) for v in Ve for f in range(0,v) if f<=v/3 and 4*f>=v/2+14]
ax.scatter([v for v,f in ok],[f for v,f in ok],s=12,color='k',zorder=3,label='integer solutions ($V$ even)')
ax.axvline(18,color='gray',ls='--'); ax.set_xlabel('vertices $V$'); ax.set_ylabel('triangular faces $f_3$'); ax.legend(fontsize=7); ax.set_title('Counting bound for simple polytopes'); ax.set_ylim(0,14)
fig.tight_layout(); fig.savefig(OUT+'fig8_cardinality.pdf'); plt.close()
print("figures done")
