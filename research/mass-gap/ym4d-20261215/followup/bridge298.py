"""BR298. Finite checks of the two-mask multiplier, tails and deletion sums."""
from fractions import Fraction as F
from itertools import combinations, product


def spectrum(i, j):
    dims = range(abs(i-j)+1, i+j, 2)
    assert sum(dims) == i*j
    return [(1 + F(1, i*i) + F(1, j*j) + F(1, l*l))/4 for l in dims]


for i, j in product(range(1, 32), repeat=2):
    if (i, j) != (1, 1):
        assert max(spectrum(i, j)) <= (F(5, 8) if max(i, j) <= 2 else F(5, 9))
assert max(spectrum(2, 2)) == F(5, 8)
assert max(spectrum(3, 3)) == F(5, 9)
# One shared mask on both trials would preserve the diagonal singlet.
assert (1 + F(1, 1))/2 > max(spectrum(2, 2))
for q in range(1, 7):
    bad = sum(len(set(x)-{0}) <= 1 for x in product(range(4), repeat=q))
    assert bad == 3*2**q-2
    assert F(bad, 4**q) <= 3*F(1, 2)**q

# Independent-set deletion bound for every five-vertex graph, alternating signs.
n = 5
verts = frozenset(range(n))
edges = tuple(combinations(range(n), 2))
weights = [F((-1)**j * (j+1), 500) for j in range(n)]
for mask in range(1 << len(edges)):
    pairs = [set(e) for i, e in enumerate(edges) if mask >> i & 1]
    sums = {frozenset(): F(1)}
    for size in range(1, n+1):
        for seq in combinations(verts, size):
            s = frozenset(seq)
            for v in s:
                rem = s-{v}
                far = rem - set().union(*(e for e in pairs if v in e))
                value = sums[rem] + weights[v]*sums[far]
                assert sums.setdefault(s, value) == value
                assert value > 0
                assert abs(value/sums[rem]-1) <= 2*abs(weights[v])
assert 1-2*F(3, 4) < 0  # two adjacent large negative activities

# Hidden sign transition on a finite surrogate with b=E F^2.
u, b, m = F(9, 10), F(3, 4), 5
amp = u
for _ in range(m-1):
    amp *= b*u
assert amp*b == (b*u)**m
print("BR298: two-mask spectrum, stopping, deletion and hidden sign OK")
