"""Exact coherent-feature checks on a four-link Wilson plaquette.

Compute mixed Gaussian moments by integrating one tensor factor at a time.
All arithmetic is integral except the final normalization and Gram checks.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

# Each tuple is a unit quaternion multiplied by 40.
S = 40
X = ((32, 24, 0, 0), (0, 0, 40, 0), (24, 0, 0, 32), (0, 24, 32, 0))
Y = ((0, 40, 0, 0), (32, 0, 24, 0), (32, 0, -24, 0), (24, 0, 0, -32))


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def value(k, x):
    """Direct noiseless evaluation, also valid for non-unit input."""
    p = (1, 0, 0, 0)
    for i, q in enumerate(x):
        p = mul(p, q if i < 2 else (q[0], -q[1], -q[2], -q[3]))
    if k == 1:
        return F(p[0], S**4)
    assert k == 2
    return F(4*p[0]**2-sum(z*z for z in p), 3*S**8)


def sign(a, b):
    if a == 0 or b == 0 or (a, b) in ((1, 2), (2, 3), (3, 1)):
        return 1
    return -1


def mixed(k, fields):
    """E of the product of solid harmonics using shared Gaussian noise.

    Conditional on the two endpoints the common record minus its first
    endpoint has mean the second endpoint. Noise is independent across
    links and real coordinates, shared across all copies of a given link.
    """
    W = 4*k*(k+2)
    # Scale by 120 to make 1/W an integer variance after dilation.
    scale = 3*S
    assert scale**2 % W == 0
    var = scale**2//W
    dim = k*len(fields)
    states = tuple(product(range(4), repeat=dim))
    coeff = {(0,)*dim: 1}
    for link in range(4):
        means = tuple(tuple(3*u for u in f[link]) for f in fields
                      for _ in range(k))

        @lru_cache(None)
        def moment(terms):
            # Gaussian integration by parts with nonzero means.
            if not terms:
                return 1
            ((i, a), *rest) = terms
            rest = tuple(rest)
            out = means[i][a]*moment(rest)
            for h, (_, b) in enumerate(rest):
                if b == a:
                    out += var*moment(rest[:h]+rest[h+1:])
            return out

        raw = {}
        for b in states:
            m = moment(tuple(enumerate(b)))
            if m:
                rev = link >= 2 and sum(j != 0 for j in b) % 2
                raw[b] = -m if rev else m
        nxt = {}
        for a, u in coeff.items():
            for b, v in raw.items():
                out = tuple(i ^ j for i, j in zip(a, b))
                term = u*v
                for i, j in zip(a, b):
                    term *= sign(i, j)
                nxt[out] = nxt.get(out, 0) + term
        coeff = nxt
    if k == 1:
        return F(coeff.get((0,)*dim, 0), scale**(4*dim))
    # H_2(q) = (3q0^2 - q1^2 - q2^2 - q3^2)/3.
    total = 0
    for ix in product(range(4), repeat=len(fields)):
        key = tuple(j for i in ix for j in (i, i))
        total += coeff.get(key, 0)*3**ix.count(0)*(-1)**(len(ix)-ix.count(0))
    return F(total, 3**len(fields)*scale**(4*dim))


def check(k):
    W = 4*k*(k+2)
    x, y = value(k, X), value(k, Y)
    ex, ey = mixed(k, (X,)), mixed(k, (Y,))
    assert x == ex and y == ey and x != y
    # Without subtracting the known endpoint the common record is biased.
    sums = tuple(tuple(u+v for u, v in zip(a, b)) for a, b in zip(X, Y))
    assert value(k, sums) != y
    xx, yy, xy = (mixed(k, pair) for pair in ((X, X), (Y, Y), (X, Y)))
    # Independent check via the radial chi-square moments on a single link.
    radial = 1+F(4, W) if k == 1 else 1+F(12, W)+F(24, W**2)
    assert x*x <= xx <= radial**4 and y*y <= yy <= radial**4
    assert xy*xy <= xx*yy
    left, right = (x-ey)/2, (y-ex)/2
    assert left+right == 0 and left-right == x-y
    quad = (x*y-x*ex-y*ey+xy)/4
    bound = (1+radial**4)/2
    assert abs(quad) <= bound
    for N in (1, 3, 17, 101):
        beta = W*N
        assert beta//W == N
        for t in (F(1, 16), -F(1, 16)):
            b = t/N
            same = 1+b*(left+right)+b*b*quad
            cross = 1+b*(left-right)-b*b*quad
            assert 0 < same <= 1+bound*b*b
            u = cross-1
            assert abs(u) < F(1, 2)
            # log(1+u) >= u-u^2 on this interval. Each replica uses b=t/N.
            assert N*(u-u*u) >= t*(x-y) - (bound+9)*t*t*F(W, beta)
            # Wrong relative sign loses the first-order correction.
            assert same != cross
    return x, y


if __name__ == "__main__":
    assert all(sum(u*u for u in q) == S*S for q in X+Y)
    for degree in (1, 2):
        print("exact feature moments passed", degree, check(degree))
