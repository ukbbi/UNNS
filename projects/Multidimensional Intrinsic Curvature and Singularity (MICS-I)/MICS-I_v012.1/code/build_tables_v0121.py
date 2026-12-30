"""MICS-I version 012.1: LaTeX tables generated from code and stored data (no hand-entered values)."""
import os,sys,json; sys.path.insert(0,'.'); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
import dep_theory as T, thresh as TH
def fr(x):
    x=F(x); return str(x.numerator) if x.denominator==1 else '\\tfrac{%d}{%d}'%(x.numerator,x.denominator)
rows=[json.loads(l) for l in open('../data/dep_exact_runs_121.jsonl')]
order=[(2,3,6),(2,5,6),(2,6,7),(4,7,10),(2,5,8),(3,4,8),(2,7,8),(3,6,10),(1,2,5)]
byd={tuple(r['d']):r for r in rows}
L=['\\begin{center}\\small\\renewcommand{\\arraystretch}{2.1}\\begin{tabular}{lccccc}\\toprule $d$&triple bound&pair bound&$\\beta(d)$&exact formula&frozen evaluator\\\\\\midrule']
for d in order:
    r=byd[d]; q=TH.q_star(d); assert F(r['q_star'])==q
    L.append('$(%s)$&$%s$&$%s$&$%s$&$%s$&$%s$\\\\'%(','.join(map(str,d)),fr(T.ray_bound(d)),fr(T.pair_bound(d)),fr(T.beta_star(d)),fr(q),fr(F(r['q_star']))))
L.append('\\bottomrule\\end{tabular}\\end{center}')
open('../tab_frozen.tex','w').write('\n'.join(L)+'\n')
print('tab_frozen.tex',len(order))
