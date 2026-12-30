import sys,time,itertools; sys.path.insert(0,'.')
import compose as K
from fractions import Fraction as F
def basis_plus(d,c=None):
    r=len(d); c=c or [1]*(r+1); A={tuple([0]*r):F(1)}
    for i in range(r):
        e=[0]*r; e[i]=1; A=K.conv(A,K.seg(tuple(e),c[i]))
    return K.conv(A,K.seg(tuple(d),c[r]))
if __name__=="__main__":
    for d in [(1,1,1),(1,1,2),(1,2,2),(2,2,2),(1,2,3),(2,3,4)]:
        t=time.time(); A=basis_plus(d); q,pos=K.q_star(A); print(d,len(A),q,len(pos),round(time.time()-t,1),flush=True)
