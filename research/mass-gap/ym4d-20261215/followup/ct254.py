"""CT254. Run with Python 3. Exact face identities and finite controls."""
from itertools import permutations, product
from math import exp, log, isclose


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return (b*f-c*e, c*d-a*f, a*e-b*d)


def plus(*vectors):
    return tuple(map(sum, zip(*vectors)))


def scale(s, x):
    return tuple(s*v for v in x)


def cubic(x):
    return -sum(dot(plus(*x), cross(x[i], x[j]))
                for i in range(4) for j in range(i+1, 4))


def times(p, q):
    a, b, c, d = p
    i, j, k, l = q
    return (a*i-b*j-c*k-d*l, a*j+b*i+c*l-d*k,
            a*k-b*l+c*i+d*j, a*l+b*k-c*j+d*i)


def real_cubic(x):
    # Coefficient of epsilon^3 in the exact real quaternion product.
    # A second-order scalar paired with one linear imaginary has zero real part.
    total = 0
    for missing in range(4):
        z = (1, 0, 0, 0)
        for i in range(4):
            if i != missing:
                z = times(z, (0,)+x[i])
        total += z[0]
    return total


def rotations():
    v = [(1, 0, 2), (1, -1, 3), (-4, 0, -1), (0, 2, 1)]
    w = [(2, -2, 1), (3, 0, 1), (-1, -6, 2), (4, 3, 1)]
    b = [(-1, 0, 2), (0, 1, 0), (1, 3, 2), (0, 0, 0)]
    for subset in (True, False):
        rotation_error = cubic_error = size = 0
        for p in permutations(range(3)):
            if not subset and p != (0, 1, 2):
                continue
            for s in product((-1, 1), repeat=3):
                z = [tuple(s[i]*t[p[i]] for i in range(3)) for t in w]
                x = [plus(a, c) for a, c in zip(v, z)]
                assert cubic(x) == real_cubic(x)
                skew = [cross(a, c) for a, c in zip(b, z)]
                rotation_error += dot(plus(*x), plus(*skew))
                cubic_error += cubic(x)-cubic(v)
                size += 1
        assert rotation_error == 0
        # Diagonal covariance leaves both cancellations here. An anisotropic
        # mixing of components on just one edge breaks them below.
        assert cubic_error == 0
        assert size == (48 if subset else 8)
    mixed = [w[0], (w[0][1], -w[0][0], w[0][2]), w[2], w[3]]
    x, y = ([plus(a, scale(s, c)) for a, c in zip(v, mixed)] for s in (1, -1))
    assert cubic(x)+cubic(y) != 2*cubic(v)
    assert dot(plus(*mixed), plus(*(cross(a, c) for a, c in zip(b, mixed)))) != 0


def entropy():
    # A discrete counterpart of (4), with non-stationary mean for the
    # Gaussian quadratic and a nonempty omitted part of its chart.
    support = (-2, -1, 1, 2)
    nu = (.2, .25, .45, .1)
    assert abs(dot(support, nu)) < 1e-15
    base = [exp(-x*x/2) for x in support]
    g = [a/sum(base) for a in base]
    mass = g[1]+g[2]
    a = .7
    f = [log(p)+(x+a)**2/2 for x, p in zip(support, nu)]
    q = [0., 0., .5, .5]  # map -1,1 to 1,2, counting measure

    def kl(p, r):
        return sum(x*log(x/y) for x, y in zip(p, r) if x)

    actual = kl(q, nu)+kl(nu, g)
    value = (-log(mass)+.5*(dot(q, [(x+a)**2 for x in support])-1-a*a)
             +dot(nu, f)-dot(q, f))
    assert isclose(value, actual, abs_tol=1e-14)
    assert not isclose(value+log(mass), actual)
    assert not isclose(value+2*(dot(q, f)-dot(nu, f)), actual)


def controls():
    for r in (0.0, .2, .8, 1.):
        for n in (1, 2, 7):
            # Even/odd read product is the sole nonconstant eigenfunction.
            law = [((1+r*x)/2, x) for x in (-1, 1)]
            assert isclose(sum(p*x for p, x in law), r, abs_tol=1e-15)
            assert isclose(2*log(1+r**n)-log(1+r**(2*n)),
                           -log((1+r**(2*n))/(1+r**n)**2), abs_tol=1e-15)
    for m in (100, 1000, 10000):
        assert exp(-1/m) > .98
        assert exp(-1) < .4
        assert (m**(1/12))**12 <= 1.00001*m


if __name__ == "__main__":
    rotations()
    entropy()
    controls()
    print("CT254 face, entropy and sign checks passed")
