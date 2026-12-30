"""AH286. Deterministic controls, no Wilson trajectories."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, prod
import sympy as s

# Direct four-index contraction, with all orders of the two columns.
J = s.Matrix([[4, 1, 1], [1, 4, 1], [1, 1, 4]])
A = J/6
for p in (2, 4, 6):
    B = J**(p//2)
    L = B*B.T
    e2 = (L.trace()**2 - (L**2).trace())/2
    X = s.Matrix(3, 27, lambda i, j:
                 B[i, j//3 % 3]*B[j//9, j % 3]
                 - B[i, j % 3]*B[j//9, j//3 % 3])
    H = (L.trace()*L-L**2)/e2
    assert X*X.T == 2*e2*H and H.trace() == 2
    assert H.is_positive_semidefinite and (s.eye(3)-H).is_positive_semidefinite
    assert ((s.eye(3)-A)*H).trace() >= s.Rational(1, 2)
    assert all(H[i, i] == s.Rational(2, 3) for i in range(3))
    # Smith factor test from gcd of entries and two-minors
    from sympy.matrices.normalforms import smith_normal_form
    D = smith_normal_form(B, domain=s.ZZ)
    assert gcd(*(int(x) for x in X)) == abs(D[0,0]*D[1,1])
    # On each retained split test the two normalized readings directly.
    for subset in ((0,), (1,), (2,), (0, 1), (0, 2), (1, 2)):
        total = 0
        for T in (set(subset), set(range(3))-set(subset)):
            ys = [sum(A[i,j] for j in T) for i in T]
            assert sum(y*y for y in ys) <= sum(ys)
            total += sum(1-min(1,y) for y in ys)/(2*len(T))
        assert total >= s.Rational(1,4)

for eps in (F(1,2), F(1,100), F(1,10**30)):
    for r in (F(1,2), F(999,1000), F(1)):
        q0, q1 = (1-eps)+eps*r, eps+(1-eps)*r
        assert 1-(q0+q1)/2 == (1-r)/2
        assert 1-((1-eps)*q0+eps*q1) == 2*eps*(1-eps)*(1-r)

# Common vertex consistency across several turns.
for h in (4, 6, 8):
    words = {tuple(x[i]^x[(i+1)%h] for i in range(h))
             for x in product(range(2), repeat=h)}
    assert len(words) == 2**(h-1)
    for k in range(1,h):
        assert len({x[:k] for x in words})*len({x[k:] for x in words}) == 2*len(words)
    assert all((2*sum(x))%2 == 0 for x in product(range(2), repeat=h))

# Two rank-one blocks with independent signs, versus a common direction.
for q in (2, 3, 4):
    mass = F(0)
    for x in product(range(2), repeat=2*q):
        mass += F(sum(x[i]!=x[j] for i,j in product(range(2*q),repeat=2)
                      if i//q==j//q), q*q)
    assert mass/2**(2*q) == 1-F(1,q)
    x = [0]*q+[1]*q
    assert sum(x[i]!=x[j] for i,j in product(range(2*q), repeat=2) if i//q==j//q)==0
# Private-row coefficients and profile.
for j in range(2,9):
    z = F(1,7)
    for l in range(1,j+1):
        assert sum(prod(z for _ in subset) for subset in combinations(range(j),l)) == comb(j,l)*z**l
        assert (comb(j,l)*z)/(comb(j,l)*z**l) == z**(1-l)
for i in range(201):
    y = F(i,200)
    cost = 3*y/4-y*y/3+y**3/16
    assert 5*y/12 <= cost <= 3*y/4
print("AH286 tensor, retention inputs, side readings, common bits and profile passed")
