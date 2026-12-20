"""PX105 checks. Rational margins, then deterministic floating rotation tests."""
from fractions import Fraction as Q
from math import cos, pi, sin, sqrt
from random import Random

q = Q
cut = q(58, 100)
bound = q(1355, 1000)
assert q(3, 2)-cut/4 == bound
assert (q(256, 100)**2)*(1-cut/q(3, 2)) > 4
assert (q(238, 100)**2)*(1-cut/2) > 4
# 0.2928 < 1 - 1/sqrt(2) < 0.293.
assert (1-q(2928, 10000))**2 > q(1, 2) > (1-q(293, 1000))**2
assert q(256, 600)-q(2928, 10000) < q(14, 100)
assert q(238, 300)-q(2928, 10000) < q(51, 100)
assert q(5, 36)*q(2, 9) < q(18, 100)**2
assert 2*(q(1, 18)+q(18, 100))**2 < q(34, 100)**2
assert (q(465, 1000)-q(14, 100))*(q(62, 100)-q(51, 100)) > q(17, 100)**2
small = q(1172, 1000) + q(31, 100)*cut
assert small < bound
print("divided score bounds, small and large W:", small, bound)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def scale(c, x):
    return tuple(c*a for a in x)


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def project(m, n):
    return sub(m, scale(dot(m, n), n))


def unit(x):
    return scale(1/sqrt(dot(x, x)), x)


def multiply(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


# The six signed coordinate directions integrate first and second moments
# on the imaginary sphere exactly. Radial cancellation holds pairwise.
axes = [(0,) + tuple(s*(i == j) for i in range(3))
        for j in range(3) for s in (-1, 1)]
randomizer = Random(105)
residuals = []
for _ in range(64):
    ns = [unit(tuple(randomizer.uniform(-1, 1) for _ in range(4))) for _ in range(5)]
    ms = [scale(.45, project(tuple(randomizer.uniform(-1, 1) for _ in range(4)), n))
          for n in ns]
    cases = []
    for axis in axes:
        directions, mids, radii = [], [], []
        for i, (n, mid) in enumerate(zip(ns, ms)):
            rotation = (cos(i*pi/4),) + scale(sin(i*pi/4), axis[1:])
            d = multiply(rotation, n)
            new = project(mid, d)
            directions.append(d)
            mids.append(new)
            radii.append(sqrt(1-dot(new, new)))
            residuals.extend((abs(dot(d, d)-1), abs(dot(new, d))))
        cases.append((directions, mids, radii))
    for i in range(5):
        t = [0, 1/6, 1/3, 1/6, 0][i]
        avg = tuple(sum(v[1][i][a] for v in cases)/6 for a in range(4))
        residuals.extend(map(abs, sub(avg, scale(1-t, ms[i]))))
    for i in range(4):
        for a, b in zip(cases[::2], cases[1::2]):
            residuals.append(abs(a[2][i]-b[2][i]))
            mean_dot = sum(dot(v[0][i], v[0][i+1]) for v in (a, b))/2
            residuals.append(abs(mean_dot-dot(ns[i], ns[i+1])/sqrt(2)))
assert max(residuals) < 1e-12
print("64 shared-rotation controls, maximum floating residual < 1e-12")

