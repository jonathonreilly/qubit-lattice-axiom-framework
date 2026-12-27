"""Finite PS224 controls. Run python3 -I physical224.py with assertions."""
from fractions import Fraction as Q
from itertools import product


def powers():
    # A positive price b means O(R**(-b)). A strict inequality absorbs logs.
    a, h = Q(31, 16), Q(5, 16)
    d = Q(5, 8)
    v, rho = a - Q(1, 2), a - Q(3, 2)
    assert a - 1 - 2*d >= -d/2               # block transfer
    w = min(a - (1-d/2), 2*a-2)
    b = w - 1

    def rough(w, b):
        first = min(w+b-1, a+w-1)
        second = min(2*w, 3*w-1, a+2*w-1)
        change = w-max(0, 1-b)
        return min(first, second/2, change)

    b = rough(w, b)
    assert min(b, w/2) >= Q(1, 2)
    assert 2*a >= a+Q(3, 2)                 # epsilon**2 d**2 <= epsilon sqrt(d)
    for _ in range(3):
        b = rough(v, b)
    assert b >= v

    # Inner summed inequality. The second coefficient includes log(2R).
    tail = 4-a                               # epsilon times this tail <= R**-4
    first = min(3*v-2, a+2*v-2, a+v-1)
    second = min(4*v, 6*v-2, a+3*v-2)
    assert first >= tail and second > 2*tail
    assert 2*v-1 < 2                         # absolute L1 would fail
    assert a+3*v-3 < 2*tail                  # one more R instead of the log fails

    # Outer derivative, change of tree and smoothing
    assert min(a+rho, 2*v, (a+2*v-1+h)/2) >= tail
    assert (a+2*v-1)/2 < tail                # removing the 1/h gain fails
    smooth = v
    for _ in range(2):
        smooth = min(2, v+1, rho+smooth, tail)
    assert smooth == 2
    assert min(a+h/2, rho+smooth) >= tail

    # Local polynomial terms
    assert min(a-Q(3, 2)*h+v, a+v-h) >= a
    assert min(4*v, a+2*v-h) >= 2*a
    assert min(2*a+h, 3*a-3*h, 4*a, 2*a-4*h+v) >= 4
    assert 2*a < 4                           # discarding the scalar correction fails
    assert 2*a-4*h < 4                       # estimating its polynomial absolutely fails
    # Prices below are affine in x for t = R**x. Check both endpoints.
    for x in (Q(7, 8), Q(1)):
        assert min(v+x, rho+smooth, tail) >= 2
        assert min(v+3*x, a+4*x) >= 2+2*x    # mixed derivative
        target = 2+2*x
        assert min(2*x, a) + tail >= target
        assert min(2*x, a) + 2*a-3*h >= target
        assert a-2*h+min(v+2*x, 3*x, a+2*x) >= target
    assert min(a-2*Q(7, 8), 3*a/4-Q(7, 8)) >= Q(3, 16)


def projection():
    # Rational quadrature of the standard Gaussian. Exact on degrees 0 through 7.
    weights = {0: Q(7, 18), 1: Q(1, 4), -1: Q(1, 4), 2: Q(1, 20), -2: Q(1, 20),
               3: Q(1, 180), -3: Q(1, 180)}
    assert [sum(w*x**n for x, w in weights.items()) for n in range(8)] == [1, 0, 1, 0, 3, 0, 15, 0]
    for outside in (-1, 1):
        kappa, lam = Q(2, 7), Q(1, 9)
        q, q_rhs, missed, fourth, fourth_rhs, equal_color = [Q(0)]*6
        for x, y in product(weights, repeat=2):
            weight = weights[x]*weights[y]
            h1 = Q(2+outside, 8) + lam*(y*y-1)
            h2 = Q(outside, 5)
            f, g = h1+x, h2+y
            smooth = Q(3, 11) + kappa*x
            q += weight*f*g*smooth
            q_rhs += weight*(h1*g*smooth+kappa*g)
            missed += weight*h1*g*smooth
            fourth += weight*f*f*g*g
            fourth_rhs += weight*(1+h1*f*g*g+h2*g)
            equal_color += weight*(f*f*smooth-h1*f*smooth-kappa*f)
        assert q == q_rhs and q != missed    # deleting the smooth derivative fails
        assert fourth == fourth_rhs and fourth != 1
        assert equal_color != 0              # deleting a same-color contraction fails


def quat(x, y):
    a, b, c, d = x
    w, u, v, z = y
    return (a*w-b*u-c*v-d*z, a*u+b*w+c*z-d*v,
            a*v-b*z+c*w+d*u, a*z+b*v-c*u+d*w)


def star(x):
    return (x[0], -x[1], -x[2], -x[3])


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def subtract(x, y):
    return tuple(a-b for a, b in zip(x, y))


def adj(x, e):
    return quat(quat(x, e), star(x))


def rotation():
    # Differentiate the two incidences directly in a pair of rational frames.
    one, zero = (1, 0, 0, 0), (0, 0, 0, 0)
    e = (0, 1, 0, 0)
    g = (Q(3, 5), 0, Q(4, 5), 0)
    y = (Q(5, 13), 0, 0, Q(12, 13))
    for link in (one, g):
        # Alternative frame y*link. An insertion after prefix y, at the
        # positive-link tail, contributes y*e*link. The old frame is g.
        alt = quat(y, link)
        alt_dot = quat(y, quat(e, link))
        g_dot = quat(e, g)
        rel = quat(alt, star(g))
        rel_dot = add(quat(alt_dot, star(g)), quat(alt, star(g_dot)))
        actual = add(quat(quat(rel_dot, e), star(rel)), quat(quat(rel, e), star(rel_dot)))
        target, source = adj(rel, e), adj(y, e)
        difference = subtract(source, target)
        predicted = subtract(quat(difference, target), quat(target, difference))
        assert predicted == actual
        assert (actual == zero) == (link == g)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    powers()
    projection()
    rotation()
    print("PS224 finite controls passed for powers, local projection and relative rotation")
