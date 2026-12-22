"""Checks of HL169i and DR169i. These finite tests do not validate the estimates."""
from functools import cache
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import factorial, prod, pi

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import iv, kv


ZERO = (0,) * 8


def poly_sum(*terms):
    out = {}
    for term, scale in terms:
        for mon, val in term.items():
            out[mon] = out.get(mon, 0) + val*scale
    return {key: v for key, v in out.items() if v}


def mul(p, q):
    res = {}
    for m, a in p.items():
        for n, b in q.items():
            key = tuple(i+j for i, j in zip(m, n))
            res[key] = res.get(key, 0) + a*b
    return res


@cache
def sphere(m):
    if any(i % 2 for i in m):
        return F(0)
    # By Wick on four independent Gaussians divided by the radius moment.
    num = prod(prod(range(1, i, 2)) for i in m)
    den = prod(range(4, 4+sum(m), 2))
    return F(num, den)


def haar_polynomials():
    n = 4
    z = (F(1, 5), F(2, 5), F(2, 5), F(4, 5))
    one = {ZERO: 1}
    basis = [tuple(int(j == i) for j in range(8)) for i in range(8)]
    dot = {tuple(x+y for x, y in zip(basis[j], basis[j+4])): 1 for j in range(4)}
    radius2 = poly_sum((one, F(1, 2)), (dot, F(1, 2)))
    along = {m: v for m, v in zip(basis, z+z)}

    def kernel(linear, quadratic):
        prev, cur, total = {}, one, one
        for j in range(1, n+1):
            new = poly_sum((mul(cur, linear), 1), (mul(prev, quadratic), -1))
            total = poly_sum((total, 1), (new, j+1))
            prev, cur = cur, new
        return total

    radial = kernel(poly_sum((dot, 2)), one)
    angular = kernel(along, radius2)
    full = mul(radial, angular)

    def expected(poly, mon):
        result = F(0)
        for m, v in poly.items():
            if any((k+l) % 2 for k, l in zip(m, mon)):
                continue
            p = tuple(j+k for j, k in zip(m, mon))
            result += v*sphere(p[:4])*sphere(p[4:])
        return result

    checked = 0
    for d in range(n+1):
        for slots in combinations_with_replacement(range(8), d):
            mon = tuple(slots.count(i) for i in range(8))
            assert expected(full, mon) == prod(z[i % 4] for i in slots)
            checked += 1
    wrong = expected(angular, basis[0])
    assert wrong != z[0]
    print("exact monomials", checked, "no radial factor", wrong, "target", z[0])


def continuation():
    # Integrate the differential equation, not the formal power series.
    # Two hidden fields, distinct nonzero transverse components.
    def one_field(field, transverse):
        def curve(theta):
            u = np.exp(1j*theta)
            w = 2.8*u + .2/u + field
            z = w*np.sqrt(1+(transverse/w)**2)
            return z, 1j*(2.8*u-.2/u)*w/z

        z, _ = curve(0.)
        y0 = 2*(iv(1, z)+1j*kv(1, z)/pi)/z
        y1 = 2*(iv(2, z)-1j*kv(2, z)/pi)/z

        def ode(theta, value):
            arg, velocity = curve(theta)
            return velocity*np.array([value[1], value[0]-3*value[1]/arg])

        sol = solve_ivp(ode, (0, 8*pi), [y0, y1], method="DOP853",
                        rtol=1e-12, atol=1e-13, t_eval=[0, 4*pi, 8*pi])
        assert sol.success
        ordinary = 2*quad(lambda u: np.exp(z.real*np.cos(u))*np.sin(u)**2, 0, pi)[0]/pi
        assert abs(sol.y[0, 1]-y0+4*ordinary) < 1e-7
        return sol.y[0], ordinary

    values, raw = one_field(.145, .28)
    other, raw2 = one_field(-.31, .64)
    mixed = values*other
    contrast = mixed[2]-2*mixed[1]+mixed[0]
    assert abs(contrast/(raw*raw2)-32) < 1e-6
    assert abs((mixed[1]-mixed[0])/(raw*raw2)-32) > 1
    print("two-link second difference ratio", contrast/(raw*raw2))


def hermite_test():
    # Integrate translated powers directly with Gaussian quadrature.
    nodes, weights = np.polynomial.hermite_e.hermegauss(48)
    beta = .7
    s = 1.39
    tilted = np.exp(np.sqrt(beta)*s*nodes)*weights/np.sqrt(2*pi)
    for degree in range(9):
        vals = sum((-1)**j * factorial(degree)
                   / (2**j * factorial(j) * factorial(degree-2*j))
                   * nodes**(degree-2*j) for j in range(degree//2+1))
        actual = tilted @ vals / beta**(degree/2)
        assert abs(actual - np.exp(beta*s*s/2)*s**degree) < 2e-10
        assert abs(actual - np.exp(-beta*s*s/2)*s**degree) > .1
    print("tilt sign detected through degree", degree)


if __name__ == "__main__":
    haar_polynomials()
    continuation()
    hermite_test()
