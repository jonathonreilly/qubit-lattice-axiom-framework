"""Exact scalar certificate and finite controls for GR314. Standard library only."""

from fractions import Fraction as Q
from math import comb


def bernstein(poly, left, right):
    """Bernstein coefficients after t = left + (right-left) x."""
    n = len(poly) - 1
    power = [
        (right-left)**j * sum(poly[i] * comb(i, j) * left**(i-j)
                              for i in range(j, n+1))
        for j in range(n+1)
    ]
    return [sum(power[j]*Q(comb(k, j), comb(n, j)) for j in range(k+1))
            for k in range(n+1)]


def value(poly, t):
    return sum(a*t**i for i, a in enumerate(poly))


A, target = Q(261, 100), Q(7, 20)
line = [Q(0)] * 33
line[1] = A
for i in range(1, 17):
    line[2*i] = (-1)**i * comb(16, i)
for k in range(4):
    assert min(bernstein(line, Q(k, 4), Q(k+1, 4))) >= 0
x = Q(7, 25)
assert (1-x*x)**16 < 1-Q(26, 10)*x  # smaller slope fails
assert (1-x*x)**16 < target < Q(15, 16)**16

assert 1-(A*Q(37, 36)+1)**2/(8*A) > target
z0 = 1/(1+A)
rate = Q(19, 18)
assert 4*A*z0 < A*rate+1
assert 1-(A*rate+1)*z0 + 2*A*z0**2 == Q(93931, 260642) > target
assert 1-(A*rate+1)*Q(7, 20)+2*A*Q(7, 20)**2 < target  # (4) alone


def certificate(reciprocal):
    """Clear D^2 in (5), generated directly from the crossing equation."""
    D = [-A, 1+A, Q(1)]
    p = [Q(0)]*5
    for i, a in enumerate(D):
        for j, b in enumerate(D):
            p[i+j] += (1-target)*a*b
        p[i+1] -= A*reciprocal*a
    p[2] += 2*A-1
    p[4] -= 1
    return [200000*v for v in p]


p = certificate(rate)
assert p == [885573, -1011636, -129537, 387600, -70000]
assert A < Q(5, 3)**2
minima = [min(bernstein(p, Q(i, 3), Q(i+1, 3))) for i in (3, 4)]
assert min(minima) > 0
assert minima == [Q(2402, 27), Q(320597, 81)]
assert value(certificate(Q(18, 17)), Q(13, 10)) < 0  # stronger rate breaks (5)
excess = A/(1-target)-1
assert excess == Q(196, 65)
assert excess*Q(18, 19)**59 < Q(1, 8) < excess*Q(18, 19)**58
assert 79*Q(9, 8)**2 < 100
print("positive quartic minima", *(str(x) for x in minima))
print("heat bound below 1/8 at q=60, preceding bound exceeds 1/8")

# Finite sign law with a rare state. Work from stationary transition entries.
def rejection(p, r):
    stationary = [1-p, p]
    transfer = [[(1-r)*v + r*(i == j) for j, v in enumerate(stationary)]
                for i in range(2)]
    weights = [transfer[i][i] for i in range(2)]
    cross_squared = transfer[0][1]*transfer[1][0]/(weights[0]*weights[1])
    cross_mass = 2*weights[0]*weights[1]/sum(weights)**2
    return (cross_mass*(1-cross_squared)**16,
            (cross_mass*(1-cross_squared))**16)


rare = Q(1, 10**15)
retained, redraw = rejection(rare, 1-rare)
assert retained > Q(49, 100) > target > redraw
assert rejection(Q(1, 2), Q(1, 100))[0] < target

# Two-block comparison from AH313. Check both weights on each square.
nu = [Q(1, 4)] + [Q(3, 16)]*4
eta = Q(1, 100)
c = [[eta+(1-eta)*(1 if i == j else Q(1, 9) if i*j else 0)
      for j in range(5)] for i in range(5)]
z = (1-eta)/4
for row in c:
    assert sum(x*w for x, w in zip(row, nu)) == z+eta
for sign in ([0], [1, 2, 3, 4]):
    mass = sum(nu[i] for i in sign)
    r = sum(nu[i]*nu[j]*c[i][j] for i in sign for j in sign)/mass
    positive = sum(nu[i]*nu[j]*max(0, A*c[i][j]-1)
                   for i in sign for j in sign)
    assert z <= r <= mass
    assert z*z/(r*mass) <= 1  # square of pointwise weight
    assert positive >= z*z*(A-mass/r)
    if A*z > mass:
        assert positive**2 >= z*z*(mass/r)*(A*z-mass)**2

# Unit diagonal and positivity of entries alone do not give the Gram bound.
# f is 1 on both leaves, zero at the centre, rescaled to raw norm one.
star = [[1, 1, 1], [1, 1, Q(1, 10)], [1, Q(1, 10), 1]]
mean = [sum(row[1:])/Q(3) for row in star]
assert mean[0]**2 > sum(mean[1:])/3  # normalizations cancel
print("rare sign, reset, both weights and failed non-Gram control verified")
