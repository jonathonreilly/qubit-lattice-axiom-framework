"""Finite self-checks for matching206b, OpenAI/gpt-6.3-astra/max gap-20261226-206b.
No simulation, limiting computations or claims of independent verification.
"""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod


def qmul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def half_trace(*edges):
    z = (1, 0, 0, 0)
    for q in edges:
        z = qmul(z, q)
    return z[0]


def feature_test():
    # For a four-link loop oriented along its traversal the coefficient
    # tensor consists of the real parts of products of quaternion units.
    basis = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))
    coef = {idx: half_trace(*(basis[i] for i in idx))
            for idx in product(range(4), repeat=4)}
    assert sum(v*v for v in coef.values()) == 4**3
    beta, mean = F(3, 2), F(1, 3)
    edges = (tuple(F(1, 2) for _ in range(4)),
             (F(3, 5), 0, F(-4, 5), 0), basis[1], basis[3])
    got = sum(coef[a] * prod(q[i] for q, i in zip(edges, a))
              for a in coef) - mean
    assert got == half_trace(*edges) - mean
    # In this feature slice K is diagonal W.  W - c aa^t kills W^-1 a
    # at c = 1/(a^t W^-1 a). Dropping the constant overprices c.
    norm2 = mean**2 + F(64)/beta**4
    assert norm2 - (1/norm2)*norm2**2 == 0
    assert norm2 - (beta**4/64)*norm2**2 < 0


def regularization_test():
    # h=E, k=-ip. Use exact real and imaginary parts.
    for e in range(1, 13):
        for p in range(-e, e+1):
            for eps in (F(1, 90), F(1, 2), F(11)):
                x, y = 1+eps*e, eps*p
                assert (e*e-p*p)*(x*x-y*y) >= 0
                assert (e*e+p*p)*eps**2 <= 2*(x*x+y*y)
    # If p exceeds E, the first inequality can fail for small eps.
    assert (1-4)*(F(11, 10)**2-F(2, 10)**2) < 0
    # Division of even numerators by q^2+p^2+r has the claimed residue.
    for d, q, p, r in product(range(1, 7), range(4), range(4), range(4)):
        y = p*p+r
        quotient = sum(q**(2*(d-1-k)) * (-y)**k for k in range(d))
        assert q**(2*d) == (q*q+y)*quotient + (-y)**d


def determinant(a):
    a = [list(map(F, row)) for row in a]
    det = F(1)
    for j in range(len(a)):
        k = next((k for k in range(j, len(a)) if a[k][j]), None)
        if k is None:
            return F(0)
        if k != j:
            a[j], a[k] = a[k], a[j]
            det = -det
        det *= a[j][j]
        for k in range(j+1, len(a)):
            ratio = a[k][j]/a[j][j]
            for i in range(j, len(a)):
                a[k][i] -= ratio*a[j][i]
    return det


def sample_test():
    # Exponents are represented by q=exp(-g/2). Exact confluent systems.
    for n in range(5):
        def rows(q, r):
            return [[b**(u*u)*F(u*u)**k for b in (q, r)
                     for k in range(n+1)] for u in range(2*n+2)]
        for q, r in ((F(1), F(9, 10)), (F(1, 2), F(3, 4))):
            assert determinant(rows(q, r)) != 0
            assert determinant(rows(q, q)) == 0
        # Gaussian characteristic after weighting by p^(2n).
        # Pairing 2k factors with the source leaves 2(n-k) to pair.
        moment = factorial(2*n)//(2**n * factorial(n))
        poly = [F((-1)**k * comb(2*n, 2*k) * factorial(2*n-2*k),
                  2**(n-k)*factorial(n-k)*moment) for k in range(n+1)]
        assert len(poly) == n+1 and poly[0] == 1 and poly[-1]
        if n == 1:
            assert sum(poly) == 0  # A massive pole can give zero at u=1.
    # With only one nontrivial sample, the polynomial can absorb a change.
    assert F(3, 4)*(1-F(1, 3)) == F(1, 2)


def hidden_test():
    # Two scalar rest energies 1 and 1/2, times in units 2 log 2.
    # This finite spectral control isolates exponential tilt, not shell volume.
    tiny = F(1, 2**300)
    def slow_share(t):
        return tiny*F(1, 2)**t / (F(1, 4)**t + tiny*F(1, 2)**t)
    assert slow_share(100) < F(1, 10**50)
    assert slow_share(500) > 1-F(1, 10**50)
    # An escaping single energy reverses the sought dyadic bound.
    assert all(F(2)**(2*k)/F(2)**k == 2**k for k in range(1, 30))


if __name__ == "__main__":
    feature_test()
    regularization_test()
    sample_test()
    hidden_test()
    print("matching206b: exact feature, filter, residue, sample and tilt controls passed")
