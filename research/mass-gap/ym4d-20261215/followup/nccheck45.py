"""Exact exponent and scale checks for NS45, with adverse controls."""
from fractions import Fraction as Q


def prices(d, e, a, mp, old):
    b = Q(5, 6) - e
    p = Q(13, 12) - d
    n = p - b
    l = Q(11, 12) if old else 1
    j = l - b
    small = Q(37, 36) - d - b if old else 1 - b
    out = [2*a-Q(1, 5), 3*small+b/2-1+2*a, 5*small-1+2*a,
           2*(p-l)+n+e+b/2-1+a, 4*n-1+a, 3*n-1+2*a,
           2*n+b/2+e-1+2*a]
    if not mp:
        out.append(3*n+3*b/2-2+a)
    if old:
        out.append(2*n+j+b/2+e-1+a)
    else:
        out.extend([3*n+j-1+a, 2*n+b/2+e-1+a])
    return out


# Affine endpoint checks. A positive epsilon follows by strict slack in a.
for d in [Q(0), Q(1, 100)]:
    for old, mp, cap in [(True, False, Q(9, 8)), (False, False, 3),
                         (False, True, 4)]:
        e = d/4 if old else Q(0)
        assert max(prices(d, e, cap*d, mp, old)) == 0
        if d:
            assert max(prices(d, e, (cap-Q(1, 8))*d, mp, old)) < 0
            assert max(prices(d, e, (cap+Q(1, 8))*d, mp, old)) > 0
    if d:
        assert max(prices(d, d/4, 2*d, False, True)) > 0
print("exponent caps 9/8, 3, 4 times delta. Single old scale fails at 2 delta")

for depth in range(1, 12):
    j = 2**depth
    n = 4*j
    strip = straight = Q(0)
    for k in range(depth):
        h = 2**k
        count = (n//h)**4
        strip += count*h*n*Q(h**4, n**2)
        straight += count*h*Q(h**2, n**2)
    assert strip == n**3*(j-1)
    assert straight == 2*n**2*(1-Q(1, j))
    # Charging the straightening on crude second norms, at the largest scale.
    assert n**2*j > n**2
print("dyadic sums exact through depth 11. Crude second norms lose a scale factor")
