"""MICS-I version 012: builds THEOREM_REGISTER.md, data/register_v012.json, app_register.tex, app_conc.tex from the single source register_data.py and the label numbers of the LaTeX run (aux file)."""
import os,sys,re,json
os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,'.')
import register_data as D
ROOT='..'
labels={}
auxp=ROOT+'/mics_i_v012.aux'
if os.path.exists(auxp):
    for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}',open(auxp).read()): labels[m.group(1)]=m.group(2)
def num(l):
    return labels.get(l,'??')
def fill(t): return re.sub(r'v012:@([A-Za-z:]+)',lambda m:'v012:'+num(m.group(1)),t)
CHK={'v012:@thm:gauss':'G1','v012:@prop:principal':'P1','v012:@thm:real':'R1','v012:@thm:int':'T1,B1','v012:@prop:pair':'PR1,B1','v012:@thm:class':'B1,PD1','v012:@prop:prod':'PD1','v012:@thm:near':'B1,EX1','v012:@obs:exact':'EX1,B1','v012:@conj:exact':'EX1','v012:@thm:layernorm':'FL1','v012:@thm:three':'TS1','v012:@obs:withdrawn':'EX1',
 'v011:11.1':'RP1,F1','v011:11.2':'MB1','v011:11.3-11.4':'FL1','v011:11.5':'S1','v011:11.6':'RP1','v011:11.7-11.8':'CP1','v011:11.9-11.10':'TS1','v011:11.11':'CP1','v011:11.12':'TS1','v011:11.13':'EX1','v011:11.14':'R1','v011:11.S':'CP1',
 'v010:10.1-10.2':'F1','v010:10.3':'F1','v010:10.4':'F1','v010:10.5':'F1','v010:10.10-10.11':'PD1','v010:10.12-10.13':'MB1'}
rows=[]
for r in D.ROWS:
    q=dict(r); orig=r['ref']
    q['ref']=fill(orig); q['depends']=fill(r['depends']); q['supersedes']=fill(r['supersedes']); q['statement']=fill(r['statement'])
    q['checks']=CHK.get(orig,'frozen record (NOT_RERUN, hash in PROVENANCE)' if not orig.startswith('v012') else 'see verifier')
    rows.append(q)
refs={r['ref'] for r in rows}
def check_struct():
    need=('ref','origin','layer','support','weights','observable','rank','status','statement','checks')
    return all(all(r.get(k) for k in need) for r in rows)
out={'version':'012','rows':rows}
json.dump(out,open(ROOT+'/data/register_v012.json','w'),indent=1)
# markdown
md=['# Cross-version theorem register, MICS-I version 012','',
'Origin codes: INT intrinsic to the nesting arithmetic, TRF transferred, GEN general specialised, EXT extension. EXT is an origin, not an evidence level. Status: PROVED, PROVED-CONDITIONAL, FINITE-EXACT (exact over a stated finite set), NUMERICAL, CONJECTURE, SUPERSEDED. Layers: G, L1, L2, L3, L4. Weights: scope of the weights in the statement. Observable: operator norm unless stated.','',
'| Ref | Origin | Layer | Support | Weights | Observable | Rank | Status | Statement | Depends | Supersedes | Checks |','|---|---|---|---|---|---|---|---|---|---|---|---|']
for r in rows:
    md.append('| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |'%(r['ref'],r['origin'],r['layer'],r['support'],r['weights'],r['observable'],r['rank'],r['status'],r['statement'].replace('|','/'),r['depends'] or '-',r['supersedes'] or '-',r['checks']))
open(ROOT+'/THEOREM_REGISTER.md','w').write('\n'.join(md)+'\n')
# tex
def esc(t):
    return t.replace('\\','/').replace('&','\\&').replace('%','\\%').replace('#','\\#').replace('_','\\_')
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
L=['{\\scriptsize\\setlength{\\tabcolsep}{3pt}\\begin{longtable}{p{.085\\linewidth}p{.06\\linewidth}p{.05\\linewidth}p{.05\\linewidth}p{.085\\linewidth}p{.07\\linewidth}p{.05\\linewidth}p{.07\\linewidth}p{.38\\linewidth}}',
'\\toprule Ref&Orig&Layer&Support&Weights&Observable&Rank&Status&Statement; uses; supersedes; checks\\\\\\midrule\\endhead']
for r in rows:
    ex=[]
    if r['depends']: ex.append('\\emph{uses} '+tx(r['depends']))
    if r['supersedes']: ex.append('\\emph{replaces} '+tx(r['supersedes']))
    ex.append('\\emph{checks} '+tx(r['checks']))
    L.append('\\texttt{%s}&%s&%s&%s&%s&%s&%s&%s&%s\\ \\ [%s]\\\\'%(esc(r['ref']),tx(r['origin']),tx(r['layer']),tx(r['support']),tx(r['weights']),tx(r['observable']),tx(r['rank']),tx(r['status']),tx(r['statement']),'; '.join(ex)))
L.append('\\bottomrule\\end{longtable}}')
open(ROOT+'/app_register.tex','w').write('\n'.join(L)+'\n')
# concordance
C=['\\begin{longtable}{p{.2\\linewidth}p{.2\\linewidth}p{.5\\linewidth}}','\\toprule Earlier item&Replaced or corrected by&Item (summary)\\\\\\midrule\\endhead']
n=0
for r in rows:
    if r['supersedes']:
        n+=1; C.append('\\texttt{%s}&\\texttt{%s}&%s\\\\'%(esc(r['supersedes']),esc(r['ref']),tx(r['statement'][:140]+('...' if len(r['statement'])>140 else ''))))
C.append('\\bottomrule\\end{longtable}')
open(ROOT+'/app_conc.tex','w').write('\n'.join(C)+'\n')
print('rows',len(rows),'superseding',n,'struct',check_struct(),'unresolved','??' in json.dumps(out))
