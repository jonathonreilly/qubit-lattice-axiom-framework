"""CA206b. SU(2) arc diagnostics. Python 3, standard library only."""
from math import cos, exp, fsum, pi, sin, sqrt


def dot(x, y):
    return fsum(a*b for a, b in zip(x, y))


def unit(x):
    return tuple(a/sqrt(dot(x, x)) for a in x)


def bar(x):
    return (x[0], -x[1], -x[2], -x[3])


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def bessel(n, r):
    term = 1.
    for j in range(1, n+1):
        term *= r/(2*j)
    total = term
    for j in range(1, 90):
        term *= r*r/(4*j*(j+n))
        total += term
    return total


def norm(r):
    return 2*bessel(1, r)/r if r else 1.


def scalar(n, r):
    return bessel(n+1, r)/bessel(1, r)


def close(a, b, eps=2e-11):
    assert abs(a-b) <= eps*max(1., abs(a), abs(b)), (a, b)


# Direct integration of the density of the two incident temporal factors
# over a common gauge. S^3 in polar coordinates with Haar radial quadrature
# of the second kind and Gauss-Legendre times longitude on the S^2.
def latitudes(n):
    for j in range(n):
        z = cos(pi*(j+.75)/(n+.5))
        for _ in range(10):
            p, q = z, 1.
            for k in range(2, n+1):
                p, q = ((2*k-1)*z*p - (k-1)*q)/k, p
            derivative = n*(q-z*p)/(1-z*z)
            z -= p/derivative
        yield z, 1/((1-z*z)*derivative**2)


def radial(n):
    for j in range(1, n+1):
        theta = pi*j/(n+1)
        yield cos(theta), 2*sin(theta)**2/(n+1)


def gauges():
    for w, dw in radial(22):
        for z, dz in latitudes(18):
            s = sqrt((1-w*w)*(1-z*z))
            for j in range(40):
                u = 2*pi*j/40
                yield (w, s*cos(u), s*sin(u), z*sqrt(1-w*w)), dw*dz/40


def char(n, z):
    p, q = 1., 0.
    for _ in range(n):
        p, q = 2*z*p-q, p
    return p


u, v = unit((1, 3, 1, -2)), unit((3, 2, -3, 1))
a, b = unit((1, 2, 4, 1)), unit((1, 1, 2, -2))
r, s = 3.7, 4.6
Z = norm(r)*norm(s)
density = fsum(w*exp(r*dot(u, mul(a, bar(g))) + s*dot(v, mul(g, b)))
               for g, w in gauges())/Z


def spectral(z):
    return fsum((n+1)*char(n, z)*scalar(n, r)*scalar(n, s)
                for n in range(32))


z = dot(mul(u, v), mul(a, b))
close(density, spectral(z))
close(density, norm(sqrt(r*r+s*s+2*r*s*z))/Z)
assert abs(density-spectral(dot(mul(v, u), mul(a, b)))) > .01
# Integrating either temporal argument interrupts the arc.
close(fsum(w*norm(sqrt(r*r+s*s+2*r*s*x)) for x, w in radial(48))/Z, 1.)
assert abs(density-1) > .01

# Uncapped representation contraction, compared to direct Haar integrals.
for r in (0.25, 1., 6., 24.):
    for n in range(1, 21):
        moment = fsum(w*exp(r*z)*char(n, z) for z, w in radial(96))
        close(moment/((n+1)*norm(r)), scalar(n, r))
        assert 0 < scalar(n, r) <= scalar(1, r)**n + 1e-15

# Conditioning all temporal links to identity and all spatial links to
# identity except the star frame at an isolated time gives two strengths
# of 6 beta. It does not give a uniform Haar variable.
for beta in (1, 2, 4):
    r = 12*beta
    weights = [(z, w*exp(r*(z-1))) for z, w in radial(96)]
    m = fsum(z*w for z,w in weights)/fsum(w for z,w in weights)
    close(m, scalar(1, r))
    assert m > .85

# Common independent physical factors cancel in the orbit heat ratio.
# Log costs of one sign mode at fixed energy and of a fine energy grid.
from math import log1p
for t in (8, 16, 32, 64):
    massive = log1p(exp(-t))
    grid = fsum(log1p(exp(-t*(j+.5)/4096)) for j in range(4096))/4096
    assert .5*exp(-t) < massive <= exp(-t)
    assert .3 < grid*t < 1.1
print("CA206b passed: common gauge integral, order reversal control, interrupted arc, spin, pinned star, two heat controls")
