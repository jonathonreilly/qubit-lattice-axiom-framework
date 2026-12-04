"""Exact diagnostics for the CPS map lower bound. No sampling."""

from fractions import Fraction as Q
from math import comb, factorial, prod


def pairings(slots):
    if not slots:
        yield ()
        return
    first, *rest = slots
    for index, partner in enumerate(rest):
        remaining = rest[:index] + rest[index + 1:]
        for pairs in pairings(remaining):
            yield ((first, partner),) + pairs


def mates(pairs):
    result = [0] * (2 * len(pairs))
    for i, j in pairs:
        result[i], result[j] = j, i
    return result


def cycles(left, right):
    seen = set()
    count = 0
    for start in range(len(left)):
        if start in seen:
            continue
        count += 1
        slot = start
        while slot not in seen:
            seen.update((slot, left[slot]))
            slot = right[left[slot]]
    return count


def link_mass(j):
    return Q(comb(2*j, j), (j + 1)**2)


def vertex_floor(j):
    return 2 * prod(Q(2*h + 1, 2*h) for h in range(2, j + 1))


def check_pairings(j):
    matchings = [mates(pairs) for pairs in pairings(range(2*j))]
    reference = matchings[0]
    rows = [[2**cycles(left, right) for right in matchings] for left in matchings]
    total = sum(map(sum, rows))
    assert total == factorial(2*j)
    assert Q(total, factorial(j + 1)**2) == link_mass(j)
    assert Q(sum(weight for row in rows for weight in row if weight == 2),
             total) == Q(1, j)

    for h in range(1, j):
        subset = range(2*h)
        indices = [i for i, pairing in enumerate(matchings)
                   if all(pairing[s] in subset for s in subset)]
        invariant = sum(rows[i][k] for i in indices for k in indices)
        assert Q(invariant, total) == Q(1, comb(2*j, 2*h))

    # Permuting slots sends any choice of the opposite matching to reference.
    assert all(reference[reference[i]] == i for i in range(2*j))
    reference_row = rows[0]
    for other_row in rows:
        conditional = Q(sum(a*b for a, b in zip(reference_row, other_row)),
                        sum(reference_row))
        assert conditional >= vertex_floor(j)


for size in range(1, 5):
    check_pairings(size)
print("1 through 4 pairs: link mass, single cycle, invariant cuts and conditional vertex bound pass")

cut = sum((Q(6, comb(12, 2)), Q(15, comb(12, 4)), Q(10, comb(12, 6))))
assert cut == Q(61, 462) < Q(1, 7)

degree = 13
q = link_mass(degree) / link_mass(degree - 1)
t = q * Q(degree - 1, degree)
d = q * vertex_floor(degree) / vertex_floor(degree - 1)
s_sq = q*q*t*d
assert (q, t, d) == (Q(325, 98), Q(150, 49), Q(675, 196))
assert Q(376, 35)**2 < Q(231, 2) < s_sq < 116 < Q(54, 5)**2
assert 2 * 116**3 < 59 * 53000 < 59 * link_mass(degree)
assert vertex_floor(degree) == Q(11700675, 2097152) > Q(11, 2)

hundredths = 376
taylor_sum = 0
for k in range(2, 13):
    hundredths = 94 * hundredths // (25*k)
    assert Q(hundredths, 100) <= Q(94, 25)**k / factorial(k)
    taylor_sum += hundredths
assert taylor_sum == 3804
assert 1/(1-Q(7, 10)**2/8) == Q(800, 751) < Q(16, 15)
assert Q(2, 59)**2 * Q(285, 8)**3 * Q(5, 54) > Q(24, 5)
site_floor = Q(6, 7) * Q(11, 2) * Q(24, 5)**2 / 104
assert site_floor == Q(2376, 2275) > Q(26, 25)
print("cut failure at most", cut, "s squared", s_sq, "Taylor hundredths", taylor_sum)
print("hand comparison at beta 7/10: site bracket >", site_floor, "> 26/25")
