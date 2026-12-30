"""Exact controls for RC287. Four unequal blocks test the joint law."""
from fractions import Fraction as R
from itertools import product


def test(scales, z):
    # Positive two-state K with eigenvalues scale and scale*z.
    def k(b, u, v):
        return scales[b] * (1 + (z if u == v else -z)) / 2

    roots = list(product(range(4), range(2), range(2)))
    F = sum(k(*i)**2 for i in roots)
    mu = {i: k(*i)**2/F for i in roots}

    def odds(i, j):
        b, u, v = i
        c, r, s = j
        if b != c:
            return R(0)
        return k(b, u, s)*k(b, r, v)/(k(*i)*k(*j))

    def mean(f):
        return sum(mu[i]*f(i) for i in roots)

    y = z*z
    S = 4*sum(a**4 for a in scales)*(1+y*y)/F**2
    Q = 16*sum(a**6 for a in scales)*(1+y**3)/F**3
    P = sum(a**4 for a in scales)*(1+y)**2/F**2
    g = {i: 4*mean(lambda j: odds(i, j)) for i in roots}
    assert mean(g.get) == S
    assert mean(lambda i: g[i]**2) == Q
    assert mean(lambda i: mean(lambda j: odds(i, j)**2)) == P
    assert mean(lambda i: mean(lambda j: 8*odds(i, j)/(1+odds(i, j)))) == S
    V = Q-S*S
    assert V >= 0 and 16*P-S*S-2*V >= 0
    if len(set(scales)) == 1:
        assert V == y*(1-y)**2/(1+y)**4
        if y <= R(4, 25):
            assert R(18, 100)*y <= V <= 2*y
    # Unequal scales are bookkeeping controls, without Wilson cube symmetry.


for z in [R(1, 17), R(2, 5), R(11, 12), R(999, 1000)]:
    test([R(1)]*4, z)
    test(list(map(R, [1, 2, 5, 11])), z)
x = R(4, 25)
assert (1-4*x-4*x**3)/(1+x)**4 > R(18, 100)
assert R(65, 81) > R(657, 841)
print("RC287 exact joint and conditional moments passed")
