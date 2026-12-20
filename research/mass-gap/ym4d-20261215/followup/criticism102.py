"""EC102. Exact finite checks of subset differentiation and spatial geometry."""
from fractions import Fraction as Q
from itertools import product


def rank(rows):
    # Dimension of the span over the two element field.
    span = {0}
    for v in rows:
        span |= {u ^ v for u in span}
    return len(span).bit_length() - 1


def check_subset(rows, given, p):
    # Entropies in bits for noiseless linear functions of independent fair bits.
    d = len(rows)
    masks = tuple(product((0, 1), repeat=d))
    def conditional(mask, side):
        return rank(side + [r for r, b in zip(rows, mask) if b]) - rank(side)
    def retained(mask):
        return conditional(mask, []) - conditional(mask, given)
    def weight(mask):
        return p**(d-sum(mask)) * (1-p)**sum(mask)
    def include(mask, j):
        return mask[:j] + (1,) + mask[j+1:]
    loss = retained((1,)*d) - sum(weight(x)*retained(x) for x in masks)
    derivative = sum(weight(x)*retained(x)*(sum(x)/(1-p)-(d-sum(x))/p)
                     for x in masks)
    contributions = 0
    for x in masks:
        for j in range(d):
            if x[j]:
                continue
            y = include(x, j)
            contributions += weight(x)/p * (retained(y) - retained(x))
            for k in range(d):
                if k == j or x[k]:
                    continue
                z = include(x, k)
                for side in ([], given):
                    assert (conditional(include(y, k), side)+conditional(x, side)
                            <= conditional(y, side)+conditional(z, side))
    assert derivative == contributions
    return loss, derivative


for p in [Q(i, 5) for i in range(1, 5)]:
    # The first bit is repeated. The second is disclosed by a pair only.
    assert check_subset([1, 1], [1], p) == (p*p, 2*p)
    assert check_subset([1, 2], [3], p) == (2*p-p*p, 2-2*p)
    assert check_subset([1, 1, 2, 4], [1, 6], p) == (2*p, 2)
    # Reusing the intact exterior for both derivatives would give 0 and 2.
    assert 0 < 2*p and 2-2*p < 2
print("Subset derivatives with both curvatures and their cancellation verified.")


def step(x, j, by):
    return tuple((a+by*(i == j)) % 4 for i, a in enumerate(x))


def plaquette(normal, corner):
    a, b = [i for i in range(3) if i != normal]
    return frozenset(((corner, a), (corner, b),
                      (step(corner, a, 1), b), (step(corner, b, 1), a)))


def support(j, v):
    return frozenset((plaquette(j, v), plaquette(j, step(v, j, 2))))


# Quotient by four-site translations. Verify a spectator witness on every
# plaquette against every other orientation or displacement class.
geometries = {support(j, v) for j in range(3) for v in product(range(4), repeat=3)}
assert len(geometries) == 96
for first, second in product(geometries, repeat=2):
    if first != second:
        assert all(plaq - set.union(*map(set, second)) for plaq in first)
print("All 96 support classes passed the distinct-support spectator test.")


# For the same support, use the active-plaquette coordinates at side 16.
l = 4
centers = list(product(range(l), range(l), range(2*l)))
def cell(x):
    return x[:2] + (x[2]//2,)


examined = 0
for shift, signs, swap in product(centers, product((-1, 1), repeat=3), (0, 1)):
    if shift == (0, 0, 0) and signs == (1, 1, 1) and not swap:
        continue
    twice_mean = 0
    for x in centers:
        z = (x[swap], x[1-swap], x[2])
        y = tuple((a*b+c) % m for a, b, c, m in zip(z, signs, shift, (l, l, 2*l)))
        if cell(x) == cell(y):
            twice_mean += 2 * (x[2] % 2 != y[2] % 2)
        else:
            twice_mean += 1
    assert twice_mean >= 2*l**3*(1-Q(2,l))
    examined += 1
# A two-step normal shift may re-pair members of neighboring cells.
strengths = [1, 2, 2, 1, 1, 2, 2, 1]
shifted = strengths[1:]+strengths[:1]
assert shifted[0] == shifted[1]
print(f"All {examined} nonidentity alignments passed. Re-pairing was detected.")
