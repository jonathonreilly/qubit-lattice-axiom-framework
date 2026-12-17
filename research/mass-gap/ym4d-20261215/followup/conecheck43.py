"""Finite checks for CC43. No stochastic Wilson inputs."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, log


def point(z, k, n, m, sign):
    t = (z // 2 + k) % (m * n)
    return t, sign * (z - t) % n


def det(a, b):
    return a[0] * b[1] - a[1] * b[0]


for n, m, s in product((6, 8, 14), (1, 2, 3, 5), (-1, 1)):
    width = m * n
    seen = set()
    for z, k in product(range(n), range(width)):
        t, x = point(z, k, n, m, s)
        seen.add((t, x))
        advanced = ((t + 1) % width, (x + s) % n)
        shift = (n // 2) if z + 2 >= n else 0
        assert advanced == point((z + 2) % n, (k + shift) % width, n, m, s)
        if shift:
            assert advanced != point((z + 2) % n, k, n, m, s)
    assert len(seen) == n * width
    assert width // gcd(width, n // 2) == 2 * m
    tangent = (width, -s * width)
    diag = (n // 2, s * (n // 2))
    spatial = tuple(b - 2 * m * a for a, b in zip(diag, tangent))
    assert spatial == (0, -2 * s * width)
    assert abs(det(tangent, diag)) == abs(det(spatial, diag)) == n * width
    if m != 1:
        assert abs(det((0, 2 * n), diag)) != n * width
print('Both orientations and both level parities, seam order and skew area exact')


def chebyshev(k, x):
    p, q = Q(1), x
    for _ in range(k):
        p, q = q, 2 * x * q - p
    return p


# T_N(2R u/(2R-1)) is bounded by one on the half-offset mesh, by
# T_N(cos t)=cos(Nt). Its endpoint can escape despite spacing 1/(64N).
N = 512
R = 64 * N
endpoint = chebyshev(N, Q(2 * R, 2 * R - 1))
assert endpoint > 4
assert chebyshev(N, Q(1)) == 1
assert (Q(3, 4) ** N) * endpoint < 1
assert chebyshev(N, Q(0)) == 1
print('Half-offset mesh, missed endpoint and central weight exact')


def stencil(c):
    return 35*c[0] - 56*c[1] + 28*c[2] - 8*c[3] + c[4]


for p in (0, 2, 4, 6, 8):
    assert (stencil([j**p for j in range(5)]) == 0) == (p < 8)
for twice_period, q in product((129, 164, 247), (Q(1, 3), Q(9, 10), Q(999, 1000))):
    # q^2 is the one-lag attenuation. Permit a nonintegral period.
    c = [q**(2*j) + q**(twice_period-2*j) for j in range(17)]
    odd = [Q(1)] + [-v for v in c[1:5]]
    assert stencil(odd) > 35*odd[0]
    assert stencil(c) < 35*c[0]  # wrong parity
    d = [c[j] - c[2*j] for j in (1, 2, 4, 8)]
    assert all(0 < b <= 2*a for a, b in zip(d, d[1:]))
    assert sum(x*y for x, y in zip(d, (4096, -1344, 84, -1))) >= 1400*d[0]
print('Odd eighth difference, parity control and positive first difference exact')

# Exact integer Gaussian arithmetic. Pitch two on a side 24. Frequencies
# 3 and 15 alias. Both have zero ordinary mean and require the two real tests.
for p in (3, 15):
    phases = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    samples = [phases[((p//3)*i - j) % 4] for i, j, k in product(range(4), repeat=3)]
    assert all(sum(z) == 0 for z in zip(*samples))
    a = sum(x*x for x, y in samples)
    b = sum(x*y for x, y in samples)
    c = sum(y*y for x, y in samples)
    assert a + c == len(samples)
    assert 2*(a*a + 2*b*b + c*c) == len(samples)**2
    assert 2*(a*a + b*b) < len(samples)**2
print('Character multipliers including an alias and a lost-mean control exact')

# Synthetic spectrum. At n/2 take an observed level of weight 1/2 in
# the trace, and 2^(3j) hidden states each of heat weight 2^(-2j).
# At L=M=j^6, tau=1 the observed level has Lx=log(4) and unit overlap.
# These prices alone do not realize the Wilson bounds. The two columns
# evaluate the displayed factors without their unspecified constants.
print('j   CE43 factor   CC43 factor   Z_n')
for j in (16, 32, 64, 128):
    M = j**6
    half = Q(3, 2) + 2**j
    full = Q(5, 4) + Q(1, 2**j)
    assert full < 2 < half
    B = 1 + log(half**2 / full)
    energy = log(4)/M
    old = half**2 * (energy**2 + (1 + log(M))**3 / M**2)
    new = full * B**3 * (energy**2 + (B + log(M))**3 / M**2)
    print(f'{j:3d} {old:12.5g} {new:13.5g} {float(full):.8g}')
