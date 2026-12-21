"""Finite identity checks. Exact matrices, then scalar likelihood limits."""

from fractions import Fraction as F
from itertools import product
from math import exp, log, sqrt
from walks import budget


def multiply(a, *others):
    for b in others:
        assert len(a[0]) == len(b)
        a = [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]
    return a


def power(a, n):
    return multiply(*([a]*n)) if n else identity(len(a))


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def linear(*pairs):
    return [[sum(t*a[i][j] for t, a in pairs) for j in range(len(row))]
            for i, row in enumerate(pairs[0][1])]


def test_exit():
    # Two observed and two hidden directions, with noncommuting blocks.
    a = [[12, 1, 2, 1], [1, 11, -1, 2], [2, -1, 5, 1], [1, 2, 1, 4]]
    hidden = [r[2:] for r in a[2:]]
    obs = [row[:2] for row in identity(4)]
    cols = [multiply(power(a, n), obs) for n in range(10)]
    w = [m[:2] for m in cols]
    assert multiply(w[1], w[3]) != multiply(w[3], w[1])
    d = [identity(2)]
    wrong = 0
    for n in range(1, 10):
        d.append(linear(*[(-1, multiply(w[k], d[n-k])) for k in range(1, n+1)]))
        exit_col = linear(*[(1, multiply(cols[n-k], d[k])) for k in range(n+1)])
        assert exit_col == [[0, 0], [0, 0]] + multiply(power(hidden, n-1), cols[1][2:])
        # n times the log coefficient from D' D^{-1}, no Schur block on RHS.
        b = -sum(k*trace(multiply(d[k], w[n-k])) for k in range(1, n+1))
        assert b == trace(power(a, n))-trace(power(hidden, n))
        wrong += b != trace(power(a, n))
    assert wrong == 9
    print("resolvent exits and log determinant through order 9; missing block fails", wrong)


def diag(vals):
    return [[v*z for z in row] for v, row in zip(vals, identity(len(vals)))]


def tensor(a, b):
    return [[u*v for u in row for v in line] for row in a for line in b]


def test_inverse():
    scales = [(3, 1), (5, 2)]
    kernels = [[[a, b], [b, a]] for a, b in scales]
    inverses = [[[F(a, a*a-b*b), F(-b, a*a-b*b)],
                 [F(-b, a*a-b*b), F(a, a*a-b*b)]] for a, b in scales]
    vals = [(-1, 2), (3, -2)]
    residual = []
    for k, ki, v in zip(kernels, inverses, vals):
        f = diag(v)
        residual.append(linear((1, multiply(k, f, ki, f, k)), (-1, multiply(f, k, f))))
    k, ki = tensor(*kernels), tensor(*inverses)
    assert multiply(k, ki) == identity(4)
    pts = list(product(*vals))
    poly = diag([4-3*x+2*y+5*x*y for x, y in pts])
    left = multiply(k, poly, ki, poly, k)
    first = diag([-3+5*y for x, y in pts])
    second = diag([2+5*x for x, y in pts])
    terms = [(1, multiply(poly, k, poly)),
             (1, multiply(first, tensor(residual[0], kernels[1]), first)),
             (1, multiply(second, tensor(kernels[0], residual[1]), second)),
             (25, tensor(*residual))]
    assert left == linear(*terms) and left != linear(*terms[:3])
    print("multilinear inverse identity; missing mixed derivative rejected")


def test_thermal():
    # Independent symmetric binary eigendirections. Pointwise square first.
    for r, h in ((F(1, 3), F(2, 3)), (F(1, 5), F(1)), (F(2, 3), F(0))):
        b = 8
        a = [[(1+r)/2, (1-r)/2], [(1-r)/2, (1+r)/2]]
        half = power(a, b//2)
        z = trace(power(a, b))
        joint = [[x*x/z for x in row] for row in half]
        obs = [[(1+h)/2, (1-h)/2], [(1-h)/2, (1+h)/2]]
        noisy = multiply(joint, obs)
        c = 2*h*r**(b//2)/(1+r**b)
        assert 4*noisy[0][0]-1 == c
        raw = sum(4*x*x for row in noisy for x in row)
        assert raw == 1+c*c
        tri = sum((2*x-F(1, 2))**2/(4*x+1) for x in noisy[0])
        assert tri == c*c/(4-c*c)
        affinity = sum(sqrt(float(noisy[i][j]*noisy[k][l]*noisy[i][l]*noisy[k][j]))
                       for i, j, k, l in product(range(2), repeat=4))
        assert abs(affinity - float(1-c*c/2)) < 2e-15
        if h:
            assert 2*half[0][0]-1 != c/h
    print("pointwise square, triangular cost, tilted affinity and independent noise control")


def test_window():
    # Product binary model with a prescribed bounded log-trace limit.
    lam = 0.7
    for n in (100, 10000, 1000000):
        w = lam/n
        c = 2*sqrt(w)/(1+w)
        stop = n*c*c/(4-c*c)
        mean = n*sum((1+x)*log(1+x)/2 for x in (-c, c))
        var = n*sum((1+x)*(log(1+x)-mean/n)**2/2 for x in (-c, c))
        assert abs(stop-lam) < 2/n and abs(mean-2*lam) < 4/n and abs(var-4*lam) < 20/n
        # Differentiate the four-factor affinity in the heat variable.
        t = 0.04
        loss = lambda x: -n*log(1-c*c*exp(-24*x)/2)
        d = (loss(t-1.e-5)-loss(t+1.e-5))/(6.e-5)
        assert abs(d-16*lam*exp(-24*t)) < 20/n
        print(f"copies {n} S {stop:.7f} log ratio mean {mean:.7f} variance {var:.7f}")
    assert abs(d-8*lam*exp(-24*t)) > 1
    print("half-force normalization rejected")
    print("nice and peak RSS bytes", *budget())


if __name__ == "__main__":
    budget()
    test_exit()
    test_inverse()
    test_thermal()
    test_window()
