"""WS36 finite algebra checks with rational quaternions. Standard library only."""
from fractions import Fraction as Q
from random import Random

rng = Random(36036)
one = (Q(1), Q(0), Q(0), Q(0))
zero = (Q(0),) * 4


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def add(*args):
    return tuple(map(sum, zip(*args)))


def scale(x, a):
    return tuple(x * t for t in a)


def sub(a, b):
    return add(a, scale(-1, b))


def conj(a):
    return (a[0], -a[1], -a[2], -a[3])


def imag(a):
    return (Q(0),) + a[1:]


def mul(a, b):
    s, x, y, z = a
    t, u, v, w = b
    return (s*t-x*u-y*v-z*w, s*u+x*t+y*w-z*v,
            s*v+y*t+z*u-x*w, s*w+z*t+x*v-y*u)


def act(a, b):
    return mul(mul(a, b), conj(a))


def sample():
    x = (Q(0),) + tuple(Q(rng.randrange(-5, 6), 6) for _ in range(3))
    r = dot(x, x)
    return scale(1 / (1 + r), add(scale(1-r, one), scale(2, x)))


def path(xs):
    p = one
    for x in xs:
        p = mul(p, x)
    return p


def data(xs, ys):
    X, Y = path(xs), path(ys)
    W = mul(X, conj(Y))
    A = B = zero
    for i, (x, y) in enumerate(zip(xs, ys)):
        z = imag(mul(x, conj(y)))
        A = add(A, act(path(xs[:i]), z))
        B = add(B, act(path(ys[:i]), z))
    return X, Y, W, A, B, sub(A, B), sub(sub(W, one), A)


def product_derivative(xs, ys):
    # Differentiate the real product by Leibniz, without transporting colors.
    total = 0
    for i, (x, y) in enumerate(zip(xs, ys)):
        tangent = sub(scale(dot(x, y), x), y)
        total += path(xs[:i] + [tangent] + xs[i+1:])[0]
    return total


def check_paths():
    count = wrong = 0
    for m in (2, 3, 6, 11, 17):
        xs, ys = ([sample() for _ in range(m)] for _ in range(2))
        X, Y, W, A, B, D, N = data(xs, ys)
        assert dot(W, W) == 1
        assert product_derivative(xs, ys) == mul(A, X)[0]
        assert -product_derivative(ys, xs) == mul(B, Y)[0]
        for i in range(1, m):
            x, y, w, _, _, d, u = data(xs[:i], ys[:i])
            _, _, v, _, b, e, t = data(xs[i:], ys[i:])
            assert W == mul(act(x, v), w)
            assert D == add(d, act(x, e), sub(act(x, b), act(y, b)))
            cross = mul(act(x, sub(v, one)), sub(w, one))
            assert N == add(u, act(x, t), cross)
            wrong += W != mul(w, act(x, v))
            count += 1
    assert wrong > 0
    print("rational path splits", count, "reversed orders detected", wrong)


def check_circle():
    checks = 0
    for n in range(4, 18):
        for s in (Q(0), Q(1, 7), Q(2, 3), Q(99, 100), Q(1)):
            for k in range(1, n):
                # Diagonal transfer eigenvalues 1,s with the swap insertion.
                pair = (1 - s**k) * (1 - s**(n-k))
                assert pair == 1 + s**n - s**k - s**(n-k)
                assert pair <= k * (1-s) * (1-s**(n-1))
                checks += 1
    print("paired spectral comparisons", checks)


if __name__ == "__main__":
    check_paths()
    check_circle()
