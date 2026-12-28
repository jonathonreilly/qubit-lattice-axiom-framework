"""Finite controls for the Wilson resolvent comparison. Run with Python 3,
SymPy and mpmath. Exact sphere moments and finite precision scalar examples.
These do not establish any uniform estimate or continuum Wilson limit.
"""
from functools import lru_cache
from itertools import product
from math import factorial, prod
from fractions import Fraction as Q

import mpmath as mp
import sympy as sp


@lru_cache(None)
def sphere(powers):
    # Uniform unit S^3. Divide independent Gaussian moments by the radial moment.
    if any(k % 2 for k in powers):
        return Q()
    numerator = prod(prod(range(1, k, 2)) for k in powers)
    return Q(numerator, prod(range(4, 4 + sum(powers), 2)))


@lru_cache(None)
def moment(i, j, k, l, n):
    # E[x0^i x1^j y0^k y1^l (x.y)^n] for two independent Haar links.
    total = Q()
    for h in product(range(n + 1), repeat=3):
        if sum(h) > n:
            continue
        r, s, t = h
        u = n - sum(h)
        mult = factorial(n) // prod(map(factorial, (r, s, t, u)))
        total += mult * sphere((i+r, j+s, t, u)) * sphere((k+r, l+s, t, u))
    return total


def wilson_pair():
    # Two cofacial links with all others pinned to identity. Reverse one
    # traversal if needed so the shared half trace equals h=x.y.
    p, a, r, d, h, beta = sp.symbols('x0 x1 y0 y1 h beta')
    variables = p, a, r, d, h, beta
    weight = sp.Poly(5*p + 5*r + h, *variables, domain=sp.QQ)
    order = 5
    powers = [weight**n for n in range(order+1)]

    def integral(expr):
        # Unnormalized coefficients through beta^5. The constant energy
        # factor cancels from both sides of every tested identity.
        ans = [Q() for _ in range(order+1)]
        poly = sp.Poly(expr, *variables, domain=sp.QQ)
        for n, power in enumerate(powers):
            for exps, coeff in (poly * power).terms():
                m = n + exps[-1]
                if m <= order:
                    ans[m] += Q(coeff) * moment(*exps[:-1]) / factorial(n)
        return ans

    # Explicit derivatives of u=x1+2*y1+x1*y1 in the ambient coordinates.
    u = a + 2*d + a*d
    cx, cy = 1+d, 2+a
    sx, sy = 5*p+h, 5*r+h
    ax = cx * (3*a + beta*(sx*a-d))
    ay = cy * (3*d + beta*(sy*d-a))
    gx, gy = cx**2*(1-a**2), cy**2*(1-d**2)
    mixed = (1-a**2)*(1-d**2)
    bxy = -cx*cy*(1-a*a-d*d+a*d*h)
    qx, qy = sp.Rational(1, 3), sp.Rational(4, 5)
    qq = qx**2*gx + qy**2*gy
    weighted_a = qx**2*ax + qy**2*ay
    kinetic = qx**2*(3*cx**2*a*a + mixed) + qy**2*(3*cy**2*d*d + mixed)
    potential = qx**2*sx*gx + qy**2*sy*gy + 2*qx*qy*bxy
    hodge = kinetic + 2*qq + beta*potential
    defect = beta*(qx-qy)**2*bxy
    zero = [Q()]*(order+1)
    assert integral(ax*ay - mixed - beta*bxy) == zero
    assert integral(weighted_a*(ax+ay) - hodge - defect) == zero
    b = sp.Rational(5, 7)
    f = u + (ax+ay)/b
    assert integral(weighted_a*f - qq - (hodge + defect)/b) == zero
    # Opposite mixed sign, Euclidean Ricci and omission of the IMS defect.
    for error in (2*beta*bxy, 2*qq, defect):
        assert integral(error) != zero
    print("Wilson pair: exact Taylor coefficients 0 through", order,
          "and three incorrect substitutions distinguished")


def tilted_link():
    # Independent check of the gradient normalization. All six staples are
    # identity, u=x0, z=x1. Radial density is proportional to sqrt(1-u^2)e^(ku).
    # Use t=k(1-u) so integration resolves the contracting cap.
    mp.mp.dps = 48
    errors = []
    for beta in (2, 32, 512):
        k = mp.mpf(6)*beta
        cuts = [0] + [x for x in (1, 8, 32, 128) if x < 2*k] + [2*k]

        def integ(fun):
            return mp.quad(lambda t: mp.sqrt(t*(2*k-t))*mp.exp(-t)
                           * fun(1-t/k), cuts)

        norm = integ(lambda u: 1)
        mean = integ(lambda u: u)/norm
        var = integ(lambda u: (1-u*u)/3)/norm
        # A z=(3+k*u) z. The left frame generator along the first color
        # sends z to u. Thus E[grad(z/sd)] has first component mean/sd.
        av = integ(lambda u: (3+k*u)*(1-u*u)/3)/norm
        assert abs(av-(1-var)) < mp.mpf("1e-35")
        phi = mp.sqrt(6*mean)
        assert abs(mean/mp.sqrt(var) - mp.sqrt(beta)*phi) < mp.mpf("1e-35")
        g2 = (1-var)/var
        projection = mean/mp.sqrt(var)
        err = g2/(36*beta) + mp.mpf(1)/6 - 2*projection/(6*mp.sqrt(6*beta))
        errors.append(err)
    assert 0 < errors[-1] < errors[1] < errors[0]
    assert errors[-1] < mp.mpf(".001")
    assert abs(g2/(36*beta**2)-mp.mpf(1)/6) > mp.mpf(".15")
    print("Tilted link: squared errors at gradient divisor 6 sqrt(beta)",
          [mp.nstr(x, 6) for x in errors])


def gaussian():
    # Zero-pin Dirichlet sine on a four-cube with 6R sites per axis.
    # On this linear mode, A and H have levels beta*e and e/diagonal.
    mp.mp.dps = 40
    for m in (100, 10000):
        R = 100*m
        t = mp.mpf(1)/m**2
        beta = mp.log(m)
        b = beta/mp.sqrt(m)
        for light, mu in ((True, t), (False, mp.mpf(4)/m)):
            diag = 8+mu**2
            e = diag-8*mp.cos(mp.pi/(6*R+1))
            A, H = beta*e, e/diag
            ratio = b/(A+b)
            assert bool(H < t) == light
            assert abs(ratio*(1+A/b)-1) < mp.mpf("1e-35")
            assert ratio > mp.mpf(".98")
            # Normalized infinite-time Gaussian oscillator. Prior waits
            # cancel exactly on its first Hermite state.
            transfer = mp.exp(-2*mp.asinh(mu/2))
            after_wait = transfer**(17*m)/transfer**(16*m)
            assert abs(after_wait-transfer**m) < mp.mpf("1e-35")
            assert bool(after_wait > mp.mpf(".98")) == light
            print("Gaussian", m, "light" if light else "massive",
                  "H/t", mp.nstr(H/t, 6), "loss ratio", mp.nstr(after_wait, 6))


if __name__ == "__main__":
    wilson_pair()
    tilted_link()
    gaussian()
