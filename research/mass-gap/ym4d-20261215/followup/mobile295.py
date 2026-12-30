"""Exact diagnostics for MT295. Run with python3 mobile295.py."""
from itertools import combinations, permutations, product
from fractions import Fraction as Q
from math import comb, factorial

# One priority per block, with nearest-neighbor conflicts on a cycle.
n = 7
neighborhoods = [{(i-1) % n, i, (i+1) % n} for i in range(n)]
freq = [0]*n
pair = 0
hit = 0
lists = [{i, (i+1) % n, (i+2) % n} for i in range(n)]
for p in permutations(range(n)):
    keep = {i for i in range(n) if p[i] == max(p[j] for j in neighborhoods[i])}
    assert all((i+1) % n not in keep for i in keep)
    for i in keep:
        freq[i] += 1
    pair += int({0, 3} <= keep)
    hit += int(all(keep & s for s in lists))
assert min(freq) == max(freq) == factorial(n)//3
assert pair*9 == factorial(n)
assert 0 < hit < factorial(n)

# A common paired set kills a sum of words with different odd positions.
lists = [{0, 1, 2}, {2, 3, 4}, {4, 5, 0}]
coef = [2, -3, 5]
n = 6
p = [Q(i+1, 8) for i in range(n)]


def word(x):
    return sum(c*product_of(x[i] for i in s) for c, s in zip(coef, lists))


def product_of(it):
    y = Q(1)
    for x in it:
        y *= x
    return y


total, miss, miss_prob = Q(0), Q(0), Q(0)
for mask in product((0, 1), repeat=n):
    paired = {i for i, x in enumerate(mask) if x}
    mass = product_of(a if x else 1-a for a, x in zip(p, mask))
    value = Q(0)
    for bits in product((-1, 1), repeat=len(paired)):
        x = [1]*n
        for i, y in zip(sorted(paired), bits):
            x[i] = y
        value += Q(word(x), 2**len(paired))
    if all(paired & s for s in lists):
        assert value == 0
    else:
        miss += mass*value
        miss_prob += mass
    total += mass*value
assert total == miss != 0
assert miss_prob <= sum(product_of(1-p[i] for i in s) for s in lists)
direct = sum(c*product_of(1-p[i] for i in s) for c, s in zip(coef, lists))
assert total == direct

# Binary failure when virtually every possible set can be selected.
b = 1000
l = b//2
squared = Q(sum(comb(b, j)*9**j*7**(b-j) for j in range(l, b+1)), 16**b)
assert squared > Q(999, 1000)
assert Q(3, 4)**l < Q(1, 10**60)
print("MT295 exact priority, joint cancellation and large-family checks passed")
