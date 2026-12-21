"""Exact finite controls for AX145. No Wilson or large-volume evaluation."""

from collections import Counter
from fractions import Fraction
from itertools import product


def colored_count(m, n):
    """Count legal sign cycles with an explicit transverse copy, by enumeration."""
    tally = 0
    for signs in product((-1, 1), repeat=n):
        for colors in product(range(1, m + 1), repeat=n):
            ok = all(c == 1 or signs[i] == signs[i - 1]
                     for i, c in enumerate(colors))
            if ok:
                # The next transverse section must copy the entire assignment.
                tally += sum(other == colors for other in
                             product(range(1, m + 1), repeat=n))
    return tally


def sign_pair(m, n, steps):
    """Two transfer eigenvalues. Common unnormalized trace in denominator."""
    p, q = m + 1, m - 1
    i = steps % n
    return Fraction(q**i * p**(n-i) + p**i * q**(n-i), p**n + q**n)


for m, s in [(2, 4), (3, 4), (2, 6)]:
    count = colored_count(m, s)
    assert count == (m + 1)**s + (m - 1)**s
    for length in range(2, s + 1):
        raw = count**3 * colored_count(m, length)
        relative = Fraction(raw * (m + 1)**(s-length), count**4)
        assert 1 <= relative <= 2
        spin_sum = 0
        for signs in product((-1, 1), repeat=s):
            weight = m**sum(signs[j] == signs[j - 1] for j in range(s))
            spin_sum += weight * signs[0] * signs[length % s]
        assert Fraction(spin_sum, count) == sign_pair(m, s, length)


def forward_terms(dim):
    for steps in product(range(3), repeat=2 * dim):
        shifts = tuple(steps[2*j] - steps[2*j+1] for j in range(dim))
        coeff = (-2)**steps.count(1)
        yield shifts, sum(steps), coeff


for dim in (1, 2, 3):
    terms = list(forward_terms(dim))
    assert [(t, c) for x, t, c in terms if x == (2,) * dim] == [(2*dim, 1)]
    assert sum(c for _, _, c in terms) == 0


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def transpose(a):
    return tuple(zip(*a))


def trace(a):
    return a[0][0] + a[1][1]


# A 1+1 dimensional copy of the seam calculation, with one spatial stencil.
# Enumerate every sign assignment on the two disjoint spatial patches.
m, L, a, h = 2, 32, 1, 1
s = m * L
width = m * (a + 4*h + 1)
gap = s//2 - 2*width
assert gap > 0
identity = ((1, 0), (0, 1))
spin = ((1, 0), (0, -1))
M = ((m, 1), (1, m))
powers = [identity]
for _ in range(s):
    powers.append(mul(powers[-1], M))
Z = trace(powers[s])
marks = []
for (dx,), dt, c in forward_terms(1):
    t = m * (a + h*dt)
    kernel = mul(mul(powers[t], spin), powers[width - t])
    marks.append((dx, c, kernel))


def kernel(patch):
    return tuple(tuple(sum(patch[dx + 2] * c * mat[i][j]
                           for dx, c, mat in marks)
                       for j in range(2)) for i in range(2))


patches = {u: kernel(u) for u in product((-1, 1), repeat=5)}
sites = sorted((m * (center + dx)) % s for center in (0, L//2)
               for dx in range(-2, 3))
assert len(set(sites)) == 10
sums = Counter()
min_weight = None
for x, kx in patches.items():
    for y, ky in patches.items():
        # Raw transfers are valid here since the total width is always s.
        cross = mul(transpose(kx), ky)
        first = trace(mul(powers[s - 2*width], cross))
        q = mul(powers[gap], cross)
        qt = mul(powers[gap], transpose(cross))
        rectangle = trace(mul(q, qt))
        assert rectangle * Z >= first**2
        target = x[4] * y[4]
        sums['coefficient'] += target * first
        sums['with_constant'] += target * (first + 7 * Z)
        signs = dict(zip(((m * (center + dx)) % s for center in (0, L//2)
                          for dx in range(-2, 3)), x + y))
        weight = 1
        for i, u in enumerate(sites):
            v = sites[i-1]
            weight *= powers[(u-v) % s][int(signs[v] > 0)][int(signs[u] > 0)]
        sums['weight'] += weight
        sums['J'] += rectangle * weight
        min_weight = weight if min_weight is None else min(min_weight, weight)

assert sums['weight'] == Z
coefficient = Fraction(sums['coefficient'], 2**10 * Z)
assert sums['coefficient'] == sums['with_constant']
assert coefficient == sign_pair(m, s, 2*m*(a+2*h))
assert Fraction(sums['J'], Z**2) >= Fraction(2**10 * min_weight, Z) * coefficient**2 > 0

# A negative diagonal reflected square for the scalar sign product alone.
coords = [(3, 0), (5, -2), (7, -4)]
for m, L in [(2, 24), (5, 32), (11, 40)]:
    s = m * L
    G = tuple(tuple(sign_pair(m, s, m*(t+v)) * sign_pair(m, s, m*(x+u))
                    for u, v in coords) for t, x in coords)
    coeff = (1, -2, 1)
    assert sum(c*d*G[i][j] for i, c in enumerate(coeff)
               for j, d in enumerate(coeff)) < 0

print("AX145 exact controls passed")
