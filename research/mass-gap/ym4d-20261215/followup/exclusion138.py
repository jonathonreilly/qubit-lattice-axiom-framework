"""Rational controls for EX138. No samples of Wilson fields or claims of asymptotics."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import prod


# Replicate the three unequal-step extensions on every endpoint shape.
# The value 576 is recovered from the actual dimensions, not imposed.
for side_factor, theta in ((6, Q(3, 8)), (32, Q(1, 4))):
    factors = []
    for n, M in ((256, 8), (258, 8), (512, 13)):
        t, base = 24*M, 24*n
        assert t % 8 == 0 and t <= base//32
        shapes = list(combinations_with_replacement((base, side_factor*base), 3))
        assert len(shapes) == 4
        for B in shapes:
            g = theta**24
            for y in B:
                factor = Q(y, n-t)
                factors.append(factor)
                g *= factor
            assert g < Q(1, 80)
            # e^g <= (1-g)^(-1), bounding the whole neutral excess.
            assert 8*g/(1-g) < Q(1, 4)
    print("Largest extension factor at endpoint ratio", side_factor, "is", max(factors))
    assert max(factors)**3 * theta**24 < Q(1, 80)
    # Three copies of the two-axis cost are necessary in the stated calculation.
    assert max(factors)**4 * theta**24 > Q(1, 80)
    # A missing charged weight on the crossed box leaves order-one slope cost.
    assert Q(8, 7)**(max(factors).numerator - 1) > 10
assert Q(3, 8)**2 < Q(1, 4)


# Algebra of the ordinary crossed comparison. Hold two spectators fixed,
# take a finite positive list with top e^k, and compare its moments.
for x in (Q(1), Q(101, 100), Q(11, 10)):
    levels = [x, Q(3, 4), Q(1, 3)]
    for n, y in ((8, 9), (8, 24), (24, 24)):
        raw_n = sum(l**n for l in levels)
        raw_y = sum(l**y for l in levels)
        assert raw_y <= raw_n * x**(y-n)
        if x == Q(11, 10) and y > n:
            assert raw_y > raw_n   # dropping the actual top is false


# Rectangular Fourier grid. Exclude exactly the spatially constant line.
# This checks the dependence on both transverse periods and on long time.
for a, b, u in ((4, 8, 16), (6, 4, 18), (8, 8, 40), (4, 6, 96)):
    axes = (a, b, u)
    lengths = [range(-l//2, l//2) for l in axes]
    xs = [max(Q(abs(k), l) for k, l in zip(ks, axes))
          for ks in product(*lengths) if ks[0] or ks[1]]
    volume = prod(axes)
    assert len(xs) == volume - u
    assert min(xs) == Q(1, max(a, b))
    C = (2+Q(max(a,b), a))*(2+Q(max(a,b), b))*(2+Q(max(a,b), u))
    for y in set(xs):
        assert Q(sum(x <= y for x in xs), volume) <= C*y**3
    assert sum(1/x**2 for x in xs)/volume <= 4+C
    assert Q(1, u) < min(xs)   # including the constant line breaks the floor
print("Rectangular transverse counting and crossed top check passed.")


# A scaled transfer with eight signs and an optional independent neutral bit.
# Compare direct trace against orthogonal character decomposition.
def transition_power(i, j, k, r, h):
    # Bare Perron value 13. Product reset on G x {0,1}.
    first = r**k * int(i//2 == j//2) + (1-r**k)/8
    second = h**k * int(i%2 == j%2) + (1-h**k)/2
    return 13**k * first * second


def flat_character(q, i):
    return (-1)**((q & (i//2)).bit_count())


for r, h in ((Q(999,1000), Q(0)), (Q(1), Q(1)), (Q(7,8), Q(3,5))):
    for k in (1, 4, 12):
        full = sum(transition_power(i, i, k, r, h) for i in range(16))
        neutral = sum(transition_power(i, i ^ (2*a), k, r, h)
                      for a in range(8) for i in range(16))/8
        assert full == 13**k * (1+7*r**k)*(1+h**k)
        assert neutral == 13**k * (1+h**k)
        for q in range(1, 8):
            f = [flat_character(q, i) for i in range(16)]
            assert sum(f) == 0 and set(x*x for x in f) == {1}
            propagated = sum(transition_power(0, j, k, r, h)*f[j] for j in range(16))
            assert propagated == 13**k*r**k
        if h == 0:
            assert neutral == 13**k and full > 7 * neutral
        if h == 1:
            assert neutral == 2 * 13**k
print("Perron divisor, charged products, constant squares and hidden neutral bit checked.")


# Probe powers at arbitrarily small rational slack. The diagonal side does not
# have to be the seed side. A side proportional to M fails the packet margin.
for eta in (Q(1, 10**6), Q(1, 1000), Q(1,2), Q(2)):
    d = min(Q(1, 200), eta/10)
    assert 0 < d < Q(1, 100)
    assert Q(4,3)-d > Q(31,25)
    assert (Q(3,2)+eta)*(Q(2,3)-d/2) > 1
    assert Q(3,2)*(Q(2,3)-d/2) < 1
print("Admissible positive powers checked. The endpoint exponent lacks the required slack.")
