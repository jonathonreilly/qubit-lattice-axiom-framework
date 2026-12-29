"""CM267. Exact finite controls, not continuum tests. Python 3 and SymPy."""
from fractions import Fraction as Q
from itertools import product
from sympy import Matrix, diag, Rational as R

for n in range(1,10):
    second = sum(Q(sum(signs),n)**2 for signs in product((-1,1), repeat=n))/2**n
    assert second == Q(1,n) and Q(1-1,2)**2 == 0
    assert (Q(1,2)*1**2 + Q(1,2)*(-1)**2) == 1

D = diag(1,R(3,4),R(1,13))
F = Matrix([[1,1,0],[0,1,-1],[1,0,1]])/2
E = F.T*F
Y = F*D*F.T
assert (Y**2).trace()*(D**2).trace() > ((D**2*E).trace())**2
assert Y.trace() == (D*E).trace()
for n in [2,6,30]:
    Z = 1+n
    p = [Q(1,Z)] + [Q(1,n*Z)]*(n*n)
    q = [Q(1,Z)] + [Q(2,n*Z)]*(n*n//2) + [Q(0)]*(n*n//2)
    assert sum(p)==sum(q)==1
    sup = max(abs(x-y) for x,y in zip(p,q))
    pp,qq = [sum(x*x for x in v) for v in [p,q]]
    assert qq-pp <= 2*sup and qq == Q(3,2)*pp
assert Q(9,10)**2+Q(1,10)**2 == Q(41,50)
assert Q(23,200) > Q(1,9)
print("CM267 common signs, trace square and tail comparisons passed")
