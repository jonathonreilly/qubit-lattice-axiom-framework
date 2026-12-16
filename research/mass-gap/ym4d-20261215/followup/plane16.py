"""Exact exponent checks for plane16. No Wilson estimates assumed by execution."""
from fractions import Fraction as Q
from math import ceil

def check(t):
    delta = (1-t)/32
    a = (1+t)/2
    r = 1-delta
    b = t/2-delta
    assert a < r and t < a and b < Q(1,2)
    assert b <= min((1-delta)*t/2, a/2)
    assert 3*a/2 <= r+b
    assert 3*a/2 > r  # a residual without signed gain fails here
    assert t-r < -delta
    assert -2 <= -r-b
    assert r-2-b <= -r-b
    assert r-3 <= -r-b
    assert r > b
    N = ceil(5/delta)
    assert N*delta >= max(3*a/2,t+b)
    # Each update uses only previous-level gain on the nonterminal costs.
    for i in range(1, min(1000, ceil(b/delta))+1):
        prev = min((i-1)*delta,b)
        new = min(i*delta,b)
        assert min(prev+1-t, prev+r-t, prev+delta, a/2, b+delta) >= new
    return a

if __name__ == "__main__":
    assert check(Q(1,2)) == Q(3,4)
    t = Q(2,3)
    for _ in range(12):
        t = check(t)
    print("perimeter exponent after 12 iterations", t)
