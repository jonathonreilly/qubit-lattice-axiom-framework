"""WG36. Exact finite checks of the local variance argument. Python 3."""
from fractions import Fraction as Q
from itertools import combinations, product


def basis(i):
    return tuple(int(a == i) for a in range(4))


def plus(*vectors):
    return tuple(map(sum, zip(*vectors)))


def times(c, v):
    return tuple(c*x for x in v)


def diff(v, w):
    return plus(v, times(-1, w))


def norm2(v):
    return sum(x*x for x in v)


def wedge(v, w):
    return tuple(v[i]*w[j]-v[j]*w[i] for i, j in combinations(range(4), 2))


def lin(c, w):
    return plus(*(times(t, x) for t, x in zip(c, w)))


# Enumerate all faces on full four-tori, including both time neighbors.
for n in (4, 5):
    def shift(x, mu):
        return tuple((b+(a == mu)) % n for a, b in enumerate(x))

    origin = (0, 0, 0, 0)
    for direction in (1, 2, 3):
        edge = (origin, direction)
        stars = []
        for x in product(range(n), repeat=4):
            for a, b in combinations(range(4), 2):
                face = {(x, a), (x, b), (shift(x, a), b), (shift(x, b), a)}
                if edge in face:
                    stars.append(face-{edge})
        opposite = [next(f for f in s if f[1] == direction) for s in stars]
        assert len(stars) == 6
        assert {f[0][0] for f in opposite} == {0, 1, n-1}
        assert sum(f[0][0] != 0 for f in opposite) == 2
        assert all(sum(f in s for s in stars) == 1 for f in opposite)
    print(f"side={n} six private opposite edges per spatial direction, two temporal")

# Check all coefficient contrasts on a box by integer arithmetic.
ws = [basis(0), basis(1), basis(2), basis(3), basis(0), basis(1)]
W = plus(*ws)
ratios = []
for four in product(range(-2, 3), repeat=4):
    if not any(four):
        continue
    c = four + (0, 0)
    s = lin(c, ws)
    mean = Q(sum(c), 6)
    scatter = sum((x-mean)**2 for x in c)
    lhs = sum(norm2(diff(times(x, W), s)) for x in c)
    assert lhs == scatter*norm2(W) + 6*norm2(diff(s, times(mean, W)))
    ratios.append(scatter/norm2(c))
assert min(ratios) == Q(1, 3)
# The constant coefficient direction loses all contrast without temporal terms.
assert wedge(plus(*ws[:4]), plus(*ws[:4])) == (0,)*6
assert sum((1-Q(4, 4))**2 for _ in range(4)) == 0
assert norm2(wedge(plus(*ws[:4]), W)) > 0
print(f"contrast min={min(ratios)} over {len(ratios)} vectors, spatial-only min=0")

# A unit rational orbit, with one axis fixed and transverse covariance 3/25.
# Evaluate the original bivector at each point, before applying the formula.
c = (2, -1, 3, 1, 0, 0)
bad = 0
minimum = None
for j in range(6):
    fixed = ws[:j] + [(0,)*4] + ws[j+1:]
    a, b = lin(c, fixed), plus(*fixed)
    h = diff(times(c[j], b), a)
    assert norm2(h) > 0
    for axis in range(4):
        vals = []
        for k, sign in product(range(4), (-1, 1)):
            if k == axis:
                continue
            z = plus(times(Q(4, 5), basis(axis)), times(Q(3*sign, 5), basis(k)))
            trial = ws[:j]+[z]+ws[j+1:]
            value = wedge(lin(c, trial), plus(*trial))
            assert value == plus(wedge(a, b), wedge(z, h))
            bad += value != plus(wedge(a, b), wedge(z, plus(times(c[j], b), a)))
            vals.append(value)
        mu = times(Q(1, 6), plus(*vals))
        var = sum(norm2(diff(value, mu)) for value in vals)/6
        assert var == Q(3, 25)*(2*norm2(h)+h[axis]**2)
        ratio = var/(Q(3, 25)*norm2(h))
        minimum = min(minimum, ratio) if minimum is not None else ratio
assert minimum >= 2 and bad > 0
print(f"conditional wedge variance min ratio={minimum}, wrong-sign defects={bad}/144")
