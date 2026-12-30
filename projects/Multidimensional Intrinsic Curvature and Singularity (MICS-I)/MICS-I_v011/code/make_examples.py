"""MICS-I version 011: machine-readable examples (data/examples_v011.json) generated from the exact modules."""
import sys,json,math; sys.path.insert(0,'.')
from fractions import Fraction as F
import compose as K, threeseg as TS, grammar as G
def s(x): return None if x is None else str(x)
def build():
    ex={'format':'MICS-I v011 examples; q_star null means regular (bounded); weights are natural multiplicity weights unless stated','three_segment':[],'truncated_simplex_block_length':[],'source_one':None,'square_convolution':None}
    for (a,b) in ((1,1),(1,2),(2,1),(2,2),(2,3),(3,3),(5,2),(1,3)):
        A=K.three_segment(a,b); ws=TS.integer_production(a,b)
        ex['three_segment'].append(dict(a=a,b=b,layer='L3',labels=[1,3,5],block_length=a+b+2,words=[list(w) for w in ws],
            support=[[list(p),str(w)] for p,w in sorted(A.items())],q_star=s(K.q_star(A)[0]),formula=s(K.Qformula(a,b))))
    for b in range(2,8):
        for a in range(1,b):
            if math.gcd(a,b)==1: ex['truncated_simplex_block_length'].append(dict(rank=2,a=a,b=b,B=min(a+b,2*b-a)))
    for (a,b) in ((1,2),(1,3),(2,3),(3,5)): ex['truncated_simplex_block_length'].append(dict(rank=3,a=a,b=b,B=a+b))
    import source1; ex['source_one']=source1.study()
    ex['square_convolution']=json.load(open('../data/comp_checks.json'))['square']
    return ex
if __name__=="__main__":
    json.dump(build(),open('../data/examples_v011.json','w'),indent=1); print('written')
