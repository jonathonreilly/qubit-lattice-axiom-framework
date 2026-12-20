"""Exact checks for VC107 and CT107. This nine-bit model is a control only."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

# A positive three-row cylinder with a path of three sites in each row.
# The two outer columns are independent given the middle column.
states = list(product((-1, 1), repeat=9))
indices = set(range(9))
edges = [(3*t+i, 3*t+i+1) for t in range(3) for i in (0, 1)]
edges += [(i, i+3) for i in range(6)]
adj = {i: {j for j in indices if (i, j) in edges or (j, i) in edges} for i in indices}
weights = [prod((2 + (i+j) % 3 if x[i] == x[j] else 1) for i, j in edges)
           for x in states]
sweep = (3, 5, 4)
color = (0, 2)
columns = {e: (e, e+3, e+6) for e in range(3)}


def subsets(seq):
    for a in range(len(seq)+1):
        yield from combinations(sorted(seq), a)


def avg(v, hidden, uniform=False):
    """Sum over fibers directly, including full columns or several at once."""
    kept = sorted(indices.difference(hidden))
    keys = [tuple(x[j] for j in kept) for x in states]
    mass = defaultdict(int)
    total = defaultdict(int)
    for z, k, w in zip(v, keys, weights):
        if uniform:
            w = 1
        mass[k] += w
        total[k] += w*z
    means = {k: Q(total[k], mass[k]) for k in mass}
    return [means[k] for k in keys]


def sub(v, w):
    return [a-b for a, b in zip(v, w)]


def inner(v, w):
    return sum(a*b*p for a, b, p in zip(v, w, weights))


def defects(v, test, uniform=False):
    for i in test:
        v = sub(v, avg(v, (i,), uniform))
    return v


def history(v, rejected):
    for i in sweep:
        p = avg(v, (i,))
        v = sub(v, p) if i in rejected else p
    return v


def row(t):
    return [Q(x[t]*x[t+2] + 2*x[t+1] + 3*x[t]*x[t+1]*x[t+2]) for x in states]


f = row(3)
hist = {A: history(f, A) for A in subsets(sweep)}
g = hist[()]
assert sum(inner(v, v) for v in hist.values()) == inner(f, f)
assert inner(f, f)-inner(g, g) <= inner(sub(f, row(6)), sub(f, row(6)))
assert not any(avg(sub(f, g), sweep))
tested = 0
shared = 0
for S in subsets(color):
    if not S:
        continue
    for test in product(*(columns[e] for e in S)):
        target = defects(g, test)
        near = [adj[i].intersection(sweep) for i in test]
        recovered = [Q(0)]*len(f)
        for A in subsets(set.union(*near)):
            c = sum((-1)**len(J) for J in subsets(A)
                    if all(n.intersection(J) for n in near))
            if c:
                part = defects(hist[A], test)
                recovered = [x+c*y for x, y in zip(recovered, part)]
                if len(A) < len(S) and any(part):
                    shared += 1
        assert recovered == target
        assert defects(target, test, True) == defects(g, test, True)
        tested += 1
assert tested == 15 and shared > 0
print("Ordered histories conserve squared norm. Mixed tests:", tested)
print("Nonzero shared-neighbor terms lost by requiring distinct hits:", shared)

# (7) on true conditional fibers. Compare a simultaneous resampling against
# singleton projections and their overlap. Changing the sign must fail.
both = columns[0]+columns[2]
left = sub(g, avg(g, both))
single = [sub(g, avg(g, columns[i])) for i in color]
overlap = sub(single[0], avg(single[0], columns[2]))
assert inner(overlap, overlap) > 0
assert inner(left, left) == sum(inner(v, v) for v in single)-inner(overlap, overlap)
assert inner(left, left) != sum(inner(v, v) for v in single)+inner(overlap, overlap)
assert avg(avg(g, columns[0]), columns[2]) == avg(g, both)
print("Direct and expanded two-column costs agree. Wrong overlap sign rejected.")

# Fresh conditional draws of the middle after the outside change the answer.
def outside(v):
    return avg(v, both)


def middle(v):
    return avg(v, columns[1])


assert middle(outside(f)) != outside(middle(f))
for moves in (2, 3, 8, 11):
    schedule = ([outside, middle]*moves)[:moves]
    end = f
    payment = Q(0)
    for project in reversed(schedule):
        end = project(end)
        payment += inner(f, sub(f, project(f)))
    assert 0 < inner(f, sub(f, end)) <= 2*payment
print("Noncommuting stationary posterior scans: 2, 3, 8 and 11 moves")

# Absolute conditional covariance need not be bounded by a raw pairing.
a, b = [Q(1), Q(0)], [Q(0), Q(1)]
raw = sum(x*y for x, y in zip(a, b))/2
assert raw == 0 and raw-sum(a)*sum(b)/4 < 0
for length in range(1, 128):
    assert 2**length * Q(1, 16)**((length+1)//2) <= Q(4, 16)*Q(1, 2)**max(length-2, 0)
    # Logarithmic cost per column in (8), after removing the fixed constant.
    assert 72-200*((length+1)//2) <= -28*length
print("One-sided covariance control and 127 failed-group exponents passed.")
