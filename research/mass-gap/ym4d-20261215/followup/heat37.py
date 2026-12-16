"""Small exact checks for H37, using only the Python standard library."""
from fractions import Fraction as F
from math import factorial
from itertools import product

# Four-variable polynomials represented by exponent tuples.
class Poly(dict):
    def __add__(self, b):
        d = Poly(self)
        for k, v in b.items():
            d[k] = d.get(k, 0) + v
        return d
    def __mul__(self, b):
        if isinstance(b, int):
            return Poly({k: b*v for k, v in self.items()})
        d = Poly()
        for a, v in self.items():
            for e, w in b.items():
                k = tuple(x+y for x, y in zip(a, e))
                d[k] = d.get(k, 0) + v*w
        return d
    def __sub__(self, b):
        return self + b*(-1)
    def diff(self, i):
        d = Poly()
        for k, v in self.items():
            if k[i]:
                e = list(k)
                e[i] -= 1
                d[tuple(e)] = v*k[i]
        return d

def total(vals):
    return sum(vals, Poly())

def haar(p, n):
    # Moment of w^n times p on the unit three-sphere.
    acc = F(0)
    for e, v in p.items():
        a = (e[0]+n,) + e[1:]
        if any(x % 2 for x in a):
            continue
        d = sum(a)//2
        t = F(v, 4**d*factorial(d+1))
        for k in a:
            t *= factorial(k)//factorial(k//2)
        acc += t
    return acc

w,x,y,z = [Poly({tuple(int(i==j) for j in range(4)):1}) for i in range(4)]
rows = [(x*(-1), w, z*(-1), y), (y*(-1), z, w, x*(-1)), (z*(-1),y*(-1),x,w)]
def X(i, p):
    return total(v*p.diff(j) for j,v in enumerate(rows[i]))

# H = 1 - w, i.e. one isolated Wilson face in coordinates q (holonomy) and three Haar spectators.
# All raw derivatives here are at the fourth link in the identified coordinates.
a = [x*y+z+w*x, z*x+w+y, w*z+y*x+x]
dH = [x,y,z]
grad = [[X(i,v) for v in a] for i in range(3)]
div = total(grad[i][i] for i in range(3))
dot = total(a[i]*dH[i] for i in range(3))
ij = list(product(range(3),repeat=2))
hess = total(a[i]*a[j]*X(i,dH[j]) for i,j in ij)
rev = total(grad[i][j]*grad[j][i] for i,j in ij)
hs = total(grad[i][j]*grad[i][j] for i,j in ij)
bracket = total(a[i]*(X(i,grad[j][j])-X(j,grad[i][j])) for i,j in ij)
def coeff(terms,n):
    return sum(haar(p,n-k)/factorial(n-k) for k,p in enumerate(terms) if k<=n)
for n in range(9):
    lhs = coeff([div*div,div*dot*(-2),dot*dot],n)
    rhs = coeff([rev-bracket,hess],n)
    assert lhs == rhs
assert haar(hs-rev,0) != 0 and haar(bracket,0) != 0
print('one SU(2) face, formal beta degrees 0..8: identity exact')
print('degree-zero defects, HS replacement and missing bracket:',haar(hs-rev,0),haar(bracket,0))

# Reverse path pairing against direct matrix multiplication. Monotone paths
# share prefixes. Variable weights test both entries in the quadratic form.
sites=list(product(range(3),repeat=2))
def kernel(p,q):
    return F(1,(1+max(abs(i-j) for i,j in zip(p,q)))**3)
def path(p):
    a,b=p
    return [(j,0) for j in range(a+1)] + [(a,j) for j in range(1,b+1)]
def wt(p):
    return F(1,(1+max(p))**3)
M={(u,v):sum(wt(p)*kernel(u,p) for p in sites if v in path(p))
   for u in sites for v in sites}
T={(p,q):sum(kernel(z,q) for z in path(p)) for p in sites for q in sites}
square=sum(v*M[j,i] for (i,j),v in M.items())
revsum=sum(wt(i)*wt(j)*v*T[j,i] for (i,j),v in T.items())
assert square == revsum < sum(wt(i)*wt(j)*v*v for (i,j),v in T.items())
assert square != sum(v*v for v in M.values())
print('path trace, strict Cauchy, incorrect HS control:',square)

# Scale arithmetic and a delayed tiny neutral weight. At physical step one
# the fast eigenvalue is 1/2, the almost-static eigenvalue 1-L^-2.
r,l = F(2,3),F(1,3)
assert l-1 == -2*l == 2-4*r == r/2-1
assert 2*r-2 == -2*l and r-F(3,2) < -2*l
assert 4*r == 2+2*l and 3*r/2 == 1
for k in (3,6,9):
    L=2**k
    slow = 1-F(1,L*L)
    def signal(j):
        return F(1,2**j)+F(1,L**8)*slow**j
    early = signal(1)/signal(0)
    late = signal(16*k+1)/signal(16*k)
    assert early < F(51,100) and late > 1-F(2,L*L)
    print('L',L,'one-step ratio before/after wait in millionths:',
          int(10**6*early),int(10**6*late))
