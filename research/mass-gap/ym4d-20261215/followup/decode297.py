"""DS297. Exact finite diagnostics, not an integral evaluation."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import comb, factorial

# Pure gauges in a cyclic subgroup. A mixed corner gives exactly one
# unpaired gauge. This is a finite support check, not SU(2) integration.
for labels in product(range(3), repeat=4):
    j = next((i for i in range(4) if labels[i-1] != labels[i]), None)
    if j is None:
        continue
    outputs = set()
    for u in range(7):
        g = {(j, labels[j]): u}
        outputs.add(sum(g.get((i, a), 0) - g.get(((i+1)%4, a), 0)
                        for i, a in enumerate(labels)) % 7)
    assert len(outputs) == 7
# Duplicating the frame on every sheet would give pure holonomy always.
for w in range(1, 8):
    for b in range(8):
        hits = sum(2*sum(i < b for i in sample) >= w
                   for sample in combinations(range(7), w))
        assert F(hits, comb(7,w)) <= 2**w * F(b,7)**((w+1)//2)
for r in range(2, 8):
    ps = list(permutations(range(r)))
    for k in range(1, r+1):
        hits = sum(sum(i == a for i, a in enumerate(p)) >= k for p in ps)
        assert hits * factorial(k) <= factorial(r)
    v = [0]*(r-1) + [10**10]
    for p in ps:
        assert sum((v[i]-v[a])**2 for i,a in enumerate(p)) <= 4*sum(x*x for x in v)

# The constant component must be removed before scale comparison.
def C(j,b,a):
    return a + F(6,j**8) + 4*b*F(1,j**4)
for b in (0,F(1,1000),13):
    def D(n):
        return C(n,b,27)-C(2*n,b,27)
    for j in range(32, 160):
        assert 8*D(2*j) <= D(j) and D(j//2) <= 512*D(j)
        assert 8*C(2*j,b,27) > C(j,b,27)
assert 512*F(1,4096)/(1-F(1,256)) < F(1,6)
assert F(1,8)/F(3,4)==F(1,6)
assert F(3,4)<1-2*F(1,24)-F(1,12)
assert F(1,4)+2*F(1,4)==1-F(1,4)
print("DS297 finite corner, sampling, permutation and spectral tests passed")
