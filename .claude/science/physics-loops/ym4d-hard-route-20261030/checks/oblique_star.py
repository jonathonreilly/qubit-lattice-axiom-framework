"""Check the two endpoint changes by exact Wilson enumeration on Z/2.

Sum the entire periodic four-dimensional action. All four outgoing
links at the origin are integrated out. This finite group check
exercises the support, sign and orientation logic separately from
the estimates for SU(2).
"""
from fractions import Fraction
from itertools import combinations, product


def check(n):
    origin = (0,)*4
    sites = list(product(range(n), repeat=4))
    destinations = {
        (x, j): tuple((v+(a == j)) % n for a, v in enumerate(x))
        for x in sites for j in range(4)
    }
    links = list(destinations)
    faces = [
        ((x, a), (destinations[x, a], b), (destinations[x, b], a), (x, b))
        for x in sites for a, b in combinations(range(4), 2)
    ]

    def outside(*flips):
        return {
            e: (-1 if (e[0] in flips) != (destinations[e] in flips) else 1)
            for e in links if e[0] != origin
        }

    a, b = (destinations[origin, j] for j in (0, 1))
    ref, start, end = outside(a), outside(origin, a), outside(b)

    def difference(v):
        return {e[0] for e in v if v[e] != ref[e]}

    assert difference(start).isdisjoint(difference(end)) == (n > 2)

    def mean(v, factor):
        mass = value = 0
        data = v.copy()
        for u in product((-1, 1), repeat=4):
            for j in range(4):
                data[origin, j] = u[j]
            action = sum(1-data[p]*data[q]*data[r]*data[s] for p, q, r, s in faces)
            weight = Fraction(1, factor**action)
            mass += weight
            value += weight * (u[1]-u[0])/2
        return mass, value/mass

    # factor = exp(beta). Compare normalized conditional means and
    # partition functions, including a zero-coupling control.
    for factor in (1, 2):
        z, f = mean(ref, factor)
        assert mean(start, factor) == mean(end, factor) == (z, -f)
        if factor == 1:
            assert f == 0
        else:
            assert 4*f > 3
    print("period", n, "faces", len(faces), "mean", f,
          "shared changed sites", len(difference(start) & difference(end)))


if __name__ == "__main__":
    for size in (2, 3, 4):
        check(size)
