"""RT53 finite diagnostics. Standard library, analytic controls, no Wilson draws."""
from fractions import Fraction as F
from itertools import product
from math import cos, sqrt


def increment():
    # Reference W and three independent Rademacher increments.
    rows = []
    for w, a, b, c in product((-1, 1), repeat=4):
        g, h = 2+w, 5+w+a+b+c
        rows.append(((a, b, c), F(g), F(h)))
    z = sum(g*h for _, g, h in rows)
    k = sum(g*g for _, g, _ in rows)*sum(h*h for _, _, h in rows)/z**2
    probs = {}
    for n, g, h in rows:
        probs[n] = probs.get(n, F(0))+g*h/z
    chi2 = sum((8*v-1)**2 for v in probs.values())/8
    count = sum(v*n.count(1) for n, v in probs.items())
    assert sum(probs.values()) == 1 and 0 < chi2 <= k-1
    assert 0 < (count-F(3, 2))**2 <= chi2*F(3, 4)
    print("increment chi-square, upper, tilted count", chi2, k-1, count)


def rates():
    for k in range(1, 1000):
        x = k/1000
        r = x/84
        assert (3-r)*cos(r)-81*r >= 3-x
        assert (2-r)*cos(r)-1-80*r >= 1-x
        assert (1+3*x)/(1+x+x*x) <= (2*sqrt(7)-1)/3
    # One varied factor exp(i t). At a passing center +1 the second
    # derivative of -Re P is +1. At the opposite center it is -1.
    for sign in (-1, 1):
        h = 1e-3
        sec = 2*sign*(1-cos(h))/h**2
        assert abs(sec-sign) < 1e-6
        if sign < 0:
            assert sec < -20*r
    print("curvature, Gaussian envelope and opposite-center test passed")


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


units = [tuple(int(i == j) for i in range(4)) for j in range(4)]


def action(g, w):
    inv = (g[0], -g[1], -g[2], -g[3])
    blocks = [w[i:i+4] for i in range(0, 24, 4)]
    return tuple(v for j, b in enumerate(blocks)
                 for v in (mul(g, b) if j < 3 else mul(b, inv)))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def orbit():
    # Signed coordinate axes in R^4 have the Haar first and second moments.
    # Mix two six-link orbits with both orientation conventions.
    reps = [tuple((j*j+3*j*t+2*t) % 5-2 for j in range(24)) for t in (1, 2)]
    images = [[action(g, w) for g in units] for w in reps]
    for w, block in zip(reps, images):
        for i, x in enumerate(block):
            for j, y in enumerate(block):
                assert dot(x, y) == (i == j)*dot(w, w)

    def average(v):
        return tuple(sum(F(dot(v, x)*x[i], 8)
                         for block in images for x in block) for i in range(24))

    for j in range(24):
        v = tuple(int(i == j) for i in range(24))
        for g in units:
            assert average(action(g, v)) == action(g, average(v))
    assert F(43, 4*24) > F(4, 9)
    # Large principal blocks by themselves cannot certify rank two.
    copied = ((1, 1), (1, 1))
    assert all(row[i] == 1 for i, row in enumerate(copied))
    assert all(dot(row, (1, -1)) == 0 for row in copied)
    print("orbit isometry, covariance commutation and copied-sign control passed")


if __name__ == "__main__":
    increment()
    rates()
    orbit()
