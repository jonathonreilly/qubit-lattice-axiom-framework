"""LC47. Algebraic and analytic controls, without Wilson sampling."""
from cmath import exp as cexp
from decimal import Decimal as Dec, localcontext
from fractions import Fraction as Q
from math import cos, exp, log, pi, prod, sqrt


def vacuum_filter():
    spectral = [Q(1), Q(99, 100), Q(99, 100), Q(3, 4), Q(1, 2), Q(1, 8), Q(0)]
    eta = Q(1, 2)
    roots = sorted({z for z in spectral if eta < z < 1})
    price = prod((1+z)/(1-z) for z in roots)
    k = 0
    while price * eta**k > Q(1, 10000):
        k += 1
    coeff = [Q(0)]*k+[Q(1)]
    for z in roots:
        coeff = [(b-z*a)/(1-z) for a, b in zip(coeff+[0], [0]+coeff)]

    def filt(x):
        return sum(c*x**i for i, c in enumerate(coeff))

    assert sum(map(abs, coeff)) == price and filt(1) == 1
    assert all(filt(z) == 0 for z in roots)
    assert max(abs(filt(x)) for x in spectral[1:]) <= price * eta**k
    # Without an extra power, the tail at zero overwhelms the projection.
    assert prod(z/(1-z) for z in roots) > 1
    # Keeping one zero per distinct energy suffices; missing a distinct zero fails.
    assert Q(99, 100)**k * (Q(99, 100)-Q(3, 4))/(1-Q(3, 4)) > Q(1, 2)
    print("Filter degree, exact absolute coefficient sum, tail ceiling",
          len(coeff)-1, price, price * eta**k)


def modulation():
    n, p, r = 1024, 8, 16

    def weight(theta, phi):
        return sum(cexp(1j*j*(p*theta-phi)) for j in range(r))/r

    theta = 2*pi*5/(p*r)
    phi = p*theta
    assert abs(weight(theta, 0)) < 1e-12
    assert abs(weight(theta, phi)-1) < 1e-12
    good = []
    for j in range(n):
        angle = 2*pi*j/n
        if abs((p*angle-phi+pi) % (2*pi)-pi) < 1/(4*r):
            good.append(abs(weight(angle, phi)))
            assert abs(weight(angle, phi)) >= cos(0.25)
    assert len(good) >= p
    print("Aliased points recovered, unmodulated miss", len(good), "yes")


def split():
    # Solve kappa=tanh(u*kappa), alpha=1. Bisection stays away from the zero root.
    with localcontext() as ctx:
        ctx.prec = 160
        for u in (8, 32, 128):
            lo, hi = Dec('0.5'), Dec(1)
            for _ in range(495):
                mid = (lo+hi)/2
                z = (-2*u*mid).exp()
                if (1-z)/(1+z) > mid:
                    lo = mid
                else:
                    hi = mid
            energy = 1-((lo+hi)/2)**2
            ratio = energy / (4*Dec(-2*u).exp())
            assert abs(ratio-1) < Dec('0.00001')
            # Early and late returns of the odd eigenmode.
            assert energy*Dec(u).exp() < Dec('0.002')
            assert energy*Dec(3*u).exp() > 100
            T = 2*log(u)
            # Remaining heat from both parity families, Gaussian integral.
            tail = u/sqrt(pi*T)*exp(-T)
            print("Width, splitting ratio, other heat ceiling",
                  u, format(ratio, '.9g'), format(tail, '.6g'))


if __name__ == "__main__":
    vacuum_filter()
    modulation()
    split()
