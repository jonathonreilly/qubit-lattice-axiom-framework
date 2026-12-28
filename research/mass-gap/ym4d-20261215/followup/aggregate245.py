"""AC245 finite sanity checks, no sampled Wilson inputs."""
from fractions import Fraction as F

for m in (2, 4, 16, 128):
    # Raw ratios in [1/m,m]. Restrict and renormalize.
    a = [F(1,m*m), F(1)]
    b = [a[0]/m, a[1]*m]
    r = (a[0]/sum(a))/(b[0]/sum(b))
    assert m < r <= m*m
    A = [x/(2*sum(a)) for x in a]
    B = [x/(2*sum(b)) for x in b]
    assert sum(map(min,A,B)) >= F(1,2*m*m)
    assert (m+2*m)**2 == 9*m*m

assert F(1,144)-F(1,72) == -F(1,144)
assert F(18,36)-1 == -F(1,2)
print("AC245 restricted weights and exponents passed")
