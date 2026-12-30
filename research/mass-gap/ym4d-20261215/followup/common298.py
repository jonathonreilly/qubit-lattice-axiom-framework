"""CH298. Exact finite algebra and graph tests, no estimate of Wilson purity."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def multiplier(d, q):
    return sum(F(comb(q, j), 2**q * d**(2*j)) for j in range(q+1))


for q in range(1, 13):
    for d in range(1, 10):
        assert multiplier(d, q) == (F(1, 2) + F(1, 2*d*d))**q
    assert multiplier(2, q) == F(5, 8)**q > F(1, 2)**q
    assert multiplier(3, q) / multiplier(2, q) == F(8, 9)**q
    assert multiplier(1, q) == 1

# SU(2) quaternion lengths. chi_2^2 = 1 + chi_3.
r2 = (1 + F(1, 4))/2
r4 = (1 + 2*F(1, 4) + (1 + F(1, 3))/4)/4
assert r2 == F(5, 8) and r2*r2 < r4 == F(11, 24) < r2


def faces(s, t, joined):
    def step(x, i):
        y = list(x)
        period = (2*t if joined else t) if i == 0 else s
        y[i] = x[i] + 1 if (x[i]+1) % period else x[i]+1-period
        return tuple(y)

    for x in product(range(2*t), range(s), range(s), range(s)):
        for i, j in combinations(range(4), 2):
            yield frozenset(((x, i), (step(x, i), j),
                             (step(x, j), i), (x, j)))


s, t = 5, 6
N = 2*t*s**3
a, b = (set(faces(s, t, join)) for join in (False, True))
assert len(a) == len(b) == 6*N
assert len(a-b) == len(b-a) == 6*s**3
# Variance in the one-plaquette truncation, after dividing by rho^4.
assert 4*len(a) == 24*N
assert 4*len(a ^ b) == 48*s**3 < 4*(len(a)+len(b))

# Scalar normalized heat controls, including a collapsing hidden direction.
def purity(xs):
    return (1 + sum(x*x for x in xs))/(1 + sum(xs))**2


assert purity([F(1, 10)]) >= F(41, 50)
assert purity([F(999, 1000)]) < F(41, 50)
assert purity([F(1)]) == F(1, 2)
for xs in ([], [F(1, 3)], [F(1, 3)]*12, [F(999, 1000)]):
    z = 1 + sum(xs)
    assert z <= 1/purity(xs) <= z*z
print("CH298: multiplier, fourth moment, seam, shared variance, purity OK")
