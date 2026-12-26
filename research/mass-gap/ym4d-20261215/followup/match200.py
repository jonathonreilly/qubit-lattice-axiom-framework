"""Finite controls for MT200. Python 3, standard library, no sampling."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import acosh, cos, exp, isclose, pi, sin, sinh
from cmath import exp as cexp


def close(a, b):
    assert isclose(a, b, abs_tol=4e-12, rel_tol=4e-12), (a, b)


# A deterministic SU(2) field at the four positive links of a vertex.
# Half trace is the real part. All unlisted links are identity.
def multiply(a, b):
    w, x, y, z = a
    t, u, v, h = b
    return (w*t-x*u-y*v-z*h, w*u+x*t+y*h-z*v,
            w*v+y*t+z*u-x*h, w*h+z*t+x*v-y*u)


def inverse(a):
    return (a[0], -a[1], -a[2], -a[3])


one = (1, 0, 0, 0)
star = [one, (0, 1, 0, 0), (F(3, 5), 0, F(4, 5), 0),
        (F(5, 13), 0, 0, F(12, 13))]
for a in star:
    assert multiply(a, inverse(a)) == one


def clover(i, j):
    # Four signed elementary loops from the origin, summed without signs.
    # Their middle links are unlisted and thus identity.
    return sum(1 - multiply(a, inverse(b))[0]
               for a in (star[i], one) for b in (star[j], one))


def mark(p):
    return clover(p[0], p[2]) - clover(p[1], p[2])


assert mark((0, 1, 2, 3)) != 0
assert sum(mark(p) for p in permutations(range(4))) == 0
for p in permutations(range(4)):
    assert mark(p) == -mark((p[1], p[0], p[2], p[3]))
assert sum(clover(i, j) for i, j in permutations(range(4), 2)) > 0


# The swap shear has a two-point kernel on even frequency grids. On a
# section, a uniform image density relative to full-grid Haar loses two.
s = 16
pairs = list(product(range(s), repeat=2))


def shear(x, y):
    return ((x-y) % s, (x+y) % s)


fibers = Counter(shear(i, j) for i, j in pairs)
assert set(fibers.values()) == {2}
section = {shear(*p): p for p in pairs}
assert len(section) * 2 == s*s
assert len({shear(*p) for p in section.values()}) == len(section)
assert len(section) < s*s  # reject a multiplicity-one pullback
for i in range(s):
    assert {(i+j) % s for j in range(s)} == set(range(s))


# Free lattice Gaussian. Direct Fourier inversion on a periodic time
# interval compared with the two geometric images of the infinite law.
for mu in (0.0, 1.25):
    for M in (8, 32):
        for k in ((.125, .25, .4), (1., .25, .5)):
            p = [a/M for a in k]
            d = (mu/M)**2 + 4*sum(sin(t/2)**2 for t in p)
            omega = acosh(1 + d/2)
            assert max(abs(sin(t/2)) for t in p) <= sinh(omega/2) + 1e-13
            if mu:
                assert M*omega > 1
            else:
                assert M*omega <= sum(t*t for t in k)**.5 + 1e-10
            n = 119
            q = [2*pi*j/n for j in range(n)]
            density = [1/(d+4*sin(t/2)**2) for t in q]

            def lag(l):
                return sum(cos(l*t)*a for t, a in zip(q, density))/n

            for l in (0, 1, 4, 17, n-1):
                images = (exp(-l*omega)+exp(-(n-l)*omega))
                close(lag(l), images/(2*sinh(omega)*(1-exp(-n*omega))))
            assert lag(4) > exp(-4*omega)/(2*sinh(omega))  # omitted return arm
            # Middle differences are odd. Their noncontact correlations
            # are negative, including at the last disjoint lag.
            for l in range(3, n-2):
                diff = 2*lag(l)-lag(l-2)-lag(l+2)
                close(diff, sum(4*sin(t)**2*cos(l*t)*a
                                for t, a in zip(q, density))/n)
                assert diff < 0 < lag(l)
            assert max(4*sin(t)**2*a for t, a in zip(q, density)) <= 4.000001
            assert density[0] > 4  # false uniform scalar bound
            # One corner mode, normalized counting in a momentum cell
            # of volume M^-3. The coherent factor is computed twice.
            y = 1/(2*sinh(omega)*M**3)
            gain = 1
            for a in p:
                direct = abs(sum(cexp(1j*j*a) for j in range(M)))**2/M
                close(direct, (sin(M*a/2)/sin(a/2))**2/M)
                gain *= direct
            assert M**3/4 < gain <= M**3
            assert .1 < M**2*y < 2
            assert .025 < y*gain/M < 2
            # A static sign of amplitude M^-3/2 in each site reading.
            close((M**3 * M**(-1.5) / (M**3)**.5)**2, 1)


# Exact one-color Gaussian check of the singlet order. Isserlis pairings
# of 2n variables are evaluated by a recurrence, with cross covariance r.
def moment(i, j, r):
    if i < 0 or j < 0:
        return 0
    if i == 0:
        return 1 if j == 0 else (j-1)*moment(0, j-2, r)
    return (i-1)*moment(i-2, j, r) + j*r*moment(i-1, j-1, r)


for r in (F(1, 5), F(-2, 3)):
    assert (moment(2, 2, r)-1)/2 == r*r
    assert abs(moment(1, 1, r)) > r*r  # fails without rank two
print("MT200 finite controls passed")
