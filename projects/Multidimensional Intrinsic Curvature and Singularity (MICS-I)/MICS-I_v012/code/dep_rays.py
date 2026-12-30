"""MICS-I version 012: critical rays attaining the exact q* for basis-plus-one-direction supports (frozen evaluator)."""
import sys,json; sys.path.insert(0,'.')
import compose as K, explore3 as E
d=tuple(int(x) for x in sys.argv[1].split(','))
q,pos=K.q_star(E.basis_plus(d))
best=[(tuple(str(x) for x in u),str(rho),str(v)) for u,rho,v in pos if v==q]
print(json.dumps(dict(d=list(d),q_star=str(q),n_best=len(best),best=best[:12])),flush=True)
