"""Finite algebra and adverse controls for MV144. No Wilson data."""
from fractions import Fraction as Q
from math import factorial
from random import Random

ZERO = (0, 0, 0, 0)
rng = Random(144)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def cone_momentum():
    p = tuple(rng.randrange(-6, 7) for _ in range(3))
    return (sum(map(abs, p)) + rng.randrange(3), *p)


def suffix(seq):
    return [tuple(sum(q[i] for q in seq[j:]) for i in range(4))
            for j in range(len(seq))]


def exponent(heights, freq):
    return sum((y - prev)*q[0] for y, prev, q in
               zip(heights, [0]+heights, suffix(freq)))


def point_tests():
    nchecks = 0
    for left in range(1, 6):
        for right in range(1, 6):
            n = left+right
            for _ in range(25):
                qs = [ZERO] + [cone_momentum() for _ in range(n-1)] + [ZERO]
                xi = [sub(a, b) for a, b in zip(qs, qs[1:])]
                assert suffix(xi) == qs[:-1]
                reversed_freq = [neg(q) for q in xi[:left][::-1]]
                assert suffix(reversed_freq) == qs[1:left+1][::-1]
                early = sorted(rng.sample(range(1, 20), left))
                late = sorted(rng.sample(range(1, 20), right))
                delay = rng.randrange(20)
                heights = [-t for t in early[::-1]]+[t+delay for t in late]
                expanded = sum(t*q[0] for t, q in zip(heights, xi))
                pair = (exponent(early, reversed_freq)
                        + exponent(late, xi[left:]) + delay*qs[left][0])
                assert expanded == pair
                sites = [cone_momentum()[1:] for _ in range(n)]
                phase = sum(dot(z, q[1:]) for z, q in zip(sites, xi))
                lhs = -sum(dot(z, q[1:]) for z, q in
                           zip(sites[:left][::-1], reversed_freq))
                rhs = sum(dot(z, q[1:]) for z, q in zip(sites[left:], xi[left:]))
                assert phase == lhs + rhs
                nchecks += 1
    return nchecks


def commutator():
    # Formal Fourier coefficients of (1/i) d/dt applied to the two orders.
    # One spatial coordinate suffices for checking both signs.
    mu = [(0, 0, 12), (3, 2, 4), (5, -3, 6)]
    adj = [(0, 0, 7), (4, -2, 1), (8, 1, 2)]
    terms = mu + [(-e, -p, -w) for e, p, w in adj]
    deriv = {p: sum(e*w for e, k, w in terms if p == k)
             for _, p, _ in terms}
    assert deriv == {0: 0, 2: 16, -3: 30, -1: 16}
    # Moment of the tilted gamma density and positive band fraction.
    for j in range(18):
        value = Q(1, j+1)
        for i in range(1, 8):
            value *= Q(i, j+1)
        assert value / factorial(7) == Q(1, (j+1)**8)
    assert Q(1, 8*factorial(7)) == Q(1, factorial(8))
    assert 1-Q(1, 2)**8 == Q(255, 256)


def laplace(levels, t):
    return sum(w*z**t for z, w in levels)


def diff(levels, t):
    return laplace(levels, t)-2*laplace(levels, t+1)+laplace(levels, t+2)


def controls():
    z = Q(1, 2)
    dynamic = [(z, Q(1)), (Q(1, 4), Q(2))]
    mixed = [(Q(1), Q(3))]+dynamic
    for t in range(40):
        assert diff(mixed, t) == diff(dynamic, t)
        assert diff(mixed, t) == sum(w*r**t*(1-r)**2 for r, w in mixed)
        assert Q(1, 4)*z**t <= diff(mixed, t) <= 3*z**t
        assert 3 <= laplace(mixed, t) <= 6
    for levels in (dynamic, mixed):
        for j in range(1, 8):
            # Log convexity used with a moving minimizer and a fixed coordinate.
            u = [diff(levels, t)/(1+laplace(levels, 0)) for t in range(19)]
            weighted = Q(1, 2**j)*u[-1] + Q(1, 10**8)
            for t in range(1, 18):
                assert u[t]**18 <= (2**j*weighted)**t
    # Taking the first j probes never guarantees seeing a future slow vector.
    for j in range(1, 13):
        slow = 1-Q(1, 2**(j+1))
        assert slow > max(1-Q(1, 2**i) for i in range(1, j+1))
    # O(T^-2) is compatible with an eventual ratio tending to one.
    for t in [8, 32, 128, 512]:
        assert Q((t+2)**2, (t+3)**2) > 1-Q(2, t)
        assert 1/(Q(t+2)**2) < Q(1, t*t)


if __name__ == '__main__':
    total = point_tests()
    commutator()
    controls()
    print(f'MV144: {total} ordered suffix and adjoint checks passed')
    print('MV144: signed derivative, band moments, two rates and adverse lists passed')
