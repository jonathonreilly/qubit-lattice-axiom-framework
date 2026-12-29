"""Exact shell check for a stationary refresh chain with escaped second moments."""
from fractions import Fraction as F


def low(j, x):
    return x * min(1, max(0, 2 - abs(x)/2**j))


for n in (5, 17, 29):
    # Each absolute amplitude has both signs equally likely. Remaining mass at zero.
    law = [(3*F(2)**j/2, F(4, 9*n*4**j)) for j in range(1, n+1)]
    assert sum(w for x,w in law) < 1
    shells = [[low(i+1,x)-low(i,x) for x,w in law] for i in range(n+1)]
    for j,(x,w) in enumerate(law):
        assert sum(f[j] for f in shells) == x
    for r in (F(1,2),F(2,3),F(1)):
        # Each step either retains or redraws independently. Only retention
        # survives for odd marks. Two-step return needs both retentions.
        def diff(f,g):
            return sum((r*f[j]-r*r*f[j])*w*g[j] for j,(x,w) in enumerate(law))
        full = sum(diff(f,g) for f in shells for g in shells)
        assert full == r-r*r
        diagonal = [diff(f,f) for f in shells]
        assert max(diagonal) == full/(2*n)
        assert sum(diagonal) == full/2
        if r < 1:
            assert full > sum(diagonal) > 0
        else:
            assert full == 0
print("CS267 exact shell, overlap and stationary controls passed")
