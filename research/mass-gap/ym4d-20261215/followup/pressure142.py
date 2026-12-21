"""TH142. Finite checks of normalization and scale costs, no Wilson bound."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, log

for levels in ([Q(1), Q(1, 2)], [Q(1), Q(1), Q(1, 5)], [Q(1)]):
    for v in (4, 6, 8):
        top = Q(17, 41)
        z, z2 = [sum(y**k for y in levels) for k in (v, 2*v)]
        w, w2 = top**v*z, top**(2*v)*z2
        assert w*w/w2 == z*z/z2
        assert z <= w*w/w2 <= z*z
        assert (2*w)**2/(2*w2) == 2*(w*w/w2)

# Count plaquettes whose positive links could be reindexed by spatial tiling.
for s in (4, 5):
    v = 6
    sites = list(product(range(v), range(s), range(s), range(s)))
    cuts = sum(any(i and x[i] == s-1 for i in ij)
               for x in sites for ij in combinations(range(4), 2))
    assert cuts <= 9*len(sites)/s

# Display the disparate scales in logarithms. The asymptotic comparison
# uses log m = h, u = h^2, A>a, for any fixed exponents a and A.
for a, A in [(0.1, .2), (1, 2), (5, 6)]:
    for h in (1000., 10000.):
        u = h*h
        log_l_over_m = 10*h + 3*log(h)
        log_s_over_m = A*u
        log_d = 3*log_l_over_m
        log_n = 3*(log_s_over_m-log_l_over_m)
        log_volume = 3*log_s_over_m
        assert abs(log_n + log_d - log_volume) < 1e-5
        assert log_d < a*u
        assert 9*h+4*log(h)-A*u < -a*u
        assert log(2) - log_volume < -a*u
for n in (4, 16, 64):
    assert log(2)/n**3 < 1/n**2
print("ordinary pressure normalization, tiling, auxiliary side and static factor passed")
