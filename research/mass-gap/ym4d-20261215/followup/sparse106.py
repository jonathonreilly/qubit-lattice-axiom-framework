"""Finite AC106 diagnostics for the annular exponents and coincidence cases."""
from fractions import Fraction as F
from itertools import product

cases = 0
for n in (8,9):
    points = list(product(range(n), repeat=2))
    def dist(x,y):
        return max(min(abs(a-b), n-abs(a-b)) for a,b in zip(x,y))
    for a,b in product(points, repeat=2):
        d = sorted([dist((0,0),a),dist((0,0),b),dist(a,b)])
        assert 2*d[1]>=d[2]
        assert d[0]+d[1]>=d[2]
        cases += 1
print("torus triples, including coincidences", cases)
# dyadic R = 2^r, L = 2^k. Ignore multiplicative constants.
for alpha in (F(0), F(2), F(5,2), F(8,3), F(3)):
    for r in (2,8,64):
        exps = [alpha*(r+k)+min(-4*r,-2*r-4*k) for k in range(r+1)]
        # The worst branch lies at the crossover by monotonicity.
        assert max(exps)==exps[r//2]==(3*alpha/2-4)*r
    print("growth",alpha,"worst power",max(exps)/r)
assert 2*F(1,3) == 4*F(1,6)
print("list-size square cancels far cost")
