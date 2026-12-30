"""Render the shared record text to LaTeX and PDF, with reproducible figures."""
from pathlib import Path
import re,json,html,shutil,io
from collections import Counter
from fractions import Fraction
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pymupdf as f
R=Path(__file__).resolve().parent
NEW=R.name.endswith('005')
F=R/'figures'; F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#24374b','text.color':'#24374b','axes.edgecolor':'#7b8997','xtick.color':'#24374b','ytick.color':'#24374b','figure.facecolor':'white'})
blue='#28658b';gold='#b88a38';dark='#24374b'
def save(name,fig):
 for ext in ['png','pdf']: fig.savefig(F/f'{name}.{ext}',dpi=220,bbox_inches='tight',pad_inches=.13)
 plt.close(fig)
D=json.loads((R/'code/rank4_recovered.json').read_text())
fig,ax=plt.subplots(figsize=(6.3,2.3))
ks=[1,2,3];a=[sum(x['k']==k and x['prior']!='timeout' for x in D) for k in ks];b=[sum(x['k']==k and x['prior']=='timeout' for x in D) for k in ks]
ax.barh(ks,a,color=blue,label='Previously classified');ax.barh(ks,b,left=a,color=gold,label='Recovered timeouts');ax.set_yticks(ks,[f'k = {k}' for k in ks]);ax.invert_yaxis();ax.set_xlabel('Number of alphabets');ax.set_xlim(0,260)
for k,x,y in zip(ks,a,b):ax.text(x+y+4,k,str(x+y),va='center',fontsize=10,fontweight='bold')
ax.legend(loc='lower right',frameon=False,fontsize=8);fig.tight_layout();save('recovered',fig)
if NEW:
 fig,ax=plt.subplots(figsize=(6.3,2.8));ax.set_aspect('equal');ax.axis('off')
 v=np.array([[0,0],[2.6,0],[.65,.94],[1.22,1.45],[3.82,1.45],[1.87,2.39]])
 for i,j in [(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]:ax.plot(v[[i,j],0],v[[i,j],1],color=gold if j-i==3 else blue,lw=1.8,zorder=1)
 for i,(x,y) in enumerate(v):ax.scatter(x,y,s=45,color=gold if i>=3 else blue,zorder=3)
 for i,(x,y) in enumerate(v):ax.text(x+[-.08,.05,-.08,-.12,.12,.05][i],y+[-.20,-.20,-.20,.16,.14,.14][i],['1','8/3','8/5','3','9/2','10/3'][i],ha='right' if i in [0,3] else 'left',va='center',fontweight='bold')
 ax.set_xlim(-.5,4.4);ax.set_ylim(-.36,2.83);ax.text(3.69,2.55,'translation\nv(4/3)',color=gold,ha='center');save('prism',fig)
 L=json.loads((R/'code/rational_ladder.json').read_text());fig,ax=plt.subplots(figsize=(6.3,2.2));r=[v['rank'] for v in L];l=[v['labels'] for v in L];ax.plot(r,l,'o-',color=blue,lw=1.7)
 for e in L:ax.annotate(f"p = {e['fresh_prime']}",(e['rank'],e['labels']),xytext=(0,10),textcoords='offset points',ha='center',color=dark,fontsize=9)
 ax.set_xticks(r);ax.set_yticks(l);ax.set_xlabel('Affine rank');ax.set_ylabel('Number of labels');ax.set_ylim(2.5,14);ax.grid(axis='y',alpha=.22);fig.tight_layout();save('ladder',fig)
 fig,ax=plt.subplots(figsize=(6.3,1.9));ax.axis('off');ax.text(.02,.79,'669 / 671',transform=ax.transAxes,fontsize=22,fontweight='bold',color=blue);ax.text(.02,.57,'exact directional upper bound q < 2',transform=ax.transAxes,fontsize=10);ax.plot([.02,.98],[.47,.47],transform=ax.transAxes,color='#d2dce4');ax.text(.02,.30,'1',transform=ax.transAxes,fontsize=18,color=gold,fontweight='bold');ax.text(.11,.31,'square-basis absent',transform=ax.transAxes,fontsize=10);ax.text(.54,.30,'1',transform=ax.transAxes,fontsize=18,color=gold,fontweight='bold');ax.text(.64,.31,'exponent support absent',transform=ax.transAxes,fontsize=10);ax.text(.02,.04,'No target survives in the stated set.',transform=ax.transAxes,fontsize=9,color=dark);save('screen',fig)
raw=(R/'record.txt').read_text(encoding='utf-8-sig').strip().splitlines()
base='mics_i_v005' if NEW else 'corrections_v004_1'
pat=re.compile(r'\[\[(.*?)\|(.*?)\]\]')
def esc(s):
 return ''.join({'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','<':r'\textless{}','>':r'\textgreater{}','≥':r'\(\geq\)','≤':r'\(\leq\)','≡':r'\(\equiv\)','×':r'\(\times\)','−':'-','–':'--','—':'---','ₚ':'p','ᵢ':'i','₀':'0','₁':'1','₂':'2','₃':'3','₄':'4','₅':'5','⁻':'-','⁷':'7','²':r'\(^{2}\)','ρ':r'\(\rho\)','μ':r'\(\mu\)','λ':r'\(\lambda\)','Δ':r'\(\Delta\)','Σ':r'\(\Sigma\)'}.get(c,c) for c in s)
def tx(s):
 out=[];i=0
 for m in pat.finditer(s):out += [esc(s[i:m.start()]),r'\('+m.group(1)+r'\)'];i=m.end()
 return ''.join(out)+esc(s[i:])
def hx(s):
 out=[];i=0
 for m in pat.finditer(s):out += [html.escape(s[i:m.start()]),'<span class="math">'+html.escape(m.group(2))+'</span>'];i=m.end()
 return ''.join(out)+html.escape(s[i:])
H=['<html><body>'];T=[r'\documentclass[11pt,a4paper]{article}',r'\usepackage[T1]{fontenc}',r'\usepackage[utf8]{inputenc}',r'\usepackage{amsmath,amssymb,graphicx,geometry,hyperref}',r'\geometry{margin=23mm}',r'\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}',r'\begin{document}',r'\begin{center}\LARGE\bfseries '+tx(raw[0][2:])+r'\end{center}',r'\begin{center}'+tx(raw[1])+r'\end{center}']
H.extend(['<h1>'+hx(raw[0][2:])+'</h1>','<p class="byline">'+hx(raw[1])+'</p>'])
for s in raw[2:]:
 if not s.strip():continue
 if s.startswith('## '):
  H.append(('<h2 class="newpage">' if s[3:5] in ('4.','5.') else '<h2>')+hx(s[3:])+'</h2>');T.append(r'\section*{'+tx(s[3:])+'}')
 elif s.startswith('@fig '):
  n,cap=s[5:].split('|',1);H.append(f'<div class="figure {"newpage" if n in ("recovered","prism") else ""}"><img class="{n}" src="figures/{n}.png"/><p class="caption">{hx(cap)}</p></div>');T.append(r'\begin{center}\includegraphics[width=.84\linewidth]{figures/'+n+r'.pdf}\\ '+r'\small '+tx(cap)+r'\end{center}')
 elif s.startswith('[[') and s.endswith(']]'):
  m=pat.fullmatch(s);H.append('<p class="display">'+html.escape(m.group(2))+'</p>');T.append(r'\['+m.group(1)+r'\]')
 else:
  cls=' class="theorem"' if s.startswith(('Theorem','Proposition')) else ''
  H.append('<p'+cls+'>'+hx(s)+'</p>');T.append((r'\textbf{'+tx(s)+'}' if cls else tx(s))+'\n')
H.append('</body></html>');T.append(r'\end{document}')
(R/(base+'.tex')).write_text('\n'.join(T)+'\n',encoding='utf8');(R/(base+'.html')).write_text('\n'.join(H),encoding='utf8')
css='''body {font-family: sans-serif; font-size: 10.5pt; line-height:1.25; color:#24374b;} h1 {font-size:25pt; font-weight:bold; line-height:1.13; margin-top:0; margin-bottom:8pt; color:#183750;} h2 {font-size:15pt; color:#183750; margin-top:14pt; margin-bottom:6pt; page-break-after:avoid;} p {margin-top:0; margin-bottom:7pt;} .byline {font-size:10pt;color:#536d80;border-bottom:1px solid #9eafbc;padding-bottom:10pt;margin-bottom:12pt;} .theorem {font-weight:bold; color:#183750; page-break-after:avoid;} .caption {font-size:9pt;color:#536d80;line-height:1.2;} .figure {margin-top:6pt;margin-bottom:8pt;page-break-inside:avoid;} img {width:83%;} .display {text-align:center;font-size:11pt;margin:5pt 0 9pt;} .math {color:#152f44;} .newpage {page-break-before:always;} img.prism {width:48%;}'''
buffer=io.BytesIO();writer=f.DocumentWriter(buffer)
story=f.Story(html='\n'.join(H),user_css=css,archive=f.Archive(str(R)))
def rectfn(n,filled):return f.Rect(0,0,595,842),f.Rect(48,43,547,790),None
story.write(writer,rectfn);writer.close()
doc=f.open(stream=buffer.getvalue(),filetype='pdf')
for i,page in enumerate(doc):
 page.draw_line((48,805),(547,805),color=(.59,.67,.73),width=.5)
 page.insert_text((48,819),'MICS-I  |  '+('v005' if NEW else 'v004.1'),fontsize=8,color=(.32,.42,.5))
 page.insert_text((531,819),str(i+1),fontsize=8,color=(.32,.42,.5))
doc.set_metadata({'title':raw[0][2:],'author':'UNNS Research Collective','subject':'MICS-I '+('v005' if NEW else 'v004.1')})
doc.save(R/(base+'.pdf'),garbage=4,deflate=True);print(base,len(doc),'pages');del page;doc.close();buffer.close()
