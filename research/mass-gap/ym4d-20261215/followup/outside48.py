"""Exact finite checks of OU48. No sampling or Wilson asymptotics."""
from fractions import Fraction as Q
from math import comb, prod

# One coordinate with density proportional to (1-x^2)^5 on [-1,1].
# Direct integration of polynomial monomials, with at most two denominators.
def integral(power, denominator=0):
    if power % 2:
        return Q(0)
    degree = 5 - denominator
    return sum(Q((-1)**t * comb(degree, t), power + 2*t + 1)
               for t in range(degree + 1))  # common factor 2 omitted


def moment(power, denominator=0):
    return integral(power, denominator) / integral(0)


a, b = Q(2, 3), Q(-1, 4)     # D_i and D_j along this coordinate
# rho_c=x-10cx/(1-x^2), D_j rho_i=b-10ab(1+x^2)/(1-x^2)^2
for p in range(0, 10, 2):   # G=x^p
    m = moment
    first = p * ((a+b)*m(p) - 20*a*b*m(p, 1))
    second = a*b*p*(p-1)*m(max(0, p-2))
    contact = b*m(p) - 10*a*b*(m(p, 2)+m(p+2, 2))
    residuals = m(p+2)-10*(a+b)*m(p+2, 1)+100*a*b*m(p+2, 2)
    assert m(p+2) == a*m(p)+first+second+contact+residuals
    assert contact != 0
    # (11) with F=x^(p+1)
    square = m(2*p+2)-20*a*m(p+2, 1)+100*a*a*m(2, 2)
    curvature = 10*a*a*(m(0, 2)+m(2, 2))
    assert m(2*p+2) == square + 2*a*(p+1)*m(p) - curvature
    assert curvature != 0

# Positive reversible Walsh kernel on seven signs with three encoded signs.
rows = [0b1010101, 0b1100110, 0b1111000]
r = Q(3, 4)
words = list(range(128))
def kernel(d, t):
    return prod(1+r**t*(-1)**((d & a).bit_count()) for a in rows)


one = [kernel(x, 1) for x in words]
two = [kernel(x, 2) for x in words]
assert min(one) > 0 and sum(one) == 128
assert all(sum(one[z]*one[z^x] for z in words) == 128*two[x] for x in words)
heat = sum(v*v for v in two) / 128
assert heat == (1+r**4)**len(rows)
masks = [x for x in words if 0 < x.bit_count() <= 3]
assert all(sum((-1)**((x & c).bit_count())*two[x]**2 for x in words) == 0
           for c in masks)
assert sum((-1)**((x & rows[0]).bit_count())*two[x]**2 for x in words) > 0

# Two-level chain, E invisible in stationary L1 when the rare weight tends to 0.
for rare in [Q(1, 2), Q(1, 2**20)]:
    for eigen in [Q(1, 2), 1-Q(1, 2**30)]:
        t = 64
        trace = sum(eigen**t+(1-eigen**t)*u for u in [rare, 1-rare])
        assert trace == 1+eigen**t
        assert (trace < 1+Q(1, 10**10)) == (eigen == Q(1, 2))
print("OU48 two derivatives and contact: five exact moments")
print("Opposite law: heat", heat, "invisible nonempty masks", len(masks))
print("Two-level heat independent of both stationary weights")
