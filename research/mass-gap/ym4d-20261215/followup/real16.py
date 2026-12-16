"""Exact budgets in C16.1–3, not tests of the Wilson law."""
from fractions import Fraction as Q

for e in (Q(0), Q(1,10000), Q(1,100)):
    l, r, g = Q(7,6)+e, 1+e/2, -Q(2,3)
    assert r/l < Q(9,10)
    assert 8*(1-Q(6,7)) >= Q(6,7)
    assert max(-r, r-2*l, 5*(r-l), r-2, Q(1,2)-l,
               -l, r/2-l) <= g
    assert 3-2*l+g == -2*e
    assert 3-3*l < -2*e
    # Raw residual + transport costs prevent a one-step argument.
    assert -l/2 > g
    # Dropping the partner kernel fails even with perimeter.
    assert r+r/2-l > g
    for j in range(1, 21):
        for i in range(1, j+1):
            before = 3 if i == 1 else 3-l+(i-2)*(r-l)+r
            assert before+(j-i)*(r-l) == 3+(j-1)*(r-l)
print("C16 budgets verified at three slack values")


from math import ceil

for e in (Q(1,100000), Q(1,1000), Q(1,100)):
    l, r, g = 1+e, 1+e/2, -1+e/2
    L = ceil(4/e)
    assert max(-r, r-2*l, L*(r-l), r-2, -l) <= g
    assert max(2-l, 1+r-l) <= 3+g
    assert 3-2*l+g == -3*e/2
    assert r/2-l > g  # pointwise perimeter alone fails
print("C16.4 averaged budgets verified")

