"""ZF315 algebra and rate checks, not a Wilson zero exclusion."""
from fractions import Fraction as F
for j in range(1, 40):
    x = F(1, 3)**(4*j)
    p = (1+x*x)/(1+x)**2
    assert 1-p == 2*x/(1+x)**2
    assert p <= 1/(1+x)
for m in (10,100,1000,10000):
    t = F(m-1,m+1)
    u = F(2*m-1,2*m+1)
    q = t/u
    assert 3 < m*(1-q**4) < 5
    v = F(m*m-1,m*m+1)
    assert m*(1-v**4) < 8*F(1,m)
    assert v > q
print("ZF315 transposition, critical width, collapsing sign passed")
