"""DC271 rational diagnostics. No sample estimates or continuum claims."""
from fractions import Fraction as F
from itertools import product
from math import factorial


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def power(a, k):
    b = [[int(i == j) for i in range(len(a))] for j in range(len(a))]
    for _ in range(k):
        b = mm(b, a)
    return b


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def transpose(a):
    return [list(row) for row in zip(*a)]


def projected_dual():
    # A finite nonconstant analogue with a nontrivial projection G.
    c = [[3, 1, 2], [1, 3, 2], [2, 2, 5]]
    g = [[F(1, 2), F(1, 2), 0], [F(1, 2), F(1, 2), 0], [0, 0, 1]]
    l = mm(g, c)
    t = mm(l, transpose(l))
    q = mm(transpose(l), l)
    assert mm(g, mm(c, transpose(c))) == t
    assert trace(mm(transpose(c), c)) != trace(q)
    for d in [2, 3, 4, 7]:
        a = mm(transpose(c), mm(power(t, d-1), c))
        assert a == power(q, d)
        assert sum(x*x for row in a for x in row) == trace(power(t, 2*d))
        assert all(a[i][j]**2 <= a[i][i]*a[j][j] for i in range(3) for j in range(3))


def mixed():
    # Gaussian input with covariance [[p,c],[c,q]]. The determinant
    # D=(1+tp)(1+uq)-tuc² controls the two-output entropy.
    for p, q, c, t, u in product([F(1), F(5, 4)], [F(3, 2), F(2)],
                                 [F(-2, 3), F(0), F(1, 3)],
                                 [F(0), F(1, 5), F(11)], [F(0), F(2, 7), F(3)]):
        h = p*q-c*c
        d = 1+t*p+u*q+t*u*h
        # Independent derivation by inverting prior precision plus diag(t,u).
        off = (c/h)/((q/h+t)*(p/h+u)-(c/h)**2)
        twice_deriv = ((p+u*h)*(q+t*h)-d*h)/d**2
        assert twice_deriv == off*off


def conditional_draws():
    law = [(F(1, 8), -1, 3), (F(1, 4), 2, 0), (F(5, 8), 1, -2)]
    m1 = sum(p*a for p, a, b in law)
    m2 = sum(p*b for p, a, b in law)
    cov = sum(p*(a-m1)*(b-m2) for p, a, b in law)
    mean = sum(p*q*r*s*(a-c)*(e-g)*(b-d)*(f-h)/8
               for (p, a, b), (q, c, d), (r, e, f), (s, g, h) in product(law, repeat=4))
    assert mean == cov*cov/2
    # Reusing one pair as both replicas is biased.
    assert sum(p*q*(a-c)**2*(b-d)**2/8 for (p, a, b), (q, c, d) in product(law, repeat=2)) != mean


def cycles():
    # A binary gauge test on two plaquettes sharing an edge.
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (1, 4), (4, 5), (5, 2)]
    t = F(1, 13)
    total = F(0)
    for x in product((-1, 1), repeat=6):
        term = F(1)
        for i, j in edges:
            term *= 1 + t*x[i]*x[j]
        total += term/64
    assert total == 1 + 2*t**4 + t**6


def discrimination():
    # Rare reversible channel with rational eigenratio. Heat ignores rarity.
    for eps in [F(1, 2), F(1, 10**60)]:
        for r in [F(0), F(3, 4), F(999, 1000), F(1)]:
            a = [[r+(1-r)*(1-eps), (1-r)*eps], [(1-r)*(1-eps), r+(1-r)*eps]]
            b = power(a, 8)
            assert trace(b) == 1+r**8
            purity = trace(mm(b, b))/trace(b)**2
            assert purity == (1+r**16)/(1+r**8)**2
            if r >= F(999, 1000):
                assert purity < F(41, 50)
            if r <= F(3, 4):
                assert trace(b) < F(10, 9)
    # pi < 22/7 and exp(22/7)<24 by Taylor with geometric remainder.
    x = F(22, 7)
    bound = sum(x**k/factorial(k) for k in range(18)) + x**18/factorial(18)/(1-x/19)
    assert bound < 24 and F(24, 23)**6 > F(10, 9)


if __name__ == "__main__":
    projected_dual()
    mixed()
    conditional_draws()
    cycles()
    discrimination()
    print("DC271 exact finite diagnostics passed")
