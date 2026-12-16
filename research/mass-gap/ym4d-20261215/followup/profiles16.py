"""Power checks before logarithms for profiles16."""
from fractions import Fraction as F
from math import ceil


def check(l, e):
    r, h, g = l+e/2, l+e, -l/2
    d = r-h
    n = ceil(10/e)
    radius = l/2+e/2
    assert max(-radius, radius-h, radius-2, F(1,2)-h, l-2) <= g
    assert max(l+g-r, l+n*d, l+g+r-2*h) <= g
    assert l-1 <= F(1,2)
    undiff = [2+g-r, 2+n*d, 2+g+r-2*h, 2+r-3*h, d, 1-h, r-1-h]
    diff = [3+g-2*r, 3+g-h-r, 3+g-2*h, 3-3*h, 3-h+(n-1)*d,
            d, 2-2*h, r-2*h]
    assert max(diff) == -e/2
    if l == F(4,3):
        assert max(undiff) == -e/2
    else:
        assert max(undiff) > 0
    print(l, e, "unrestricted", max(undiff), "zero mean", max(diff))


for power in F(4,3), F(6,5):
    for slack in F(1,100), F(1,503), F(1,10000):
        check(power, slack)
