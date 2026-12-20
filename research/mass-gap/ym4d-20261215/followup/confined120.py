"""CF120 controls on reversible binary alternating circles, exact rationals."""
from fractions import Fraction as Q
from itertools import product


def circle(p, q, b):
    r = 1 - p - q
    pi = (q / (p+q), p / (p+q))

    def k(x, y, t):
        return pi[y] + r**t * ((x == y) - pi[y])

    length = 4*b
    z = 1 + r**(2*length)
    ratio = (1 + r**(2*length - 4*b)) / z
    # Lower bound log ratio by two times the first atanh term.
    h_lower = 2 * (ratio-1) / (ratio+1)

    def mean(x, offset):
        return 2*k(x, 1, length-offset)*k(1, x, length+offset)/k(x, x, 2*length) - 1

    def smooth(x, y, i):
        return sum(k(x, a, 1) * k(a, y, 1) * mean(a, 2*i)
                   for a in (0, 1)) / k(x, y, 2)

    # Antipodal binary observation, with the two time directions retained.
    for j in range(1-b, b+1):
        total = Q(0)
        for i in range(b):
            a, c = sorted((2*j-1, 2*i))
            mass = Q(0)
            for x, y in product([0, 1], repeat=2):
                pr = k(x, y, c-a)*k(y, x, 2*length+a-c)/z
                mass += pr
                total += pr*(mean(x, a) - mean(y, c))**2/b
            assert mass == 1
        assert total <= 8*h_lower

    law = {}
    for row in product((0, 1), repeat=b+1):
        pr = k(row[-1], row[0], 2*(length-b))/z
        u = Q(0)
        for j in range(b):
            pr *= k(row[j], row[j+1], 2)
            u += smooth(row[j], row[j+1], j)/b
        law[row] = pr, u
    assert sum(pr for pr, u in law.values()) == 1
    if r:
        # A missing half-step on the closing arc changes normalization.
        assert (1 + r**(2*length-1))/z != 1
    tested = 0
    for mask in product((0, 1), repeat=b-1):
        cuts = [0] + [i+1 for i, included in enumerate(mask) if included] + [b]
        sizes = [t-s for s, t in zip(cuts, cuts[1:])]
        d = max(sizes)
        bins = {}
        for row, (pr, u) in law.items():
            key = tuple(row[i] for i in cuts)
            a, w, y = bins.get(key, (0, 0, 0))
            bins[key] = a+pr, w+pr*u, y+pr*u**2
        loss = sum(y-w**2/a for a, w, y in bins.values())
        assert 0 <= loss <= 8*h_lower*Q(d, b)**2
        assert sum(l**3 for l in sizes) <= b*d*d
        tested += 1
    return tested


def stationary():
    for b in range(1, 40):
        for r in [Q(0), Q(1, 4), Q(2, 3), Q(999, 1000), Q(1)]:
            k = b // 2
            prediction = sum(r**(k+i+2) for i in range(b)) / b
            assert prediction**2 >= r**(2*b+3)
            assert 2*b*r**(2*k+1)*(1-r) <= 1-r**(2*b)


if __name__ == "__main__":
    choices = [(Q(1, 3), Q(1, 4)), (Q(1, 5), Q(1, 5)), (Q(1, 11), Q(1, 17)),
               (Q(1, 100000), Q(1, 100000)), (Q(1, 2), Q(1, 2))]
    tested = sum(circle(p, q, b) for p, q in choices for b in (2, 4, 6))
    stationary()
    print("CF120 two arcs, %d retained-row partitions and stationary powers pass" % tested)
