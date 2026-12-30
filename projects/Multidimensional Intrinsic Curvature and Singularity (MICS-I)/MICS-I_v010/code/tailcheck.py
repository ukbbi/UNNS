"""MICS-I version 010: tail constant of a pyramid over a base at resonance q_B=r/2 (corrects the constant in Corollary 9.13).
Model: base tail  Vol_B{F_B>s} = C s^{-q}(log s)^{k-1} for s>=e (and <=1 below), q=r/2.  Pyramid: F=F_B/sigma, measure sigma^{r/2-1}(1-sigma)^{-1/2} dsigma.
Vol{F>T} = int_0^1 min(1,g(T sigma)) sigma^{q-1}(1-sigma)^{-1/2} dsigma ;  claim: ~ (C/k) T^{-q}(log T)^k."""
from mpmath import mp, mpf, quad, log, e as E
mp.dps=30
def ratio(C,k,q,T):
    """integral in the variable y=-log sigma (the integrand spans many orders of magnitude in sigma)"""
    from mpmath import exp
    g=lambda s: mpf(1) if s<=E else min(mpf(1),C*s**(-q)*log(s)**(k-1))
    f=lambda y: g(T*exp(-y))*exp(-q*y)/(1-exp(-y))**mpf('0.5')
    L=log(T); y1=L-1                       # sigma=e/T  <->  y=L-1
    pts=[mpf(0)]+[y1*j/8 for j in range(1,9)]+[y1+1]
    I=quad(f,pts[:2],maxdegree=10)+sum(quad(f,[pts[i],pts[i+1]],maxdegree=10) for i in range(1,len(pts)-1))
    I+=quad(f,[y1+1,y1+40])               # the part sigma<e/T, where g=1 (tail of exp(-q y))
    return I/((C/mpf(k))*T**(-q)*L**k)
if __name__=="__main__":
    for (C,k,q) in ((mpf(1),1,mpf('1.5')),(mpf(3),2,mpf(2)),(mpf(1)/2,3,mpf('2.5'))):
        print(C,k,q,[float(ratio(C,k,q,mpf(10)**n)) for n in (10,40,160,640)])
