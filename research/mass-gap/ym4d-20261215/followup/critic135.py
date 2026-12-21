"""Exact finite adversarial checks for CR135. Run with python3 -B -W error."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

BITS = (0, 1)


def bern(p, x):
    return p if x else 1 - p


def pair(p, d, x, y):
    return bern(p, x) * ((1 - d) * bern(p, y) + d * (x == y))


def posterior(p, d, x, y):
    h = bern(p, y)
    f = pair(p, d, x, y) / bern(p, x)
    return ((f + h) / 2, (f - h) / (f + h))


def test_likelihood():
    # Density in q(1) is quadratic on each image, hence Simpson is exact.
    missing_jacobian = []
    for d in map(F, ('1/2', '1/4', '1/8', '1/16')):
        mass = F(0)
        for x, y in product(BITS, repeat=2):
            left, right = [posterior(p, d, x, 1)[0] for p in (F(1, 3), F(2, 3))]
            assert F(1, 4) <= left < right <= F(3, 4)
            for q1, w in ((left, 1), ((left + right) / 2, 4), (right, 1)):
                p = (q1 - d * x / 2) / (1 - d / 2)
                density0 = 2 * bern(q1, x) * bern(q1, y)
                density = 3 * pair(p, d, x, y) / (1 - d / 2)
                assert 0 < density <= 4 * density0
                mass += density * w * (right - left) / 6
                joint = [pair(p, d, i, j) for i, j in product(BITS, repeat=2)]
                a, b, c, e = joint
                assert min(joint) > 0 and sum(joint) == 1 and b == c
                assert a * e - b * c == d * p * (1 - p)
                qs = [posterior(p, d, x, bit) for bit in BITS]
                assert sum(q * mean for q, mean in qs) == 0
                assert max(abs(mean) for _, mean in qs) <= d
                v = sum(q * mean**2 for q, mean in qs)
                hx, qx = bern(p, x), qs[x][0]
                assert v == d**2 * (1 - hx)**2 / (4 * qx * (1 - qx))
                assert v >= d**2 / 9
        assert mass == 1
        missing_jacobian.append(mass * (1 - d / 2))
    assert max(missing_jacobian) < 1
    print('Active mass 1. Omitting Jacobian gives', *missing_jacobian)


def test_overlap():
    # Compare direct enumeration with the product expansion, then bound it.
    for n in range(1, 10):
        for r in range(n + 1):
            subsets = list(map(set, combinations(range(n), r)))
            for b in (F(1), F(3, 2), F(9)):
                direct = sum(b**len(subsets[0] & other)
                             for other in subsets) / len(subsets)
                expansion = sum(F(comb(r, j)**2, comb(n, j)) * (b - 1)**j
                                for j in range(r + 1))
                assert direct == expansion <= (1 + (b - 1) * F(r, n))**r
    print('Subset overlap by enumeration and inclusion expansion agrees.')


def sign_mass(signs, active, d):
    # A common observation q(1)=1/2, X=(1,0) lies in both active images.
    # Query alternating sites and change the proposed bit after each answer.
    value = F(1)
    previous = 1
    for index, sign in enumerate(signs):
        site = index % 2
        bit = int(previous > 0)
        x = 1 - site
        strength = d if site in active else F(0)
        p = (1 - strength * x) / (2 - strength)
        assert F(1, 3) <= p <= F(2, 3)
        q, mean = posterior(p, strength, x, bit)
        assert q == F(1, 2)
        value *= (1 + sign * mean) / 2
        previous = sign
    return value


def test_queries():
    d = F(1, 2)
    signs = list(product((-1, 1), repeat=6))
    masses = {a: [sign_mass(s, a, d) for s in signs]
              for size in range(3) for a in combinations(BITS, size)}
    assert all(sum(m) == 1 for m in masses.values())
    for i, j in product(masses, repeat=2):
        overlap = sum(p * q * len(signs) for p, q in zip(masses[i], masses[j]))
        shared = len(set(i) & set(j))
        assert 1 <= overlap <= (1 + d**2)**(3 * shared)
        # Pretending the sites are disjoint fails already for one shared site.
        assert (overlap == 1) == (shared == 0)
    print('Adaptive bit queries satisfy the intersection bound. Deleting overlap fails.')


def test_scales():
    # Divide the sign count by log N before charging dyadic scales.
    strict = False
    for i in range(4097):
        normalized = F(i, 5)
        charge = sum(2**j for j in range(11) if 2**j <= normalized)
        assert charge <= 2 * normalized
        strict |= charge > normalized
    assert strict
    print('Dyadic budget inequality holds. Replacing factor two by one fails.')


if __name__ == '__main__':
    test_likelihood()
    test_overlap()
    test_queries()
    test_scales()
