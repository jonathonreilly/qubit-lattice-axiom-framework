"""Exact diagnostics for SH318. Local Wilson algebra and powers only."""
from fractions import Fraction as F
from itertools import product

one = (1, 0, 0, 0)
zero = (0, 0, 0, 0)
basis = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
signs = (1, 1, -1, -1)


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def scale(a, x):
    return tuple(a * v for v in x)


def bar(x):
    return (x[0], -x[1], -x[2], -x[3])


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e - b*f - c*g - d*h, a*f + b*e + c*h - d*g,
            a*g + c*e + d*f - b*h, a*h + d*e + b*g - c*f)


def word(xs):
    q = one
    for x in xs:
        q = mul(q, x)
    return q


def imag(x):
    return (0,) + x[1:]


def cross(x, y):
    return imag(mul(imag(x), imag(y)))


def oriented(xs):
    return [x if s == 1 else bar(x) for x, s in zip(xs, signs)]


def derivative(xs, i, b):
    """Derivative at edge i under x -> exp(t b) x before any inversion."""
    return word(oriented([mul(b, x) if e == i else x for e, x in enumerate(xs)]))


def unit(x):
    a = dot(x, x)
    return (F(1-a, 1+a),) + tuple(F(2*v, 1+a) for v in x[1:])


def wilson():
    for i, b, h in product(range(4), basis, basis):
        d = derivative([one] * 4, i, b)
        assert d == scale(signs[i], b)
        assert dot(b, cross(h, d)) == 0
    # A color mismatch destroys the cancellation at the identity.
    assert dot(basis[1], cross(basis[2], derivative([one]*4, 0, basis[0]))) != 0

    # -Re(U_p) differentiated once, then along a second set of links.
    # On one edge the second differentiation is ordered.
    for i, j, b, a in product(range(4), range(4), basis, basis):
        tangent = [one]*4
        tangent[j] = a
        hessian = -derivative(tangent, i, b)[0]
        assert hessian == signs[i]*signs[j]*dot(a, b)
        # Temporal crossing at identity gives a negative mixed derivative.
        assert -dot(mul(b, one), a) == -dot(b, a)
    assert -derivative([one, one, basis[0], one], 0, basis[0])[0] != 1

    xs = [unit(x) for x in [(0, 1, 2, 3), (0, -2, 1, 0),
                            (0, 1, -3, -2), (0, -1, 2, 0)]]
    p = word(oriented(xs))
    assert dot(p, p) == 1
    # The derivative on the curvature in (7) survives away from identity.
    residual = []
    for i, h in product(range(4), basis):
        value = sum(dot(b, cross(h, derivative(xs, i, b))) for b in basis)
        residual.append(value)
    assert any(residual)
    # Compare the derivative of half the squared chord to the trace derivative.
    for i, b in product(range(4), basis):
        d = derivative(xs, i, b)
        assert dot(add(p, scale(-1, one)), d) == -d[0]

    # Prefix subtraction of open quaternion products, retaining all orders.
    ys = [bar(x) for x in xs[::-1]]
    lhs = add(word(xs), scale(-1, word(ys)))
    rhs = zero
    for i, (x, y) in enumerate(zip(xs, ys)):
        bx, by = word(xs[:i]), word(ys[:i])
        diff = add(x, scale(-1, y))
        rhs = add(rhs, diff, mul(add(bx, scale(-1, by)), add(x, scale(-1, one))),
                  mul(add(by, scale(-1, one)), diff))
    assert lhs == rhs
    assert lhs != add(*(add(x, scale(-1, y)) for x, y in zip(xs, ys)))


def harmonic():
    # Solve the scalar boundary problem backwards by the two-neighbor law.
    for k, z in product((2, 3, 8, 11), (F(0), F(1, 13), F(3), F(12))):
        h = [F(0)] * (k+1)
        h[-2] = F(1)
        for j in range(k-1, 0, -1):
            h[j-1] = (2+z)*h[j] - h[j+1]
        h = [x/h[0] for x in h]
        a = [F(2*i*i-5*i+3, i+3) for i in range(k+1)]
        g = [x-y for x, y in zip(h, a)]
        value = sum((h[i+1]-h[i])*(g[i+1]-g[i]) for i in range(k))
        value += z*sum(h[i]*g[i] for i in range(1, k))
        assert value == h[-2]*a[-1]
        assert 0 < h[-2] <= F(1, k)
        assert value != -h[-2]*a[-1]


def powers():
    a, w, r = F(21, 100), F(14, 100), F(6, 100)
    threshold = 2*a
    assert 4*a < 1 and w+a/2 < F(1, 4)
    assert 8*(1-(1+a)/2) > 3
    root = (1-a)/2
    costs = {
        "initial correction": F(1, 2),
        "terminal products": F(1, 2),
        "quadratic remainder": 1-2*a,
        "cubic Taylor error": 1-3*a/2,
        "two shift factors": F(1, 2)-a/4,
        "vertex tangent": 1-w-2*a,
        "vertex test derivative": 1-w-3*a/2,
        "low projection": root + min(w/4, a/4, w-a/2, F(1, 2)-w-a),
        "near time ends": F(1, 2)-r,
        "heat term": root + min(r/2, F(1, 4)-w),
        "action error": 1-2*r-7*a/4,
        "interior derivative": 1-2*r-a,
    }
    assert min(costs.values()) > threshold
    # Omitting the color cancellation leaves an insufficient derivative bound.
    assert F(1, 2)-2*r-a/2 < threshold
    assert F(2, 5) < F(41, 100) < threshold < F(1, 2)
    print("smallest exponent carrying logarithms", min(costs.values()))
    print("terminal exponent", threshold)


if __name__ == "__main__":
    wilson()
    harmonic()
    powers()
    print("local Wilson, derivative and harmonic identities exact")
