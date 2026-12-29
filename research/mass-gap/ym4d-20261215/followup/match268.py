"""Finite controls for MV268. No Wilson data or continuum verification."""
from fractions import Fraction as F
from itertools import product

import sympy as s


def propagation():
    # The first vertex is cyclic for the discrete Laplacian on a path.
    # A commuting map zero there must annihilate every Krylov column.
    for n in range(2, 10):
        path = s.Matrix(n, n, lambda i, j: 2*(i == j) - (abs(i-j) == 1))
        e = s.eye(n)[:, 0]
        cols = s.Matrix.hstack(*[path**k * e for k in range(n)])
        assert abs(cols.det()) == 1
        defect = s.diag(*([0]*(n-1)+[1]))
        assert defect*e == s.zeros(n, 1)
        assert defect*path != path*defect
        # Disconnecting the last vertex destroys propagation.
        path[n-1, n-2] = path[n-2, n-1] = 0
        assert defect*path == path*defect and defect != s.zeros(n)


def largest():
    tie_failure = False
    for a in product(range(5), repeat=4):
        b = [x > 1 and all(x > z for k, z in enumerate(a) if k != i)
             for i, x in enumerate(a)]
        assert sum(b) <= 1
        d = [x if x > 1 else 0 for x in a]
        for i, x in enumerate(a):
            for u in range(9):
                for m in (F(1, 2), F(1), F(2)):
                    val = u*u if x > 1 and u <= m*x else 0
                    joint = d[i]*(sum(d)-d[i])
                    assert val <= b[i]*u*u + m*m*joint
                    if a.count(max(a)) > 1 and val > b[i]*u*u:
                        tie_failure = True
    assert tie_failure
    for n in range(2, 30):
        for i in range(n):
            assert sum(F(1, (i-k)**2) for k in range(n) if k != i) < 4


def common_amplitude():
    for n in (1, 3, 10, 100):
        p = [F(1, n*4**i) for i in range(1, n+1)]
        assert sum(w*4**i for i, w in enumerate(p, 1)) == 1
        mass = sum(p)
        assert 0 < mass < F(1, 3*n)
        # The same occupancy flag appears in two separated boxes.
        assert (mass-mass**2)/(mass*(1-mass)) == 1
        # Independent flags would give zero covariance.
        assert mass**2 < mass


def physical_units():
    e, d, q, k = s.symbols('e d q k', positive=True)
    rho = d**2*e*s.exp(-2*d*e)
    ret = s.integrate(rho*s.exp(-k*d*e), (e, 0, s.oo))
    assert s.simplify(ret - (k+2)**(-2)) == 0
    cumulative = s.integrate(rho, (e, 0, q))
    coeff = s.limit(cumulative/q**2, q, 0, dir='+')
    assert s.simplify(coeff - d**2/2) == 0
    assert coeff.subs(d, 3) != F(1, 2)  # Dropping the stride fails.
    assert s.limit(k**2 * ret, k, s.oo) == 1
    assert s.limit(k**2 * ret * s.exp(-k), k, s.oo) == 0


if __name__ == '__main__':
    propagation()
    largest()
    common_amplitude()
    physical_units()
    print('MV268 finite controls passed')
