"""Exact inverse and component swaps. Separate finite circle and SU(2) checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import cos, fsum, log, prod, sin, sqrt
from random import Random
import sys

from faces import budget


def refresh():
    # Path with bond odds two. No plaquette interpretation needed here.
    points = list(product((0, 1), repeat=5))
    p = {x: F(2**sum(i == j for i, j in zip(x, x[1:]))) for x in points}
    d = F(1, 64*4)
    assert F(19, 18)**18/64 <= F(1, 19)

    def inverse(table, rate):
        for i in range(5):
            def opposite(x):
                return x[:i]+(1-x[i],)+x[i+1:]
            table = {x: (table[x]-rate*(table[x]+table[opposite(x)])/2)/(1-rate)
                     for x in points}
        return table

    q = inverse(p, d)
    assert min(q.values()) > 0 and sum(q.values()) == sum(p.values())
    assert min(inverse(p, F(9, 10)).values()) < 0
    # Direct forward sum, with the hidden endpoints retained.
    posterior = {}
    for x in points:
        mass = Counter()
        for y, value in q.items():
            factor = prod(1-d/2 if a == b else d/2 for a, b in zip(x, y))
            mass[y[0], y[-1]] += value*factor
        assert sum(mass.values()) == p[x]
        assert mass[0, 0]*mass[1, 1] == mass[0, 1]*mass[1, 0]
        key = x[:2]+x[-2:]
        normalized = {k: v/p[x] for k, v in mass.items()}
        assert posterior.setdefault(key, normalized) == normalized
    print("inverse: 32 reconstructions and separated posteriors, large noise rejected")


def swap():
    # Inactive edges have factor 1. Active edges have a positive integer weight.
    def weight(spins, marks):
        return prod(1+int(spins[i] == spins[i+1]) for i, a in enumerate(marks) if a)

    def cases(b):
        for mid, m in product(product(range(2), repeat=3), product(range(2), repeat=4)):
            yield (b, *mid, b), m

    tested = bad = 0
    for (x, m), (y, n) in product(cases(0), cases(1)):
        left = right = 2
        while left > 0 and (m[left-1] or n[left-1]):
            left -= 1
        while right < 4 and (m[right] or n[right]):
            right += 1
        if not left or right == 4:
            continue
        xx = x[:left]+y[left:right+1]+x[right+1:]
        yy = y[:left]+x[left:right+1]+y[right+1:]
        mm = m[:left]+n[left:right]+m[right:]
        nn = n[:left]+m[left:right]+n[right:]
        initial = weight(x, m)*weight(y, n)
        assert initial == weight(xx, mm)*weight(yy, nn)
        bad += int(initial != weight(xx, m)*weight(yy, n))
        tested += 1
    assert bad and tested
    print("component swap:", tested, "disconnected pairs,", bad, "need mark exchange")


def quaternions():
    rng = Random(733)

    def unit():
        a = [rng.gauss(0, 1) for _ in range(4)]
        return [x/sqrt(sum(y*y for y in a)) for x in a]

    def multiply(a, b):
        w, x, y, z = a
        t, u, v, r = b
        return (w*t-x*u-y*v-z*r, w*u+x*t+y*r-z*v,
                w*v-x*r+y*t+z*u, w*r+x*v-y*u+z*t)

    def inv(a):
        return [a[0]]+[-v for v in a[1:]]

    def trace(a):
        return multiply(multiply(a[0], a[1]), multiply(inv(a[2]), inv(a[3])))[0]

    assert 4*F(1, 8192)+24*F(1, 512)**2 <= F(1, 40)**2
    trials = bad = 0
    for beta in (1, 50, 5000):
        a = 1/(512*sqrt(1+beta))
        for _ in range(512):
            x = [unit() for _ in range(4)]
            y = [multiply(z, (cos(a), sin(a), 0, 0)) for z in x]
            raw = trace(y)-trace(x)
            linear = [trace(x[:i]+[y[i]]+x[i+1:])-trace(x) for i in range(4)]
            assert abs(raw-fsum(linear)) <= 6*a*a+1e-14
            bad += int(abs(raw-fsum(linear[1:])) > 6*a*a)
            trials += 1
    assert bad > 0
    print("quaternion remainders:", trials, "plaquettes,", bad, "fail with one term lost")


def circles():
    # Use binary transfers with known spectrum (1,r). Integrate the unused rows.
    # The three reports are deliberately just noisy centers for this chain test.
    def check(r, noise):
        d, t, w = 16, 8, 1
        times = (0, 1, t, t+w, d-w, d, 2*d, 3*d, 4*d)
        gaps = [b-a for a, b in zip(times, times[1:])]
        tab = {}
        for x in product((-1, 1), repeat=8):
            raw = prod((1+a*b*r**j)/2 for a, b, j in zip(x, x[1:]+x[:1], gaps))
            for u in product((-1, 1), repeat=3):
                weight = prod(1-noise if x[i] == b else noise
                              for i, b in zip((2, 5, 7), u))
                tab[x+u] = raw*weight/(1+r**(4*d))
        assert abs(fsum(tab.values())-1) < 1e-12

        def entropy(ids):
            m = Counter()
            for row, p in tab.items():
                m[tuple(row[i] for i in ids)] += p
            return -fsum(p*log(p) for p in m.values() if p)

        def info(a, b, given=()):
            return (entropy((a,)+given)+entropy((b,)+given) -
                    entropy((a, b)+given)-entropy(given))

        exact = info(1, 5, (0, 6))
        observed = info(8, 9, (10,))
        correction = (info(2, 7, (5, 10)) + info(2, 9, (8, 10))
                      + info(5, 2, (9, 10)) + info(5, 8, (9, 10, 2)))
        facing = info(3, 4, (7,))
        arc = [d-w-t-w, 2*d+w, d+t+w]
        assert sum(arc) == 4*d
        heat = sum(log(1+r**g)-log(1+r**(4*d)) for g in arc)
        assert exact <= observed+correction+1e-11
        assert observed <= facing+info(8, 7, (10,))+1e-11
        assert facing <= heat+1e-11
        return exact > observed+1e-9

    tests = [check(r, p) for r, p in product((0.6, 0.91, 0.97, 0.999),
                                            (0, 0.03, 0.35, 0.5))]
    assert any(tests)
    print("circle pin, three reports and heat:", len(tests), "cases,",
          sum(tests), "fail without observation loss")


if __name__ == "__main__":
    budget()
    refresh()
    swap()
    quaternions()
    circles()
    print("peak resident bytes", budget(), file=sys.stderr)
