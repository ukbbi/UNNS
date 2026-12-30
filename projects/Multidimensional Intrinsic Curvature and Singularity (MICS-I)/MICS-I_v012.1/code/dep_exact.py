"""MICS-I version 012: exact q* of the basis-plus-one-direction family (natural unit weights) with the frozen evaluator, one direction per call."""
import sys,time,json; sys.path.insert(0,'.')
import compose as K, explore3 as E
d=tuple(int(x) for x in sys.argv[1].split(','))
t=time.time(); A=E.basis_plus(d); q,pos=K.q_star(A)
print(json.dumps(dict(d=list(d),points=len(A),q_star=None if q is None else str(q),positive_rays=len(pos),seconds=round(time.time()-t,1))),flush=True)
