"""Additional exact regularity certificates for previously non-directional rank-three cases.
The 669 original positive-rho direction certificates are frozen inputs; only two new cases are searched.
"""
from pathlib import Path
from collections import Counter
from itertools import product
from fractions import Fraction as F
import json
from labels import points
from uns_labels import PRIMES
from mics2_core import Config
P=Path(__file__).resolve().parent

def positive(A,pr):
    c=Config(points(A,pr));r=c.r
    for u in sorted((u for u in product(range(-2,3),repeat=r) if any(u)),key=lambda u:(sum(abs(v) for v in u),u)):
        rho=c.rho(u)
        if rho is not None and rho>0:return dict(u=list(u),rho=str(rho),V=str(c.V(u)),q_upper=str(c.V(u)/rho))
    for u in c.rays():
        rho=c.rho(u)
        if rho is not None and rho>0:return dict(u=list(map(str,u)),rho=str(rho),V=str(c.V(u)),q_upper=str(c.V(u)/rho))
    return None

def main():
    R=json.loads((P/'rank3_screen.json').read_text());out=[]
    for e in R:
        if e['decision']=='direction':continue
        x=dict(labels=e['labels'],previous=e['decision'],witness=positive(e['labels'],PRIMES[:6]));print(x,flush=True);out.append(x)
    assert len(out)==2
    (P/'regular_rank3.json').write_text(json.dumps(dict(frozen_direction_witnesses=669,new=out),indent=1)+'\n')
if __name__=='__main__':main()
