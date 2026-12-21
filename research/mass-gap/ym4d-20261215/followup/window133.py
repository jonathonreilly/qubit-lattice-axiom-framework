"""MW133 exponent and bad multiplicity controls. No Wilson simulation."""
from fractions import Fraction as Q
from math import ceil, log


def entry(b):
    return max(Q(1, 11), min(3, b*Q(9, 8)))


assert entry(Q(36, 17)) == Q(81, 34)
assert 2*entry(Q(36, 17))-3 == Q(30, 17)
assert 2*entry(Q(3, 2))-Q(1, 32)-3 == Q(11, 32)
assert Q(14, 5)*Q(17, 50) < 1 < Q(14, 5)*Q(3, 8)
assert entry(Q(8, 3)) == 3
for b in (0, Q(1, 4), Q(2, 3), Q(1), Q(3, 2)):
    r, k = entry(b), 0
    while r <= 3:
        r, k = 2*r-Q(1, 32), k+1
    assert 1 <= k <= 6
    print("power", b, "steps", k, "margin", min(r, 4)-3)
for m in (2**10, 2**20, 2**30):
    n = [m]
    for j in range(6):
        n.append(2*n[-1]+4*ceil(m*log(m)/4))
    side = 2*n[-1]
    # log(1 + ceil(exp(side^2))*exp(-n/m)) differs from side^2-n/m
    # by at most exp(-side^2)+exp(n/m-side^2). Use coarse exact bounds.
    low = [(side**2-t/m)/side**3 for t in n]
    high = [(side**2-t/m+2)/side**3 for t in n]
    assert high[0] <= m**(-1/11)
    assert all(low[j+1] > m**(1/32)*high[j]**2 + m**(-4)
               for j in range(6))
print("18 delayed comparisons fail on the gapped degeneracy control")
