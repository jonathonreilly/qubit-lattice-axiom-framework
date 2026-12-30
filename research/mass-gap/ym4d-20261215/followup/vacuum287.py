"""FM287. Exact finite diagnostics for the incidence and scalar arguments."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import factorial


def incidence():
    # Generate the pentads from the symplectic pairing in CP142 (4).
    def interchange(z):
        return (z >> 1) | ((z & 1) << 1)

    def chi(v, w):
        b, q = divmod(v, 4)
        d, p = divmod(w, 4)
        return (-1) ** (((q & interchange(d)).bit_count()
                          + (p & interchange(b)).bit_count()) % 2)

    stars = [s for s in combinations(range(1, 16), 5)
             if all(chi(v, w) == -1 for v, w in combinations(s, 2))]
    assert len(stars) == 6
    for s in stars:
        for w in range(16):
            assert sum(chi(v, w) for v in s) == (
                5 if not w else (-3 if w in s else 1))
    edges = [frozenset((6, 7))]
    for label in range(1, 16):
        edges.append(frozenset(i for i, s in enumerate(stars) if label in s))
    assert set(edges[1:]) == {frozenset(e) for e in combinations(range(6), 2)}
    assert edges[1] | edges[2] | edges[3] == set(range(6))

    # The marked level comes first. Allow arbitrary parallel levels and ties.
    cases = set()
    for top in combinations_with_replacement(range(16), 3):
        head = (0,) + top
        degrees = [sum(i in edges[k] for k in head) for i in range(8)]
        for fifth in range(16):
            if 0 in degrees:
                assert max(degrees) >= 2
                cases.add("miss")
            elif fifth not in head:
                vertex = min(edges[fifth])
                partner, = [edges[k] - {vertex} for k in head if vertex in edges[k]]
                assert partner.isdisjoint(edges[fifth])
                cases.add("other")
            elif fifth:
                assert head.count(0) == 1
                cases.add("parallel")
            else:
                assert all(degrees[i] == 1 for i in range(6))
                cases.add("neutral")
    assert cases == {"miss", "other", "parallel", "neutral"}

    # Sharpness on the reduced data. The two old and two new edges below
    # alternate around a four-cycle. The reduced old value is 1-d, d<=s^4.
    a, b, c, d = (*edges[1], *edges[2])
    assert {a, c} in edges and {b, d} in edges
    for s in (F(1, 16), F(1, 128)):
        for count in (1, 2):
            lower = F(4, count) * (s**2 - 2*s**4) / s**2
            assert lower > F(39, 10*count)
        assert 1 - s**4 + s > 1  # split a single sector, violating its cap
    return len(stars)


def constants():
    split = F(5, 16)
    assert (1 + 4*split) * F(3, 4)**3 < 1
    assert 4*split + 3*F(1, 4) == 2
    x = F(5, 56)
    purity = (1+2*x*x)/(1+x)**2
    assert purity == F(3186, 3721) and 1/purity - 1 < split < F(1, 2)
    delta = 4*x
    y4 = F(9, 10)
    assert y4**3*(1+delta) < 1 and sum(y4**j for j in range(4)) > 3
    assert 2*y4**4 > 1+delta**4
    deficit = 3*(1-y4)
    for tmax, ymax, next_bound in [(F(2, 3), F(2, 5), F(1, 64)),
                                    (F(3, 8), F(1, 5), F(1, 1000))]:
        assert delta + deficit < tmax
        assert (tmax+min(1-y4, deficit))/2 < ymax
        assert tmax*ymax**3/3 <= next_bound  # both input bounds are strict
        deficit = next_bound
    assert (delta+deficit)**2/4 < F(1, 31)

    # Coefficients of the linear secants as ordered pairs of formal log terms.
    def secants(periods):
        pair = (F(0), F(0))
        for p in periods:
            pair = tuple((pair[i]+int(p == target))/(1-p)
                         for i, target in enumerate((F(1, 2), F(1, 4))))
        return tuple(z/4 for z in pair)

    a = F(1, 4)
    assert secants((a, a, a)) == (0, F(37, 27))
    assert secants((2*a, a, a)) == (F(8, 9), F(7, 9))
    assert (1-split)**27*(1+split)**37 < 1 and 64*split > 10
    assert (1-split)**9*(1+2*split**2)**8*(1+split)**7 < 1
    assert 2-16*split+4*split**2+64*split**3 < 0
    return purity


def controls():
    purity = constants()
    for p in (F(1, 2), F(1, 10**90)):
        for y in (F(1, 32), 1-F(1, 10**50), F(1)):
            # Direct reversible stochastic matrix at t, and trace after doubling.
            masses = [1-p, p]
            matrix = [[y*(i == j)+(1-y)*masses[j] for j in range(2)]
                      for i in range(2)]
            first = sum(matrix[i][i] for i in range(2))
            second = sum(matrix[i][j]*matrix[j][i] for i in range(2)
                         for j in range(2))
            assert first == 1+y and second == 1+y*y
            assert (second/first**2 >= purity) == (y == F(1, 32))
            assert (second/first**2 == F(1, 2)) == (y == 1)
            if y == F(1, 32):
                assert first**30 > 2
    z = F(1, 32)
    assert ((1+z)/(1-z))**3-1 < F(1, 2)
    # pi < 22/7. Upper bound exp(44/7) by a Taylor sum with geometric tail.
    r = F(44, 7)
    upper = sum(r**k/factorial(k) for k in range(20))
    upper += r**20/factorial(20)/(1-r/21)
    assert 21/upper > F(1, 31)
    return purity


if __name__ == "__main__":
    print("FM287 pentads", incidence(), "fixed-size purity", controls())
