#!/usr/bin/env python3
"""BE216. Finite checks of the spectral implication, not the tube theorem."""
from cmath import exp
from fractions import Fraction as F
from math import sqrt, pi


def shell():
    # Ball along (1, 2, 2) of radius 1 centered at twice that vector.
    center = (2., 4., 4.)
    radius = 1.
    a = sqrt(sum(x*x for x in center))-radius
    b = 6.
    gap = sqrt(b*b-a*a)
    assert a > 0 and gap > 0
    for mass in (0., .04, 1., gap-.001):
        r = (a + min(a+1, sqrt(b*b-mass*mass)))/2
        momentum = [r*x/(a+radius) for x in center]
        assert sum((x-y)**2 for x, y in zip(momentum, center)) < radius**2
        E = sqrt(sum(x*x for x in momentum)+mass*mass)
        assert a < E < b and abs(E*E-r*r-mass*mass) < 1e-12
        if mass == 0:
            assert E < a+1  # The cone alone permits a massless point here.
    assert sqrt(gap*gap+(a+1e-4)**2) > b
    assert sqrt((gap+.001)**2+a*a) > b


def jump():
    # Discrete character computation of the two terms including a vacuum line.
    n = 31
    omega = exp(2j*pi/n)
    energies = [0, 1, 3, 8]
    A = [[2, 1j, -1, 1], [2, 1, 3, 0], [1j, 0, 4, 1], [4, -1, 2, 1]]
    # First term uses column zero and the other uses row zero.
    samples = []
    for x in range(n):
        a = sum(abs(A[i][0])**2 * omega**(x*e) for i, e in enumerate(energies))
        d = sum(abs(A[0][i])**2 * omega**(-x*e) for i, e in enumerate(energies))
        samples.append(a-d)
    coeff = lambda k: sum(y*omega**(-x*k) for x, y in enumerate(samples))/n
    assert abs(coeff(0)) < 1e-12
    for i, e in enumerate(energies[1:], 1):
        assert abs(coeff(e)-abs(A[i][0])**2) < 1e-11
        assert abs(coeff(-e)+abs(A[0][i])**2) < 1e-11
    assert abs(coeff(8)-abs(A[0][3])**2) > 1  # Wrong adjoint.


def counts():
    # Each character fibre carries at most s^-3 of this vector, regardless
    # of the degeneracy of a nonempty low eigenspace in it.
    s, B, cutoff = 11, 8, F(4, 5)
    fibres = [[], [F(9, 10)], [F(5, 6)]*200, [F(1, 2)]]
    weights = [[F(1, s**3*len(fibre)) for _ in fibre] for fibre in fibres]
    occupied = sum(any(v > cutoff for v in fibre) for fibre in fibres)
    low = sum(w for vs, ws in zip(fibres, weights) for v, w in zip(vs, ws)
              if v > cutoff)
    heat = sum(v**B for vs in fibres for v in vs)
    assert low <= F(occupied, s**3)
    assert heat >= occupied*cutoff**B
    assert sum(v > cutoff for vs in fibres for v in vs) > 50*occupied
    # A vector selected by one global character violates the local premise.
    assert F(occupied, s**3) < 1


if __name__ == "__main__":
    shell()
    jump()
    counts()
    print("BE216 moving patch, two spectral signs and fibre counts passed")
