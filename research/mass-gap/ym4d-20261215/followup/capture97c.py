"""Exact small algebra checks for CP97c. Python 3, SymPy."""
from fractions import Fraction as F
from math import factorial as fac
import sympy as sp

x, y, v, w, b = sp.symbols('x y v w b', positive=True)
# Apply the differential operators successively, using a polynomial
# with different off-sphere extensions and cross derivatives.
kernel = sp.exp(b*(x*y + v*w - 2))
for fun in [lambda u, z: (1-u*z)**2 + u**2 - 1,
            lambda u, z: (u**2 + z**2 - 1)]:
    def apply(expr, a, c):
        return sum(t * sp.diff(expr, a, i, c, j)/b**(i+j)
                   for (i,j), t in sp.Poly(fun(a,c), a,c).terms())
    lhs = sp.simplify(apply(apply(kernel, y,w), x,v)/kernel)
    rhs = sum(sp.diff(fun(x,v), x,i,v,j)*sp.diff(fun(y,w), y,i,w,j)/
              (fac(i)*fac(j)*b**(i+j)) for i in range(3) for j in range(3))
    assert sp.simplify(lhs-rhs) == 0
    assert sp.simplify(lhs-fun(x,v)*fun(y,w)) != 0
print("two coherent kernel polynomials, all derivative corrections")

def norm2(H):
    return (H.T*H).trace()

def exterior(H):
    return (norm2(H)**2 - ((H.T*H)**2).trace())/2

# A positive rational transfer. The excluded site has tiny, nonzero
# overlap with both the constant mode and the excited mode.
for n in [10, 100, 1000]:
    u = sp.Matrix([n,n,1])
    v1 = sp.Matrix([1,-1,0])
    P = u*u.T/u.dot(u)
    E = v1*v1.T/2
    F2 = sp.eye(3) - P - E
    L = sp.diag(1,1,0)
    for k in [1,2,5,12]:
        R = P + E*sp.Rational(1,2) + F2/n**2
        H = R**k
        U = L*H*L
        Z,S = norm2(H),norm2(U)
        D = Z-1
        eps = max(P[2,2], ((H**2)[2,2]-P[2,2])/D)
        assert (1-2*eps)*Z <= S <= Z
        assert (1-8*eps)*exterior(H) <= exterior(U) <= exterior(H)
        assert 2*exterior(H) >= Z*D
        # Direct four-index affinity identity.
        rec = sum(U[i,j]*U[l,m]*U[i,m]*U[l,j]
                  for i in range(3) for j in range(3)
                  for l in range(3) for m in range(3))
        assert S**2-rec == 2*exterior(U)
print("12 rational compression, exterior-square and affinity cases")

for a in [F(1,7),F(1),F(7,4),F(59,2),F(1000)]:
    assert sum(min(1,a*a/(i*i)) for i in range(1,501)) <= 3*a
# A hidden bit: slow and massive powers give different defects.
def defect(r):
    return 1-(1+r*r)/(1+r)**2
assert defect(F(999999,1000000)) > F(49,100)
assert defect(F(1,1000000)) < F(1,100000)
print("rank tail sum and small/large bit defects")
