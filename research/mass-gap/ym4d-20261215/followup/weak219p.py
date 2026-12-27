"""Exact controls for weak219p.md. No asymptotic Wilson estimate is computed."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import prod


def check_splits(side):
    """Compare the original ring with the reflected-half mixture on all paths."""
    d, odd = divmod(side, 2)
    # Positive factors for a nonconstant diagonal half weight and a crossing.
    u = ((2, 3), (6, 4))
    t = ((13, 24), (24, 52))
    bits = (0, 1)
    direct = Counter()
    for x in product(bits, repeat=side):
        a, b = x[1:d + odd], x[d + 1:][::-1]
        direct[a, b] += prod(t[x[i - 1]][x[i]] for i in range(side))
    sewn, uniform = Counter(), Counter()
    for start, cut in product(bits, repeat=2):
        half = {}
        for interior in product(bits, repeat=d - 1 + odd):
            row = (start,) + interior
            last = u if odd else t
            half[interior] = (prod(t[i][j] for i, j in zip(row, row[1:]))
                              * last[row[-1]][cut])
        mass = sum(half.values())
        for a, b in product(half, repeat=2):
            sewn[a, b] += half[a] * half[b]
            uniform[a, b] += Q(half[a] * half[b], 4 * mass**2)
    assert direct == sewn
    assert any(Q(v, sum(direct.values())) != uniform[k]
               for k, v in direct.items())  # Incorrect uniform boundary draw.


def phases(x, n):
    a, b, c, d = x
    return (a + b - c - d) % n, (2*a - 2*b - c + d) % n


def check_characters():
    # Angles expressed as integer exponents of an nth root of unity.
    for n in (3, 8, 17, 18, 21):
        support = {(a, b, b, a) for a, b in product(range(n), repeat=2)}
        shifted = set()
        for x in support:
            y = tuple((z + j + 3) % n for z, j in zip(x, (1, -1, 2, -2)))
            assert phases(y, n) == phases(x, n)
            shifted.add(y)
        assert (support == shifted) == (n == 3)
        assert (len({phases(x, n) for x in support}) == 1) == (n == 3)
        # Same-sign sums have equal lengths exactly when cos r = cos(2r).
        roots = {r for r in range(n) if r in {(2*r) % n, (-2*r) % n}}
        assert roots == {r for r in range(n) if 3*r % n == 0}
        orbit = {2*r % n for r in range(n)}
        hit = max(Q(sum((r + shift) % n in roots for r in orbit), len(orbit))
                  for shift in range(n))
        assert (hit >= Q(1, 2)) == (n == 3)
    # Four independent phases, obtained by two identical independent halves
    # with b = d = 0, have constant moduli but varying joint phases.
    assert len({phases(x, 7) for x in product(range(7), repeat=4)}) == 49


def check_poisson_and_counting():
    ratios = []
    for t, c in product((Q(1, 2), Q(3, 4), Q(99, 100)),
                        (Q(9, 10), Q(99, 100), Q(999, 1000))):
        denominator = lambda x: 1 - 2*t*x + t*t
        ratios.append(denominator(c) / denominator(2*c*c - 1))
    assert min(ratios) >= Q(1, 4) and max(ratios) <= 1
    assert min(ratios) < Q(1, 3)  # A larger lower coefficient can fail.
    # A self-choice represents the constant same-pair term in the proof.
    for target in product(range(4), repeat=4):
        parts = [{i} for i in range(4)]
        ell = 0
        for i, j in enumerate(target):
            if i == j:
                continue
            ell += 1
            merged = set().union(*(a for a in parts if i in a or j in a))
            parts = [a for a in parts if a.isdisjoint(merged)] + [merged]
        edges = 4 - len(parts)
        assert 2*edges >= ell and edges + Q(2*(4 - ell), 3) >= 2


def check_rare_bit():
    states = list(product((0, 1), repeat=2))
    p, r, slow = Q(1, 32), Q(1, 2), Q(4095, 4096)
    def law(x, prob):
        return prob if x else 1 - prob
    def move(x, y, prob, ratio):
        return ratio*(x == y) + (1-ratio)*law(y, prob)
    mu = {x: law(x[1], p)/2 for x in states}
    joint = {(x, y): mu[x]*move(x[0], y[0], Q(1, 2), r)
             * move(x[1], y[1], p, slow) for x, y in product(states, repeat=2)}
    kappa, complement, delta = Q(20, 101), Q(99, 101), Q(1, 16)
    assert kappa**2 + complement**2 == 1
    for values in product((-1, 0, 1), repeat=4):
        f = dict(zip(states, values))
        mean = sum(mu[x]*f[x] for x in states)
        var = sum(mu[x]*(f[x]-mean)**2 for x in states)
        loss = sum(w*(f[x]-f[y])**2 for (x, y), w in joint.items())/2
        osc2 = (max(values)-min(values))**2
        assert (1-r)*var <= loss + (1-r)*p*(1-p)*osc2
        assert (1-complement)*var <= loss + kappa**2*delta*osc2/complement
        if min(values) == 0 and max(values) == 1 and delta <= mean <= Q(1, 2):
            assert loss >= kappa*mean
        if values == tuple(x[1] for x in states):
            assert loss < (1-complement)*var and loss < kappa*mean


def check_soft_pair():
    # Direct determinant of I + covariance in order (X1,X2,Y1,Y2).
    losses = []
    for rho in (Q(0), Q(1, 2), Q(99, 100), Q(1)):
        a = ((2, 0, rho, 0), (0, 2, 0, rho), (rho, 0, 2, 0), (0, rho, 0, 2))
        det = sum((-1)**sum(i > j for h, i in enumerate(p) for j in p[h+1:])
                  * prod(a[i][p[i]] for i in range(4))
                  for p in permutations(range(4)))
        assert det == (4-rho*rho)**2
        losses.append(Q(1, 3)-1/(4-rho*rho))
    assert losses[0] == Q(1, 12) and losses[-1] == 0
    assert all(x > y for x, y in zip(losses, losses[1:]))


if __name__ == "__main__":
    for size in (6, 7, 8, 9):
        check_splits(size)
    check_characters()
    check_poisson_and_counting()
    check_rare_bit()
    check_soft_pair()
    print("Exact controls completed for reflected halves, phases, contact ratios, "
          "counting, the rare bit and the Gaussian mode.")

