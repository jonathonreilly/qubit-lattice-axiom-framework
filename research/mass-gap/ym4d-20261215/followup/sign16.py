"""Exact cost checks for sign16, no numerical Wilson claims."""
from fractions import Fraction as F


def check(e):
    r, l = 1+e/2, F(7, 6)+e
    d = r-l
    g = -F(2, 3)
    frame = F(1, 2)+e/2
    h = -F(5, 3)-e/2
    real = -F(1, 3)
    assert max(2*r-2, F(1, 2), r-F(1, 2)) == frame
    assert r+h == g
    assert r/2-l <= g and frame-l <= g
    assert max(-F(1, 2), F(1, 2)-l, -F(3, 2), frame-l) <= real
    assert -2*l <= r+real-2*l
    for level in range(1, 5):
        prev = F(1-level, 6)
        goal = -F(level, 6)
        costs = [d+prev, r+h, r+20*d, prev+2*d, real+2*d,
                 r-2, frame-l, -l, r/2-l]
        assert max(costs) <= goal
        for j in range(1, 20):
            assert j*d+prev <= goal
            assert j*d+r/2-l <= goal
    assert 3+g-2*l == -2*e
    assert 3+real-2*l > 0  # auxiliary odd test alone fails outside a filling
    assert 1-l > g          # unrefined point bound
    assert r-l > g          # absolute filling remainder
    print("slack", e, "residual", r+h, "frame", frame-l,
          "outer derivative", 3+g-2*l)


for e in (F(0), F(1, 100), F(1, 317), F(1, 10000)):
    check(e)
