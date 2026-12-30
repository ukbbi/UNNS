import sympy as sp
x3,y3,x4,y4,x5,y5=sp.symbols('x3 y3 x4 y4 x5 y5')
V=[(0,0),(1,0),(x3,y3),(x4,y4),(x5,y5),(0,1)]
def cr(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
T=[cr(V[i],V[(i-1)%6],V[(i+1)%6]) for i in range(6)]
print("T:",[sp.expand(t) for t in T])
eqs=[sp.expand(T[i]-T[0]) for i in range(1,6)]
G=sp.groebner(eqs,x3,y3,x4,y4,x5,y5,order='lex')
for g in G.exprs: print(sp.factor(g))
