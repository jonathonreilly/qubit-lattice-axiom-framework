"""Finite-level and rare-signal checks for VR127."""
from math import sqrt, log

for k in (8, 32, 128, 512):
    p = [2.0**(-i) for i in range(k)]
    a = [1/sqrt(z) for z in p]
    second = sum(x*y*min(u, v) for x, u in zip(a, p) for y, v in zip(a, p))
    assert k <= second < 6*k
    assert sum(x*sqrt(u) for x, u in zip(a, p))**2 == k*k
    for delta in (.25, .01, 1e-5):
        total = sum(x*y*min(u, v, delta*sqrt(u*v)) for x, u in zip(a, p)
                    for y, v in zip(a, p))
        assert total <= 20*delta*(1+log(1/delta))*second
    print(k, 'levels, squared triangle bound divided by raw square', round(k*k/second, 3))
for mask in range(1, 64):
    # All ways to keep some of the six unit-height intervals.
    G = [sum((mask >> i) & 1 for i in range(v)) for v in range(7)]
    for j in range(G[-1]):
        assert any((mask >> t) & 1 and all((G[v] > j) == (v > t)
                   for v in range(7)) for t in range(6))
print('All 63 compressions passed')
