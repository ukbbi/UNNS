from mpmath import mp, mpf, quad, sqrt, pi, atan2, acos, matrix, det, inf
mp.dps=30
def vconv(a,b): return [mpf(1),1+a+b,-1-a,-1-b]
def box_integral(mu):
    f=lambda a,b: (4+4*a+4*b+2*a*a+2*b*b+2*a*b)**mpf(-1.5)
    # |v|^2 check done separately
    return quad(f,[0,mu],[0,mu])
def tot_convex():
    f=lambda a,b: (4+4*a+4*b+2*a*a+2*b*b+2*a*b)**mpf(-1.5)
    return quad(f,[0,1,10,100,inf],[0,1,10,100,inf])
def interior_solid_angle(eta0):
    # cone over triangle with vertices (-1; 1-2e,e,e) perms
    e=mpf(eta0)
    V=[[-1,1-2*e,e,e],[-1,e,1-2*e,e],[-1,e,e,1-2*e]]
    dot=lambda x,y: sum(p*q for p,q in zip(x,y))
    G=matrix(3,3)
    for i in range(3):
        for j in range(3): G[i,j]=dot(V[i],V[j])
    trip=sqrt(det(G))
    n=[sqrt(G[i,i]) for i in range(3)]
    den=n[0]*n[1]*n[2]+G[0,1]*n[2]+G[0,2]*n[1]+G[1,2]*n[0]
    return 2*atan2(trip,den)
def S(Q):
    Q=mpf(Q); mu=1/(2*(Q-1))
    P=(12/pi)*box_integral(mu)
    if Q<=mpf(5)/4:
        eta0=2*(Q-1)/(2*Q-1)
        P+=2*interior_solid_angle(eta0)/pi
    return P
if __name__=="__main__":
    print("convex total",(12/pi)*tot_convex(), " 6/pi*asin(1/3)=",6/pi*mp.asin(mpf(1)/3))
    print("interior total",2*interior_solid_angle(0)/pi, "1-conv", 1-6/pi*mp.asin(mpf(1)/3))
    print("S(1+)->",S(1+mpf(10)**-8))
    for Q in [1.1,1.25,1.5,2,3,5]: print("S",Q,S(Q))
    for eps in [0.01,0.002,0.0005,1e-4]:
        P=1-S(1+mpf(eps)); print("eps",eps,"P(q-1<=eps)/eps",P/eps)
    print("8sqrt6/pi",8*sqrt(6)/pi)
    for Q in [10,20,100,1000,1e4]:
        print("Q",Q,"Q^2 S",mpf(Q)**2*S(Q))
    print("3/(8pi)",3/(8*pi))
