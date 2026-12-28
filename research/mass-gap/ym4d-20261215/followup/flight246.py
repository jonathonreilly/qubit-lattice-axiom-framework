"""HF246 finite identities. Python 3 and SymPy."""
from sympy import Matrix, Rational as Q, eye, trace, symbols, expand, Poly, integrate, exp, cos, oo
from math import prod

# Wick calculation for a linear field l=Mx with nonsymmetric derivative.
x,y,z,u,v,w = symbols('x y z u v w')
X,V = Matrix([x,y,z]), Matrix([u,v,w])
M = Matrix([[1,2,3],[1,0,-2],[2,-1,4]])
L = M*X
def normal(poly, variables):
    return sum(c*prod(prod(range(1,j,2)) if j%2==0 else 0 for j in d)
               for d,c in Poly(expand(poly), *variables).terms())
div = X.dot(L)-trace(M)
d2 = (V.dot(M*V)-X.dot(L))**2
ed = normal(div**2,tuple(X))
assert ed == trace(M*M)+trace(M.T*M)
assert normal(d2,tuple(X)+tuple(V)) == ed + trace((M+M.T)**2)/2
assert ed != 2*trace(M.T*M)

for m in (20,200,2000):
    beta,t=Q(7),Q(7,m)
    values=[]
    for j in (1,m):
        r=1-Q(1,m*j)
        var=r/(beta*(1-r*r))
        J=sum((1+h*r)/2/(1+t*var*(1+h*r)) for h in (1,-1))
        assert J/(1-J) <= (beta/2+t)/t*(1/r**2-1)
        assert J/(1-J) > (beta/4+t)/t*(1/r**2-1)
        values.append(J)
    assert abs(values[0]-Q(1,2))<Q(2,m) and values[1] < Q(2,m)
s=symbols('s',positive=True)
common=integrate(exp(-s)*(1+cos(2*s))/2,(s,0,oo))
single=integrate(exp(-s)*cos(s),(s,0,oo))
assert common==Q(3,5) and single**2==Q(1,4)
for r in [Q(0),Q(1,3),Q(1),Q(10**7)]:
    b=r/(1+r*r)
    assert b<=Q(1,2) and b*r<=1
    assert abs((1-r*r)/(1+r*r)**2)<=1
print('HF246 finite controls OK', common, single**2)
