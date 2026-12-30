from pathlib import Path
import re,json,html,io
from fractions import Fraction as F
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pymupdf as fitz
R=Path(__file__).resolve().parent;Q=R/'code';D=R/'figures';D.mkdir(exist_ok=True)
blue='#215980';gold='#a66e27';dark='#20364b';muted='#567083';grid='#d7e1e7'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'text.color':dark,'axes.labelcolor':dark,'axes.edgecolor':muted,'xtick.color':dark,'ytick.color':dark,'figure.facecolor':'white','axes.titleweight':'bold'})
def data(n):return json.loads((Q/n).read_text())
def save(n,fig):
 for ext in ('pdf','png'):fig.savefig(D/f'{n}.{ext}',dpi=240,bbox_inches='tight',pad_inches=.10)
 plt.close(fig)
# 1 Certificate counts
fig,ax=plt.subplots(figsize=(6.4,2.35));names=['Previously classified (12)','Remaining from v005 (52)'];a=[10,32];b=[2,20];ax.barh([0,1],a,color=blue,label='Raw support absent');ax.barh([0,1],b,left=a,color=gold,label='Unique support direction');ax.set_yticks([0,1],names);ax.invert_yaxis();ax.set_xlim(0,58);ax.set_xlabel('Number of configurations');ax.legend(loc='upper center',bbox_to_anchor=(.5,-.55),ncol=2,frameon=False,fontsize=8)
for i,x,y in zip(range(2),a,b):ax.text(x/2,i,str(x),color='white',ha='center',va='center',weight='bold');ax.text(x+y/2,i,str(y),color='white',ha='center',va='center',weight='bold')
fig.tight_layout();save('multiplicity',fig)
# 2 largest near-one cases
records=data('multiplicity64.json')['results'][-4:];fig,ax=plt.subplots(figsize=(6.4,2.25));labels=[]
for i,e in enumerate(records):
 l=float(F(e['witness']['q_upper'])-1);h=float(F(e['raw_q'][0])-1);ax.plot([l,h],[i,i],color=grid,lw=3,zorder=1);ax.scatter(l,i,c=blue,s=44,zorder=2,label='Certified upper bound' if i==0 else None);ax.scatter(h,i,c=gold,s=44,marker='D',zorder=2,label='Minimum raw candidate' if i==0 else None);labels.append(f"{len(e['labels'])} labels  /  {e['witness']['q_upper']} vs {e['raw_q'][0]}")
ax.set_yticks(range(4),labels);ax.invert_yaxis();ax.set_xlabel('q − 1');ax.set_xlim(0,.13);ax.grid(axis='x',color=grid,alpha=.5);ax.legend(loc='lower center',bbox_to_anchor=(.5,1.04),ncol=2,fontsize=8,frameon=False);fig.tight_layout();save('gaps',fig)
# 3 global orbits: theoretical x bound and actual pairs
O=sorted(data('known_orbits.json'),key=lambda x:F(x['ratio']).numerator);fig,ax=plt.subplots(figsize=(6.4,3.0));
for i,e in enumerate(O):
 q=F(e['ratio']);a=q.numerator;ends=sorted(x for x,y in e['pairs']);ax.plot([ends[0],a],[i,i],lw=1.3,color=grid);ax.scatter(ends,[i,i],s=24,color=blue,zorder=3);ax.scatter(a,i,s=27,marker='|',color=gold,zorder=3)
ax.set_xscale('log');ax.set_yticks(range(len(O)),[e['ratio'] for e in O],fontsize=8);ax.invert_yaxis();ax.set_xlabel('Smaller label x (log scale)');ax.grid(axis='x',color=grid,alpha=.6);ax.scatter([],[],color=blue,label='Both actual pairs');ax.scatter([],[],marker='|',color=gold,label='Arithmetic bound a');ax.legend(frameon=False,fontsize=8,loc='upper right');fig.tight_layout();save('orbit',fig)
# 4 exact census filter
fig,ax=plt.subplots(figsize=(6.4,2.1));labels=['Rational products','First-residue collision pairs','Second-residue distinct matches','Exact solutions'];v=[112507500,2946781,5,5];ax.barh(range(4),v,color=[blue,blue,gold,gold],height=.58);ax.set_xscale('log');ax.set_xlim(1,1e9);ax.set_yticks(range(4),labels);ax.invert_yaxis();ax.set_xlabel('Count (log scale)')
for i,x in enumerate(v):ax.text(x*1.15,i,f'{x:,}',va='center',fontsize=9,weight='bold')
fig.tight_layout();save('sieve',fig)
#5 pool ratios
fig,ax=plt.subplots(figsize=(6.4,2.1));v=[59340,1127251];ax.barh([0,1],v,color=[muted,blue],height=.54);ax.set_yticks([0,1],['Primes ≤29  •  345 labels','Primes ≤47  •  1502 labels']);ax.invert_yaxis();ax.set_xlim(0,1.42e6);ax.set_xlabel('Pair ratios')
for i,x in enumerate(v):ax.text(x+22000,i,f'{x:,}',va='center',weight='bold');
ax.set_xticks([0,500000,1000000]);ax.set_xticklabels(['0','0.5M','1.0M']);fig.tight_layout();save('pools',fig)
#6 face exact limit
L=data('face_limit.json')['values'];x=np.array([float(F(e['off_mass'])) for e in L]);y=np.array([abs(float(F(e['K']))) for e in L]);fig,ax=plt.subplots(figsize=(6.4,2.1));xx=np.geomspace(1e-4,.5,200);ax.loglog(xx,xx/(4*(1-xx)),color=blue,lw=1.6);ax.loglog(x,y,'o',color=gold,label='Exact rational check');ax.set_xlabel('Off-face probability ε');ax.set_ylabel('Absolute tangent curvature');ax.grid(which='major',color=grid,alpha=.8);ax.legend(frameon=False,fontsize=8);fig.tight_layout();save('face',fig)
#7 quotient candidate
QX=data('regular_extensions.json')['report'];fig,ax=plt.subplots(figsize=(6.4,2.45));labs=['{'+', '.join(map(str,e['base']))+'}' for e in QX];y=np.arange(5);v=[e['multi_lines'] for e in QX];ax.barh(y,v,color=gold,height=.55);ax.set_yticks(y,labs,fontsize=8);ax.invert_yaxis();ax.set_xlabel('Lines containing ≥2 outside labels');ax.set_xlim(0,1.55);ax.set_xticks([0,1]);
for i,n in enumerate(v):ax.text(n+.035,i,str(n),va='center',weight='bold');
ax.text(1.1,2.25,'{3, 32}',color=gold,fontsize=9);fig.tight_layout();save('quotient',fig)
#8 size result
fig,ax=plt.subplots(figsize=(6.4,2.45));r=np.arange(3,11);ax.plot(r,r+9,'o-',color=gold,label='Integer simple: necessary minimum');ax.plot(r,2*r,'s-',color=blue,label='Rational: attained prism');ax.set_xticks(r);ax.set_xlabel('Affine rank r');ax.set_ylabel('Number of labels');ax.grid(axis='y',color=grid,alpha=.8);ax.legend(frameon=False,fontsize=8,loc='upper left');fig.tight_layout();save('cardinality',fig)
