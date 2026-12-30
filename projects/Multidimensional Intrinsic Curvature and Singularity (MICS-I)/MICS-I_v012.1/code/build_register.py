"""MICS-I version 012.1: builds THEOREM_REGISTER.md, data/register_v0121.json, app_register.tex, app_conc.tex, regstats.tex and
data/label_audit.json from the single source register_data.py and the label numbers of the LaTeX run (aux file).
Fail-closed: exits with status 1 if a label of version 012.1 or of version 012 has no register row, or if a reference is unresolved."""
import os,sys,re,json,glob
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'.')
import register_data as D
ROOT='..'
labels={}
auxp=ROOT+'/mics_i_v0121.aux'
if not os.path.exists(auxp): print('missing aux file; compile the LaTeX source first'); sys.exit(1)
for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}',open(auxp).read()): labels[m.group(1)]=m.group(2)
V012=json.load(open(ROOT+'/data/v012_label_numbers.json'))
def num(l): return labels.get(l,'??')
def fill(t):
    t=re.sub(r'v012\.1:@([A-Za-z:]+)',lambda m:'v012.1:'+num(m.group(1)),t)
    t=re.sub(r'v012:@@([A-Za-z:]+)',lambda m:'v012:'+V012.get(m.group(1),'??'),t)
    return t
CHK={'thm:gauss':'G1','prop:principal':'P1','thm:real':'R1','thm:int':'T1,B1','prop:pair':'PR1,B1','thm:class':'B1,PD1','prop:prod':'PD1,D01','thm:near':'M1,B1','obs:exact':'EX1,B1',
 'thm:layernorm':'FL1','thm:three':'TS1','obs:withdrawn':'EX1','lem:chart':'CH1','thm:chart':'TH1,TH2,TH3,FN1','obs:counter':'CE1,CE2','thm:lower':'LB1','cor:equal':'LB2','obs:equal':'LB2',
 'thm:witness':'WW1,WW2','prop:determ':'WW1,WW2','prop:finvol':'FV1','prop:inv':'D1','lem:mult':'PD1','thm:tail':'frozen record (NOT_RERUN)','thm:simple':'frozen record (NOT_RERUN)','def:Q':'TS1,TH2','conj:exact':'CE1'}
OLD={'v011:11.1':'RP1,F1','v011:11.2':'MB1','v011:11.3-11.4':'FL1','v011:11.5':'S1','v011:11.6':'RP1','v011:11.7-11.8':'CP1','v011:11.9-11.10':'TS1','v011:11.11':'CP1','v011:11.12':'TS1','v011:11.13':'EX1','v011:11.14':'R1','v011:11.S':'CP1',
 'v010:10.1-10.2':'F1','v010:10.3':'F1','v010:10.4':'F1','v010:10.5':'F1','v010:10.10-10.11':'PD1','v010:10.12-10.13':'MB1'}
rows=[]
for r in D.ROWS:
    q=dict(r); orig=r['ref']
    m=re.match(r'v012(\.1)?:@@?([A-Za-z:]+)$',orig)
    q['scope']='v012' if orig.startswith('v012:@@') else ('v012.1' if m else 'earlier')
    q['label']=m.group(2) if m else ''
    q['ref']=fill(orig); q['depends']=fill(r['depends']); q['supersedes']=fill(r['supersedes']); q['statement']=fill(r['statement'])
    q['aliases']=('v012:'+V012[q['label']]) if q['scope']=='v012.1' and q['label'] in V012 else ''
    q['checks']=CHK.get(q['label'],'') if m else OLD.get(orig,'frozen record (NOT_RERUN, hash in PROVENANCE)')
    rows.append(q)
# ---- label audit (fail-closed)
src=''.join(open(f).read() for f in sorted(glob.glob(ROOT+'/mics_i_v0121*.tex')))
ENV='thm|prop|lem|cor|conj|rem|defn|obs|comp'
tex_labels=sorted(set(re.findall(r'\\begin\{(?:'+ENV+r')\}(?:\[[^\n]*?\])?\s*\\label\{([^}]+)\}',src)))
reg_new={r['label'] for r in rows if r['scope']=='v012.1'}
reg_old={r['label'] for r in rows if r['scope']=='v012'}
miss_new=[l for l in tex_labels if l not in reg_new]
miss_old=[l for l in V012 if l not in reg_new and l not in reg_old]
dangling=[l for l in reg_new if l not in tex_labels]
unresolved=[r['ref'] for r in rows if '??' in json.dumps(r)]
audit=dict(tex_labels=tex_labels,n_tex_labels=len(tex_labels),n_v012_labels=len(V012),missing_v0121_labels=miss_new,missing_v012_labels=miss_old,register_labels_without_tex=dangling,unresolved_refs=unresolved)
json.dump(audit,open(ROOT+'/data/label_audit.json','w'),indent=1)
need=('ref','origin','layer','support','weights','observable','rank','status','statement','checks')
struct_ok=all(all(r.get(k) for k in need) for r in rows)
from collections import Counter
sc=Counter(r['status'] for r in rows); n=len(rows)
# ---- stats for the LaTeX source
def cnt(*names): return sum(sc[x] for x in names)
vn=ROOT+'/data/verifier_count.txt'
vc=open(vn).read().strip() if os.path.exists(vn) else '0'
open(ROOT+'/regstats.tex','w').write('\\newcommand{\\regrows}{%d}\\newcommand{\\regproved}{%d}\\newcommand{\\regfinite}{%d}\\newcommand{\\regother}{%d}\\newcommand{\\vernchecks}{%s}\n'%(
    n,sc['PROVED'],cnt('FINITE-EXACT'),n-sc['PROVED']-cnt('FINITE-EXACT'),vc))
json.dump({'version':'012.1','n_rows':n,'status_counts':dict(sc),'rows':rows},open(ROOT+'/data/register_v0121.json','w'),indent=1)
md=['# Cross-version theorem register, MICS-I version 012.1','','Rows: %d. Status counts: %s.'%(n,', '.join('%s %d'%(k,v) for k,v in sorted(sc.items()))),'',
'Origin codes: INT intrinsic to the nesting arithmetic, TRF transferred, GEN general specialised, EXT extension. EXT is an origin, not an evidence level. Status: PROVED, PROVED-CONDITIONAL, FINITE-EXACT (exact over a stated finite set), NUMERICAL, CONJECTURE, SUPERSEDED, DEFINITION. Layers: G, L1, L2, L3, L4. Weights: scope of the weights in the statement. Observable: operator norm unless stated.','',
'| Ref | Alias | Origin | Layer | Support | Weights | Observable | Rank | Status | Statement | Depends | Supersedes | Checks |','|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for r in rows:
    md.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |'%(r['ref'],r['aliases'] or '-',r['origin'],r['layer'],r['support'],r['weights'],r['observable'],r['rank'],r['status'],r['statement'].replace('|','/'),r['depends'] or '-',r['supersedes'] or '-',r['checks']))
open(ROOT+'/THEOREM_REGISTER.md','w').write('\n'.join(md)+'\n')
def esc(t): return t.replace('\\','/').replace('&','\\&').replace('%','\\%').replace('#','\\#').replace('_','\\_')
def tx(t):
    t=t.replace('\\','/').replace('NOT_RERUN','NOT\x01RERUN'); ch=[]
    def keep(m):
        ch.append(m); return '\x00%d\x00'%(len(ch)-1)
    def sup(m):
        c=m.group(1)
        if c[0] in '{(': c=c[1:-1]
        return keep('^{'+c.replace('q*','q^*').replace('Gamma*','\\Gamma^*')+'}')
    t=re.sub(r'\^(\{[^}]*\}|\([^)]*\)|-?\w+)',sup,t)
    t=re.sub(r'_(\{[^}]*\}|[A-Za-z0-9]+)',lambda m:keep('_{'+(m.group(1)[1:-1] if m.group(1)[0]=='{' else m.group(1))+'}'),t)
    for pat,rep in (('Gamma*','\\Gamma^*'),('q*','q^*'),('G*','G^*'),('<=','\\le '),('>=','\\ge '),('->','\\to '),('+-','\\pm '),(' ~ ','\\sim ')):
        t=t.replace(pat,keep(rep))
    t=t.replace('&','\\&').replace('%','\\%').replace('#','\\#').replace('_','\\_')
    return re.sub('\x00(\\d+)\x00',lambda m:'$'+ch[int(m.group(1))]+'$',t).replace('\x01','\\_')
# metadata-and-statement design: four wrapped columns, nothing is typeset in a fixed-width monospace cell
L=['{\\footnotesize\\setlength{\\tabcolsep}{4pt}\\renewcommand{\\arraystretch}{1.12}',
   '\\begin{longtable}{>{\\raggedright\\arraybackslash}p{.12\\linewidth}>{\\raggedright\\arraybackslash}p{.2\\linewidth}>{\\raggedright\\arraybackslash}p{.11\\linewidth}>{\\raggedright\\arraybackslash}p{.5\\linewidth}}',
   '\\toprule Reference&Origin, layer, support, weights, observable, rank&Status&Statement; uses; replaces; checks\\\\\\midrule\\endhead']
for r in rows:
    ref=esc(r['ref'])+('\\newline{\\scriptsize alias '+esc(r['aliases'])+'}' if r['aliases'] else '')
    meta='%s; layer %s\\newline support %s\\newline weights %s\\newline observable %s; rank %s'%(tx(r['origin']),tx(r['layer']),tx(r['support']),tx(r['weights']),tx(r['observable']),tx(r['rank']))
    ex=[]
    if r['depends']: ex.append('\\emph{uses} '+tx(r['depends']))
    if r['supersedes']: ex.append('\\emph{replaces} '+tx(r['supersedes']))
    ex.append('\\emph{checks} '+tx(r['checks']))
    L.append('%s&%s&%s&%s\\newline{\\scriptsize %s}\\\\[3pt]'%(ref,meta,tx(r['status']),tx(r['statement']),'; '.join(ex)))
L.append('\\bottomrule\\end{longtable}}')
open(ROOT+'/app_register.tex','w').write('\n'.join(L)+'\n')
# concordance
C=['\\subsection*{Version 012 and version 012.1}','Every label of version 012 maps to the register of this record; the relation is stated.','',
   '\\begin{longtable}{p{.11\\linewidth}p{.14\\linewidth}p{.12\\linewidth}p{.5\\linewidth}}','\\toprule Version 012&Version 012.1&Relation&Note\\\\\\midrule\\endhead']
new_by_label={r['label']:r['ref'] for r in rows if r['scope']=='v012.1'}
for lab,n12 in V012.items():
    rel,note=D.LABELREL[lab]
    C.append('v012:%s&%s&%s&%s\\\\'%(n12,esc(new_by_label.get(lab,'(none)')) if lab in new_by_label else 'withdrawn',rel,tx(note)))
C.append('\\bottomrule\\end{longtable}')
C+=['\\subsection*{Items of earlier versions replaced, corrected or scoped}','\\begin{longtable}{p{.2\\linewidth}p{.2\\linewidth}p{.5\\linewidth}}','\\toprule Earlier item&Replaced or corrected by&Item (summary)\\\\\\midrule\\endhead']
k=0
for r in rows:
    if r['supersedes']:
        k+=1; C.append('%s&%s&%s\\\\'%(esc(r['supersedes']),esc(r['ref']),tx(r['statement'][:140]+('...' if len(r['statement'])>140 else ''))))
C.append('\\bottomrule\\end{longtable}')
open(ROOT+'/app_conc.tex','w').write('\n'.join(C)+'\n')
ok=struct_ok and not miss_new and not miss_old and not unresolved
print('rows',n,'status',dict(sc),'superseding',k,'struct',struct_ok,'missing_new',miss_new,'missing_old',miss_old,'unresolved',unresolved,'dangling',dangling)
sys.exit(0 if ok else 1)
