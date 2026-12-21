"""Exact real rotation and power tests for the Wilson pillow estimate.
Run with python3 -W error rank132.py. No Wilson sampling.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt

d = 4
# Each row of a basis below is twice a unit vector. With probability 1/3
# take coordinates. Otherwise change all four column signs independently
# in the Walsh basis. Picking a uniform row integrates fourth moments.
coordinate = [[2*int(i == j) for j in range(d)] for i in range(d)]
walsh = ((1, 1, 1, 1), (1, 1, -1, -1),
         (1, -1, 1, -1), (1, -1, -1, 1))
bases = [(8, coordinate)]
for signs in product((-1, 1), repeat=d):
    bases.append((1, [[a*b for a, b in zip(row, signs)] for row in walsh]))
total = sum(weight for weight, _ in bases)
for _, rows in bases:
    for i, j in product(range(d), repeat=2):
        assert sum(a*b for a, b in zip(rows[i], rows[j])) == 4*(i == j)
for i, j, k, l in product(range(d), repeat=4):
    moment = sum(weight*q[i]*q[j]*q[k]*q[l]
                 for weight, rows in bases for q in rows)
    pairs = (i == j and k == l)+(i == k and j == l)+(i == l and j == k)
    assert F(moment, 16*total*d) == F(pairs, d*(d+2))


def transpose(x):
    return list(zip(*x))


def multiply(x, y):
    return [[sum(a*b for a, b in zip(r, c)) for c in transpose(y)] for r in x]


def fourth(x):
    return sum(z*z for row in multiply(x, transpose(x)) for z in row)


def gram(x):
    return multiply(x, transpose(x))


def test(slices):
    # The last index is the real leg on which the basis changes.
    # Integer matrices stand for unnormalized tensors.
    m, n = len(slices[0]), len(slices[0][0])
    norm2 = sum(v*v for x in slices for row in x for v in row)
    a = fourth([[v for x in slices for v in x[i]] for i in range(m)])
    b = fourth([[row[j] for x in slices for row in x] for j in range(n)])
    cross = 0
    for x, y in product(slices, repeat=2):
        z = multiply(transpose(x), y)
        cross += sum(z[i][j]*z[j][i] for i, j in product(range(n), repeat=2))
    assert abs(cross) <= min(a, b)
    # Evaluate the fourth power by direct rotation, apart from the pairings.
    moment = 0
    costs = []
    for weight, rows in bases:
        values = []
        for q in rows:
            y = [[sum(c*x[i][j] for c, x in zip(q, slices))
                  for j in range(n)] for i in range(m)]
            values.append(fourth(y))
        moment += weight*sum(values)
        costs.append(sum(sqrt(v) for v in values)/(4*norm2))
    assert F(moment, 16*total) == F(a+b+cross, d+2)
    # Only these square-root comparisons use floating point.
    upper = sqrt(d*(a+b+cross)/(d+2))/norm2
    assert min(costs) <= upper+1.e-13
    assert upper <= sqrt(3*max(a, b))/norm2+1.e-13
    return F(cross, norm2**2), costs[0], min(costs)


# An unrotated basis can fail even for small reduced purities on both legs.
ghz = [[[int(i == j == k) for j in range(d)]
        for i in range(d)] for k in range(d)]
x, raw, best = test(ghz)
assert x == F(1, 4) and raw > sqrt(3/4) and best == .5
# Left multiplication by the four quaternion units. Here the extra real
# crossing has the opposite sign. Omitting it fails the exact moment.
units = [
    [[int(i == j) for j in range(4)] for i in range(4)],
    [[0,-1,0,0], [1,0,0,0], [0,0,0,-1], [0,0,1,0]],
    [[0,0,-1,0], [0,0,0,1], [1,0,0,0], [0,-1,0,0]],
    [[0,0,0,-1], [0,0,-1,0], [0,1,0,0], [1,0,0,0]],
]
assert test(units)[0] == F(-1, 8)
test([[[((k+1)*(i+3)+j*j+2*i*j) % 11-5
        for j in range(5)] for i in range(3)] for k in range(d)])
print("Real fourth moment, both crossing signs and unrotated failure passed")

# Rank split with q=5. Product of the dimensions is usable when both
# windows are finite and their upper rank exponents sum to at most one.
q = 5
saving = F(q-1, 5*q-1)
assert saving == F(1, 6)
for k, l in product(range(q+1), repeat=2):
    if k+l+2 <= q:
        assert k < q and l < q
        assert (1-saving)*F(k+l+2, q)-1 <= -saving
    else:
        assert -(1-saving)*F(k+l, 4*q) <= -saving


def coefficient(x, y, aspect, factor):
    # x = aspect^(1/10), y = 2^(-1/10). Increasing in both arguments.
    return x/4*(2+y+F(11, 9)/(aspect-1)*(1+factor*y))


yl, yu = F(9330, 10000), F(9331, 10000)
assert yl**10 < F(1, 2) < yu**10
for aspect, m in ((F(37, 4), 12491), (F(9), 12457)):
    xl, xu = F(m, 10000), F(m+1, 10000)
    assert xl**10 < aspect < xu**10
    upper = coefficient(xu, yu, aspect, 1-saving)
    # Removing the saving fails. Even a 1/9 saving misses this exponent.
    lower = coefficient(xl, yl, aspect, F(8, 9))
    assert upper < 1 < lower < coefficient(xl, yl, aspect, 1)
    print("aspect", aspect, "upper", upper, "damaged lower", lower)
