"""Finite checks for MAT50. Standard library. No Wilson sampling."""
from cmath import cos, sin, cosh, sinh, exp
from fractions import Fraction as Q
from math import expm1, atan, cosh as ch, sinh as sh, hypot, pi, sqrt

def transpose(a):
    return list(zip(*a))

def mult(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in transpose(b)] for row in a]

def power_sum(a, p):
    """Sum of p-th singular powers for p a power of two >=2."""
    b = mult(transpose(a), a)
    while p > 2:
        b = mult(b, b)
        p //= 2
    return b[0][0]+b[1][1]

def tilted(a, k, t):
    return [[x+t*y for x, y in zip(r, s)] for r, s in zip(a, k)]

def schatten():
    # A has eigenvalues 3/4 and 1/4, and |K|=I/4.
    a = [[Q(1, 2), Q(1, 4)], [Q(1, 4), Q(1, 2)]]
    k = [[0, Q(1, 4)], [Q(-1, 4), 0]]
    assert mult(a, k) != mult(k, a)
    t = Q(1, 10)
    for p in [2, 4, 8, 16, 32]:
        base = Q(3, 4)**p+Q(1, 4)**p
        assert power_sum(a, p) == base
        assert power_sum(k, p) <= base
        bound = base*(1+2*t*t)**(p//2)
        assert power_sum(tilted(a, k, t), p) <= bound
        assert power_sum(tilted(a, a, t), p) > bound
    # For an indefinite real part, the norm of A+tK becomes 1+t.
    a, k = [[1, 0], [0, -1]], [[0, 1], [-1, 0]]
    assert power_sum(tilted(a, k, t), 16) > 2*(1+2*t*t)**8
    print("rational Schatten 2,4,8,16,32; caught even mark and indefinite base")

def edges(left, right, bottom, top, n):
    corners = [complex(left, bottom), complex(right, bottom),
               complex(right, top), complex(left, top)]
    for a, b in zip(corners, corners[1:]+corners[:1]):
        for j in range(n+1):
            yield a+(b-a)*(j/n)

def outer():
    a, b, r, t = 3, 5, 1.125, 6.5
    lo, hi = -atan(a/(r*b)), atan(b/(r*a))
    margin = float("inf")
    for w in edges(-3, 3, lo, hi, 256):
        x = 1j*a*cosh(w)+r*b*sinh(w)
        y = 1j*b*cosh(w)-r*a*sinh(w)
        # Y represents a grouped pair. On the bottom the imaginary X vanishes.
        time = t-abs(x.imag)-abs(y.imag)
        first = abs(x.real)-abs(y.imag)
        grouped = abs(y.real)-abs(x.imag)
        if abs(w.imag-lo) < 1.e-10:
            assert abs(x.imag) < 1.e-12
            margin = min(margin, max(time, grouped))
        else:
            margin = min(margin, max(time, first))
    assert margin > 0
    # With r=1 a large real u at the upper endpoint has no margin.
    w = 3+1j*atan(b/a)
    x = 1j*a*cosh(w)+b*sinh(w)
    y = 1j*b*cosh(w)-a*sinh(w)
    assert max(t-abs(x.imag), abs(x.real)-abs(y.imag)) < 1.e-11
    print("outer sampled minimum margin %.6f; caught r=1" % margin)

def inner():
    a, b, j = 3, 8, 2
    q = a+1j*b
    theta = .83
    eps, delta = .0002, .04
    def shift(w):
        return a+(q-a)*exp(eps*(w-theta)**2)-delta*(w-theta)**2
    assert abs(shift(theta)-q) < 1.e-13
    def test(w, z):
        x, y = z*cos(w), z*sin(w)
        # Direct gaps use different arithmetic from the stable identities.
        g1 = abs(x.real)-hypot(y.imag, j)
        g2 = abs(y.real)-hypot(x.imag, j)
        v = w.real
        c, s = cos(v).real, sin(v).real
        h1 = (z.real*c)**2-(z.imag*s)**2-j*j
        h2 = (z.real*s)**2-(z.imag*c)**2-j*j
        return max(g1, g2), max(h1, h2)
    margins = [test(w, shift(w)) for w in edges(0, pi/2, -16, 16, 160)]
    gap, squared = map(min, zip(*margins))
    assert min(gap, squared) > 0
    assert max(test(pi/4+16j, q)) < 0
    x, y = q*cos(theta), q*sin(theta)
    assert max(abs(x.real)-abs(y.imag), abs(y.real)-abs(x.imag)) < 0
    print("inner sampled minimum gap %.3e; squared %.6f; caught constant radius"
          % (gap, squared))

def spectra():
    # Each failed test is evaluated on an actual momentum vector.
    assert max(1, 1, 1) <= 1 < hypot(1, 1)
    x = .7
    assert hypot(x, x) < 1 < hypot(x, x, x)
    mass = 1.3
    for s in [-1.6, -.37, .5, 1.7]:
        # On-shell p=-M sinh(s) minimizes the boosted energy.
        def boost(p, m):
            return hypot(m, p)*ch(s)+p*sh(s)
        p = -mass*sh(s)
        assert abs(boost(p, mass)-mass) < 2.e-14
        assert min(boost(p+z, mass) for z in [-.01, .01]) > mass
        assert boost(0, mass) > mass
        assert boost(0, 0) == 0
        assert 0 < boost(1.e-6, 0) < boost(1.e-4, 0)
    print("component and pair counterexamples; massive shell, clock, zero sign, massless edge")


def calibration():
    # Normalize by A^2. Use exact spatial powers and one synthetic root,
    # never a measured Wilson value. The temporal factor decreases after 1.
    b = Q(1)
    f = (b*b/12)**6
    k = Q(6795, 10000)**2*Q(804, 1000)
    assert 0 < f < k
    def phi(x):
        return ((1+expm1(-4*x)) * expm1(-x)**2
                * (expm1(-x/8)/(x/8))**2)
    root = 1.25
    q = float(k)*phi(root)
    c = 1.1
    h = hypot(c, float(b))
    rhs = float(k)*phi(h)+float(f)*(phi(c)-phi(h))
    assert c < root and rhs < q < float(k)*phi(c)
    # A vanishing filter at zero momentum is essential in (13).
    assert float(k)*phi(h)+phi(c)-phi(h) > q
    # Exact comparison on three unequal rational momenta in the unit ball.
    p = [Q(1, 2), Q(1, 3), Q(3, 4)]
    r2 = sum(x*x for x in p)
    w = (p[0]*p[1]*p[2]/8)**4
    assert w <= (r2/12)**6 <= f
    print("synthetic root %.2f, smaller c %.2f, normalized bound/q %.6f; caught missing filter"
          % (root, c, rhs/q))

if __name__ == "__main__":
    schatten()
    outer()
    inner()
    spectra()
    calibration()
