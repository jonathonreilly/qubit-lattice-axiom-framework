"""Taylor coefficients by quaternion product vs. the top-face velocity argument."""
from fractions import Fraction as F

zero = (0, 0, 0, 0)


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def scale(a, x):
    return tuple(a*i for i in x)


def conj(x):
    return x[:1] + scale(-1, x[1:])


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)


def ad(x, y):
    return mul(mul(x, y), conj(x))


def bracket(x, y):
    return add(mul(x, y), scale(-1, mul(y, x)))


def path(x, v):
    # Taylor coefficients of exp(t v) x through order 2.
    return (x, mul(v, x), scale(F(1, 2), mul(v, mul(v, x))))


def product(a, b):
    return tuple(add(*(mul(a[j], b[i-j]) for j in range(i+1)))
                 for i in range(3))


def unit(v):
    t = sum(x*x for x in v)
    return (F(1-t, 1+t),) + tuple(F(2*x, 1+t) for x in v)


def check(i):
    x, y, z, h = [unit((k, k-2, 2*k+1)) for k in range(i, i+4)]
    w, wp, a_h = (0, i, 2, -3), (0, 1, i, 4), (0, -1, 3, i)
    t = product(path(x, w), path(y, zero))
    t = product(t, tuple(map(conj, path(z, wp))))
    p0, p1, p2 = product(t, tuple(map(conj, path(h, a_h))))
    a, b = ad(mul(p0, h), wp), ad(p0, a_h)
    v = add(w, scale(-1, a), scale(-1, b))
    assert p1 == mul(v, p0)
    naive = add(mul(v, v), scale(-1, bracket(v, b)))
    full = add(naive, scale(-1, bracket(add(w, scale(-1, a)), a)))
    assert scale(2, p2) == mul(full, p0)
    assert scale(2, p2) != mul(naive, p0)


if __name__ == "__main__":
    for j in range(1, 18):
        check(j)
    print("Top mixed face: exact second derivatives agree, missing bracket detected.")
