"""RC270. Exact polynomial cubature, pressure and charge controls."""
from fractions import Fraction as Q
from itertools import product


def trace(rule, t):
    # Polynomial kernel 5+xy, same entry at both uses of each row.
    return sum(product_cycle(nodes) for nodes in product(rule, repeat=t))


def product_cycle(nodes):
    result = Q(1)
    for i, (x, w) in enumerate(nodes):
        result *= w * (5 + x * nodes[i-1][0])
    return result


full = [(x, Q(1, 5)) for x in range(-2, 3)]
grid = [(-2, Q(1, 4)), (0, Q(1, 2)), (2, Q(1, 4))]
wrong = [(0, Q(1))]
for t in range(2, 6):
    assert trace(full, t) == trace(grid, t) == 5**t + 2**t
    assert trace(wrong, t) == 5**t

# Squared real chord after complex perturbation and the tail transfer.
for u, x, y in product(range(-9, 10), repeat=3):
    assert (u+x)**2-y*y >= Q(u*u, 2)-x*x-y*y
for v in range(4, 16):
    q = 2*v+1
    assert 3*q-3*(q-3) == 9
    for a, b in product(range(v+1), repeat=2):
        r, c = Q(a, v), Q(b, v)
        for t in (2, 3, 5, 24):
            assert abs(r**t-c**t) <= t*(r+c)*abs(r-c)

# Period growth is essential without an assumed edge.
a, b = Q(9999, 10000), Q(99, 100)
assert a**100-b**100 > Q(1, 2)
assert a-b < Q(1, 100)
print("RC270 rational controls passed")
