"""Finite algebra checks for TC105. Python 3 standard library, no sampling."""
from fractions import Fraction as Q
from itertools import product
from math import exp, sqrt

def dot(x, y):
    return sum(a * b for a, b in zip(x, y))

def add(x, y):
    return tuple(a + b for a, b in zip(x, y))

def scale(a, x):
    return tuple(a * b for b in x)

def unit(x):
    return scale(1 / sqrt(dot(x, x)), x)

def perpendicular(*vectors):
    basis = []
    for x in vectors:
        for v in basis:
            x = add(x, scale(-dot(x, v), v))
        if dot(x, x) > 1e-18:
            basis.append(unit(x))
    return basis

def rotate():
    axes = [tuple(float(i == j) for i in range(4)) for j in range(4)]
    cases = 0
    worst = 0
    for a, b, c, e in product(range(4), repeat=4):
        m1, m2 = axes[a], axes[b]
        n1 = unit(add(axes[(a + 1) % 4], scale(c, axes[(a + 2) % 4])))
        n2 = unit(add(axes[(b + 1) % 4], scale(e, axes[(b + 3) % 4])))
        w1 = perpendicular(m1, m2, n1, *axes)[-1]
        t = add(w1, scale(-dot(w1, n2), n2))
        w2 = unit(t) if dot(t, t) > 1e-18 else perpendicular(m2, n2, *axes)[-1]
        assert dot(w1, w2) + 1e-12 >= abs(dot(n1, n2))
        for r1, r2 in product((0.5, 1.), repeat=2):
            d1, d2 = scale(r1, n1), scale(r2, n2)
            F = dot(n1, d1) + dot(d1, d2) + dot(d2, n2)
            crossed = 0.
            for sign in (-1, 1):
                v1 = add(scale(.5, n1), scale(sign * sqrt(.75), w1))
                v2 = add(scale(-.5, n2), scale(sign * sqrt(.75), w2))
                assert abs(dot(v1, m1)) + abs(dot(v2, m2)) < 1e-12
                assert abs(dot(v1, v1)-1) + abs(dot(v2, v2)-1) < 1e-12
                x, y = scale(r1, v1), scale(r2, v2)
                crossed += (dot(n1, x) + dot(x, y) - dot(y, n2)) / 2
            cost = 2 * (F - crossed)
            assert cost <= 1 + r1 + r2 + 1e-12
            worst = max(worst, cost)
            cases += 1
    assert abs(worst - 3) < 1e-12
    print("rotation cases", cases, "largest score cost %.9g" % worst)

def algebra():
    # For z in [-1, 1], (3/2-z)^2 - (2-2z) = (z-1/2)^2.
    for j in range(-100, 101):
        z = Q(j, 100)
        assert (Q(3,2)-z)**2 - (2-2*z) == (z-Q(1,2))**2
    assert 2*(3-Q(3,2)) == 3
    print("zero-field three-step log cross ratio coefficient 3")
    for j in range(101):
        x = Q(j, 100)
        for t in (1, 2, 3, 13, 54):
            assert (1 - x**3) * x**(2*t) * t <= 3 * (1 - x**t)
            assert (1 - x**t)**2 <= 1 - x**t
        # x plays the role exp(-2 beta) for the exact angular price.
        assert 4*x**3 <= 1 + x + x**2 + x**3
        assert (1 + x + x**2 + x**3)**2 >= 1
        # entropy cancellation with alpha=x
        assert 2*(1-x) + 1-x*x <= 4*(1-x)
    for beta in (1., 4., 8., 20.):
        z = lambda t: (1 - exp(-2*t))/(2*t)
        assert abs(z(beta)/z(4*beta) - 4/sum(exp(-2*beta*i) for i in range(4))) < 1e-12
        print("beta", beta, "three-step loss/3 %.8g, one-step loss %.8g"
              % (2/(3*(1 + 4*exp(1.5*beta))), 2/(1 + exp(2*beta))))

def bit():
    # At unit physical lag, persistence 1/2 or 1-1/m. The latter has
    # energy -log(1-1/m) decreasing to zero. Duplicate the full bit path.
    for m in (10, 1000, 1000000):
        p = Q(1, m*m)
        for rho in (Q(1, 2), 1-Q(1, m)):
            masses = [1-p, p]
            joint = [[masses[i]*((i==j)*rho+(1-rho)*masses[j])
                      for j in range(2)] for i in range(2)]
            assert sum(map(sum,joint)) == 1 and joint[0][1] == joint[1][0]
            escape = joint[1][0]/p
            assert escape == (1-p)*(1-rho)
            assert (escape >= Q(1, 3)) == (rho == Q(1, 2))
            duplicate = {(i, i): masses[i] for i in range(2)}
            for axis in (0, 1):
                retained = sum(v for k, v in duplicate.items() if k[axis] == 1)
                assert duplicate[1, 1] / retained == 1
            assert masses[0] == 1-p
            print("rare mass", p, "relative temporal escape", escape, "duplicate redraw loss 0")

if __name__ == "__main__":
    rotate()
    algebra()
    bit()
