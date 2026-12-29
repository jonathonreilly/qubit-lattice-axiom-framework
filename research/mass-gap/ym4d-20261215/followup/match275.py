"""Exact finite diagnostics for WM275. Python 3, standard library."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from math import prod

# Exponentiate every marginal relative entropy by the SAME denominator.
bits = tuple(product((-1, 1), repeat=3))
windows = ((0, 1), (1, 2), (2, 0))

def marginal_divergence_power(weights, window):
    total = sum(weights)
    counts = {}
    for bit, wt in zip(bits, weights):
        cell = tuple(bit[j] for j in window)
        counts[cell] = counts.get(cell, 0) + wt
    return prod(Q(n * 2**len(window), total)**n for n in counts.values() if n)

def entropy_test(weights):
    left = prod(marginal_divergence_power(weights, r) for r in windows)
    right = marginal_divergence_power(weights, (0, 1, 2))
    assert left <= right**2
    return left, right

for values in product((0, 1), repeat=len(bits)):
    if sum(values):
        entropy_test(values)
left, right = entropy_test([2 + b[0] for b in bits])
assert left == right**2 and left > right  # deleting the incidence factor fails
left, right = entropy_test([3 + b[0]*b[1]*b[2] for b in bits])
assert left == 1 < right

# Local inputs overlap. Compare full moments with products of marginal moments.
def scores(b):
    return [Q(2)**(b[i] + b[i]*b[j]) for i, j in windows]

def mean(seq):
    seq = tuple(seq)
    return sum(seq, Q(0)) / len(seq)

common = mean(prod(scores(b)) for b in bits)
separate = prod(mean(scores(b)[i]**2 for b in bits) for i in range(3))
assert common**2 <= separate
assert common > prod(mean(scores(b)[i] for b in bits) for i in range(3))

# Essential envelopes conditional on the first two inputs, including unequal widths.
def read(b):
    x, y, z = b
    return Q(x + y + (1 + x)*z, 4)

def stats(b):
    cell = [read(v) for v in bits if v[:2] == b[:2]]
    lo, hi = min(cell), max(cell)
    assert lo <= read(b) <= hi
    return read(b), (lo + hi)/2, hi - lo

rows = [stats(b) for b in bits]
required = 0
for four in product(rows, repeat=4):
    (x, y, z, t), (p, q, r, s), widths = zip(*four)
    missing = (x-y)*(z-t) - (p-q)*(z-t) - (x-y-p+q)*(r-s)
    price = sum(w*w for w in widths)/4
    assert missing <= price
    required += int(missing == price > 0)
assert required > 0
for n in (4, 16, 64):
    rare = Q(1, 2**n)
    assert 4*rare*(1-rare) < 4*rare  # small variance
    assert max((-1, 1)) - min((-1, 1)) == 2  # full unresolved width

# Enumerate periodic faces, verify the eight update classes and 18 distinct
# other edges in the six staple paths. Include links crossing a seam.
def step(x, j, delta=1):
    return tuple((a + delta*(i == j)) % 8 for i, a in enumerate(x))

def square(x, i, j):
    return {(x, i), (step(x, i), j), (step(x, j), i), (x, j)}

def color(e):
    x, i = e
    return i, sum(x) % 2

for x in product((0, 1, 7), repeat=4):
    for i in range(4):
        faces = [square(y, i, j) for j in range(4) if j != i
                 for y in (x, step(x, j, -1))]
        assert all(len(set(map(color, f))) == 4 and (x, i) in f for f in faces)
        assert len(set.union(*faces) - {(x, i)}) == 18
        assert any(len({j for _, j in f}) < len(f) for f in faces)  # direction alone

# Q8 finite-subgroup analogue of the common mass in (4) at beta=log 2.
# All six staples vary freely in Q8, represented by signed coordinate axes.
axes = tuple(tuple(sign * int(i == j) for i in range(4))
             for j in range(4) for sign in (-1, 1))
smallest = [Q(1)]*len(axes)
for row in combinations_with_replacement(axes, 6):
    h = tuple(map(sum, zip(*row)))
    w = [Q(2)**sum(a*b for a, b in zip(q, h)) for q in axes]
    norm = sum(w)
    smallest = [min(a, b/norm) for a, b in zip(smallest, w)]
Z6 = mean(Q(2)**(6*q[0]) for q in axes)
assert sum(smallest) == Q(1, 64)/Z6 < Q(1, 64)  # dropping normalizer fails
print("WM275 entropy, overlapping moments, four copies, staples and Q8 checks passed")
