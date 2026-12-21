"""TM121 finite controls. Python 3, standard library only.

This is a binary transfer calculation and a scalar inequality test.
It does not estimate a Wilson integral.
"""
from itertools import product
from math import exp, fsum, isclose, log, sqrt


def close(x, y):
    assert isclose(x, y, rel_tol=5e-11, abs_tol=5e-12), (x, y)


def check_scalar(weights, values, u):
    q = 1 + u
    m = fsum(p * x for p, x in zip(weights, values))
    a = fsum(p * x**q for p, x in zip(weights, values))
    h = fsum(p * p2 * min(x, x2)**q
             for p, x in zip(weights, values)
             for p2, x2 in zip(weights, values))
    j = fsum(p * x**(q/2) for p, x in zip(weights, values))**2
    assert m**q <= (1+1e-11)*a**(1-u)*min(j**u, 2**(-u)*h**u/(1-u))
    return a, h, j, m**q


def binary(r, u):
    d, length, q = 2, 64, 1 + u
    psi = (0.6, 0.8)
    sector = (0, 1)
    pairs = list(product(sector, repeat=2))

    def transfer(t, x, y):
        return psi[x]*psi[y]*(1-r**t) + (x == y)*r**t

    def bridge(x, y, mid):
        return transfer(d, x, mid)*transfer(d, mid, y)/transfer(2*d, x, y)

    heat = 1+r**length
    mu = [transfer(length, y, y)/heat for y in sector]
    m1 = h1 = j1 = m2 = mass = 0.
    slots = []
    for y, a, z, b in product(sector, repeat=4):
        c = mu[y]*transfer(2*d, a, z)*transfer(2*d, z, b)*transfer(length-4*d, b, a)/heat
        weights = [bridge(a, z, v)*bridge(z, b, w) for v, w in pairs]
        scores = [bridge(v, w, y)/mu[y] for v, w in pairs]
        close(fsum(weights), 1.)
        m, h, j, mnew = check_scalar(weights, scores, u)
        mass += c
        m1 += c*m
        h1 += c*h
        j1 += c*j
        m2 += c*mnew
        tilted = [p*x**q/m for p, x in zip(weights, scores)]
        v0 = [fsum(weights[2*v:2*v+2]) for v in sector]
        v1 = [fsum(tilted[2*v:2*v+2]) for v in sector]
        aff0 = fsum(sqrt(v0[v]*v1[v]) for v in sector)
        aff1 = [fsum(sqrt(weights[2*v+w]*tilted[2*v+w]/(v0[v]*v1[v]))
                     for w in sector) for v in sector]
        close(fsum(sqrt(v0[v]*v1[v])*aff1[v] for v in sector)**2, j/m)
        for t in (0., 0.01, 0.1, 1., 3.):
            bad = fsum(v1[v] for v in sector if -log(aff0*aff1[v]) < t)
            assert j/m <= (exp(-t)+sqrt(bad))**2+1e-12
        for p, x in zip(weights, scores):
            for pp, xx in zip(weights, scores):
                slots.append((c*p*pp, x, xx))
    close(mass, 1.)
    direct = fsum(
        mu[y]*transfer(2*d, v, w)*transfer(length-2*d, w, v)/heat
        *(bridge(v, w, y)/mu[y])**q for v, w, y in product(sector, repeat=3))
    close(m1, direct)
    assert log(heat) <= log(m2)/u+1e-12
    assert log(m2)/u <= log(m1)/u+1e-12 <= 2*log(1+r**d)-log(heat)+1e-10
    assert m2 <= (1+1e-11)*m1**(1-u)*min(j1**u, 2**(-u)*h1**u/(1-u))
    close(h1, fsum(p*min(x, xx)**q for p, x, xx in slots))
    close(j1, fsum(p*(x*xx)**(q/2) for p, x, xx in slots))
    variance = fsum(p*(x*xx)**(q/2)/j1*log(x/xx)**2 for p, x, xx in slots)
    h2 = fsum(p*w*min(x*v, xx*vv)**q for p, x, xx in slots for w, v, vv in slots)
    assert j1**2*exp(-q*sqrt(2*variance)/2)-1e-12 <= h2 <= j1**2+1e-12
    if r == .76 and u == .5:
        assert h1**2+1e-5 < h2 and j1+1e-5 < m1
    return m1, h1, j1, m2


if __name__ == "__main__":
    for exponent in (.01, .1, .25, .5):
        for rate in (0., .76, 1-1e-6):
            result = binary(rate, exponent)
            if rate == .76 and exponent == .5:
                print("Asymmetric control M1 H1 J1 M2", result)
    for exponent in (.01, .1, .5, .9, .99):
        check_scalar([.7, .29, .01], [0., 1., 1e6], exponent)
    print("TM121 finite controls passed.")
