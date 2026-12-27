"""Exact component checks for ST227. Python 3 and SymPy. No Wilson simulation."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as Q
from sympy import Matrix, eye, sqrt, simplify, symbols


def mult(x, y):
    a,b,c,d = x
    w,i,j,k = y
    return (a*w-b*i-c*j-d*k, a*i+b*w+c*k-d*j,
            a*j-b*k+c*w+d*i, a*k+b*j-c*i+d*w)


def inv(x):
    return (x[0], *(-a for a in x[1:]))


def dist2(x, y):
    return sum((a-b)**2 for a,b in zip(x,y))


def unit(a,b,c):
    n = a*a+b*b+c*c
    return tuple(Q(i,1+n) for i in [1-n,2*a,2*b,2*c])


one = unit(0,0,0)
u = [unit(j,-2,j*j+1) for j in range(8)]
assert all(mult(x,inv(x)) == one for x in u)
x,y,p,q = u[:4]
half = dist2(mult(inv(x),p), mult(inv(y),q))
assert half == dist2(mult(x,inv(y)),mult(p,inv(q)))
assert half != dist2(mult(inv(y),x),mult(inv(q),p))
print("noncommuting corner and reversed-order defect")

# Boundary multiplicity under all translates of one four-cube.
cells = Counter()
n = 4
for x in product(range(n),repeat=4):
    for axes in combinations(range(4),2):
        r,s = sorted(set(range(4))-set(axes))
        for i,j in product((0,1),repeat=2):
            v = list(x)
            v[r],v[s] = (x[r]+i)%n,(x[s]+j)%n
            cells[tuple(v),axes] += 1
assert len(cells) == 6*n**4 and set(cells.values()) == {4}
print("four shares on every face")

L = Matrix(6,6,lambda i,j: 4 if i==j else -int(i//2 != j//2))
assert L.eigenvals() == {0:1,4:3,6:2}
b = Matrix([2,2,-1,-1,-1,-1])
assert L*b == 6*b and (b.T*(5*eye(6)-L)*b)[0] < 0
print("corner spectrum, smaller constant fails")

# Hessian on two alternating time levels after spatial Fourier transform.
# Each time parity contributes one temporal difference, each sign flips.
t = symbols("t",real=True)
prec = Matrix([[14,-2],[-2,14]])
pert = Matrix.diag(24,-24)
mode = Matrix([1+sqrt(3)/2,1-sqrt(3)/2])
assert ((prec-pert/sqrt(3))*mode).applyfunc(simplify) == Matrix([0,0])
assert (prec-t*pert).det().expand() == 192-576*t*t
assert (prec-Q(3,5)*pert).det() < 0 < (prec-pert/2).det()
assert (prec+eye(2)-pert/sqrt(3)).det() > 0
print("staggered critical zero, supercritical defect, positive mass shift")
