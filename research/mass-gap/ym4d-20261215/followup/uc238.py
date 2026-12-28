"""CF238. Exact checks of finite control matrices, no Wilson sampling."""
from fractions import Fraction as F
from itertools import combinations
from math import prod


def multiply(a, b):
    out = [F(0)] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def coeffs(h, filters):
    out = [F(0)] * h + [F(1)]
    for r, d in filters:
        # Coefficient recurrence for T_d(2 r z - 1).
        a, b = [F(1)], [F(-1), 2*r]
        for _ in range(1, d):
            c = multiply([-2, 4*r], b)
            for i, x in enumerate(a):
                c[i] -= x
            a, b = b, c
        b = [x/sum(b) for x in b]
        out = multiply(out, multiply(b, b))
    return out


def cheb(d, x):
    # Independent evaluation by the double angle formulas.
    if d < 2:
        return F(1) if not d else x
    if d % 2:
        return 2*cheb(d//2, x)*cheb(d//2+1, x)-x
    return 2*cheb(d//2, x)**2-1


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def tinychain(p, v, norm):
    """Reversible bit. X has eigenvalues norm times (1,v)."""
    return [[norm * ((v if i == j else 0)+(1-v)*q)
             for j, q in enumerate((p, 1-p))] for i in range(2)]


def tensor(a, b):
    return [[x*y for x in row for y in sub] for row in a for sub in b]


def moments(x, n):
    cur = [[F(i == j) for j in range(len(x))] for i in range(len(x))]
    out = {}
    for l in range(1, 2*n+1):
        cur = matmul(cur, x)
        out[l] = sum(row[i] for i, row in enumerate(cur))
    return out


def test(filters, b1, b2):
    h, r, t = 3, F(5, 4), F(7, 23)
    a = coeffs(h, filters)
    n = len(a)-1
    aq = sum(map(abs, a))
    assert sum(a) == 1 and 1 < aq <= 6**(n-h)
    assert (F(9, 8)**(n-h)) <= aq
    x = tensor(tinychain(F(1, 1009), b1, t),
               tinychain(F(5, 7), b2, F(1)))
    data = moments(x, n)
    slots = [t, t*b1, t*b2, t*b1*b2]
    pairs = [x*y for x, y in combinations(slots, 2)]
    b = data[h]/t**h
    eps = 1/(32*aq*b*b*r**(3*n))

    def q(z):
        return z**h * prod((cheb(d, 2*w*z-1)/cheb(d, 2*w-1))**2
                           for w, d in filters)

    def f(u, c):
        return sum(a[l]*c[l]/u**l for l in range(h, n+1))

    def w(u, c, shift=3, diagonal=True):
        return sum(a[l]*(c[l]**2 - (c[2*l] if diagonal else 0))
                   * (r**shift/u**2)**l for l in range(h, n+1))/2

    perturbed = {l: z*(1+eps if l <= n and a[l] >= 0 else 1-eps)
                 for l, z in data.items()}
    assert f(t, perturbed)-f(t, data) >= eps*aq
    assert f(t, data) >= 1 and f(t*r, data) <= F(1, 4)
    assert f(t, perturbed) > F(1, 2) > f(t*r, perturbed)
    for u in (t, t*(1+r)/2, t*r):
        assert f(u, data) == sum(q(x/u) for x in slots)
        assert w(u, data) == sum(q(y*r**3/u**2) for y in pairs)
        assert abs(w(u, data)-w(u, perturbed)) <= F(1, 16)
        if b1 >= 1/r:
            assert w(u, data) >= 1
        else:
            assert b1 <= 1/(r**4)
            assert w(u, data) <= F(1, 4)
            assert w(u, data, diagonal=False) > F(1, 2)
    if b1 == 1/r:
        assert w(t*r, data, shift=2) < F(1, 2)


def main():
    r = F(5, 4)
    for filters in [[(r, 6)], [(r, 8), (r**2, 7), (r**4, 7), (r**8, 6)]]:
        for levels in [(1/r, F(1, 20)), (r**-4, r**-4), (F(9999, 10000), F(1, 9))]:
            test(filters, *levels)
    print("Finite transfer and product-slot identities agree exactly.")
    print("Boundary shifts and omitting diagonal subtraction are detected.")


if __name__ == "__main__":
    main()
