"""Exact moment tests for SP136, no simulation of Wilson fields."""
from fractions import Fraction as F
from math import prod


def multiply(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            out[j + k] += x * y
    return out


def test():
    for r in (2, 3, 5):
        t, d = 4, 2
        roots = [F(9, 10), F(9, 10), F(4, 5), F(3, 4), F(2, 3)][:r]
        tail = [F(1, 2), F(1, 4)]
        left = [F(1), F(7, 8), F(9, 10)]
        a = [F(1)]
        for x in roots:
            a = multiply(a, [-x**d, 1])
        q = multiply(a, a)
        assert sum(map(abs, q)) <= 4**r
        assert sum(q) == prod((1 - x**d)**2 for x in roots)

        def filtered(bases, coeff):
            return coeff * sum(c * sum(x**(r*t + j*d) for x in bases)
                               for j, c in enumerate(q))

        pairs = [x*y for x in left for y in left]
        assert filtered(roots, F(1, 4)) == 0
        L = filtered(pairs, F(1, 16))
        assert L >= sum(q) / 16
        H = filtered(roots + tail, F(1, 4))
        assert 0 < H <= sum(x**(r*t) for x in tail) / 4
        delta = max(abs(sum(x**y for x in pairs) / 16 -
                        sum(x**y for x in roots + tail) / 4)
                    for y in range(r*t, 2*r*t + 1, d))
        assert abs(L - H) <= 4**r * delta
        assert sum(q) / 16 <= 4**r * delta + H
        # Repeated samples charge the diagonal and miss all cross terms.
        assert sum(x**t for x in left)**2 > sum(x**(2*t) for x in left)
    # Unsquared annihilators can cancel a top atom.
    assert sum(x - F(3, 4) for x in [F(1), F(1, 2)]) == 0
    assert sum((x - F(3, 4))**2 for x in [F(1), F(1, 2)]) > 0
    assert 5 * F(9, 10) / 4 == F(9, 8)
    print("SP136 exact moment and adverse controls passed")


if __name__ == "__main__":
    test()
