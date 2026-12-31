"""Exact controls for the doubled-torus rounding bound."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

K = [[Q(4,5), Q(1,5)], [Q(1,5), Q(4,5)]]
z = sum(a*a for row in K for a in row)
w = sum(K[i][j]*K[k][j]*K[k][l]*K[i][l]
        for i,j,k,l in product(range(2), repeat=4))
assert z == 1+Q(3,5)**2 and w == 1+Q(3,5)**4
assert w < z*z and 1/(z*z) <= w/(z*z) <= 1/z
assert all(sum(sign)==0 for sign in ((1,-1),(-1,1)))
assert sum((1,1)) != 0
for k in range(21):
    assert Q(2**k*factorial(k+1),factorial(2*k)) <= Q(2**k,factorial(k))
assert 2*4**2==32 and 32*4+8==136
assert 6*136==816 and 4*816==3264
axes = [tuple(int(i==j) for j in range(4)) for i in range(4)]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
for y,b,c in product(axes, repeat=3):
    d=tuple(x-z for x,z in zip(b,c))
    cost=2-dot(y,b)-dot(y,c)
    assert dot(d,d)<=4*cost and abs(dot(d,y))<=cost
print("DW309 four arcs, signs, moments and force controls passed")
