"""Exact exponent accounting for passing16, before logs."""
from fractions import Fraction as F
from math import floor


def check(e):
    l, r, g = F(8,7)+e, 1+e/2, -F(5,7)
    d = r-l
    k = floor(4/e)+1 if e else 20
    assert F(48,49)*(F(7,6)+F(49,48)*e) == l
    assert F(49,48)*e <= F(1,100)
    assert F(48,49)*(F(7,4)+F(49,96)*e) == r-g
    extra = [4+2*g-l-2*r,4+g-2*l-r,4+g-3*l,4+20*d-l-r,
             2-l-r,4-l-4*r,2-2*l]
    assert extra == [-F(4,7)-2*e,-5*e/2,-F(1,7)-3*e,4+20*d-l-r,
                     -F(1,7)-3*e/2,-F(8,7)-3*e,-F(2,7)-2*e]
    first_raw = 3-l+g-r
    assert first_raw > 0
    other = [d, 1+r-2*l, 3+19*d-l,3+g-2*l,2-2*l+e/2,3-3*l]
    assert max(extra) == -5*e/2 and max(other) == -2*e
    if e:
        assert 2-k*e/2 < 0
    print("slack", e, "raw first", first_raw, "filled", max(extra),
          "other stops except outer cutoff", max(other))


for slack in (F(9,1000), F(1,317), F(1,10000), F(0)):
    check(slack)
