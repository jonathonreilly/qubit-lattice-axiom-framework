"""Check both parities with exact signed transfers on even rings.

Use a spin on a vertex for the tangent observable and the sum of
two neighboring spins for the normal observable. Tensor products
of four independent rings give a test for nonseparable sources.
"""
from fractions import Fraction as F
from itertools import product
from math import prod
from resource import RUSAGE_SELF, getrusage


def kernel(n, r, normal):
    # Unnormalized, integer two-state transfer with constant row sum.
    x, y = r.denominator+r.numerator, r.denominator-r.numerator
    p = [(1, 0)]
    for _ in range(n):
        a, b = p[-1]
        p.append((a*x+b*y, b*x+a*y))
    c = [F(a*p[n-i][0]-b*p[n-i][1], p[n][0])
         for i, (a, b) in enumerate(p[:-1])]
    if normal:
        c = [2*z+c[i-1]+c[(i+1) % n] for i, z in enumerate(c)]
    even, odd = sum(c[::2]), sum(c[1::2])
    assert even >= abs(odd)
    if r < 0:
        assert c[2] < 0 if normal else c[1] < 0
    for i in range(8, n-6, 2):
        assert c[i-normal] >= 0 and c[i+normal] >= 0
        assert c[i]**2 <= c[i-normal]*c[i+normal]
    # Direct absolute row sum, separate from the slice proof.
    assert sum(map(abs, c)) <= 32*c[0]+2*even
    return c


def check(n, r):
    kernels = [kernel(n, rate, axis < 2)
               for axis, rate in enumerate([r, -r, -r, r])]
    points = list(product((0, 1, 8), (3, 4, 6), (0, 2, 5), (0, 7)))
    b = {x: (sum(u*v for u, v in zip(x, x[1:]))+x[3]) % 13-6 for x in points}
    value = sum(b[x]*b[y]*prod(c[(i-j) % n] for i, j, c in zip(x, y, kernels))
                for x in points for y in points)
    price = 0
    for mask in product((False, True), repeat=4):
        price += prod(2*sum(c[::2]) if used else 32*c[0]
                      for used, c in zip(mask, kernels))
    assert 0 <= value <= price*sum(v*v for v in b.values())
    assert getrusage(RUSAGE_SELF).ru_maxrss < 2_000_000_000
    print(n, r, len(points), value > 0)


if __name__ == "__main__":
    for period in (16, 18, 30, 60):
        for rate in (F(0), F(1, 3), F(-3, 4), F(99, 100)):
            check(period, rate)
