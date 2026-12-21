"""Exact finite algebra controls for NF138 and FX138, not Wilson estimates."""
from fractions import Fraction as Q
from itertools import product, permutations

G = range(8)


def sign(a, q):
    return (-1) ** ((a & q).bit_count())


def matrix_product(a, b):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def hs2(a):
    return sum(x*x for r in a for x in r)


def trace4(a):
    b = matrix_product(a, a)
    return trace(matrix_product(b, b))


# Non-symmetric marked half-slab on eight signs and a two-value record.
# Compute the raw trace first. Compare with the character blocks independently.
states = list(product(G, range(2)))
tables = [
    [[[1 + ((3*d + 7*i + 11*j) % 13) for j in range(2)]
      for i in range(2)] for d in G],
    [[[1 + 1000*(d == 0 and i == j == 0) for j in range(2)]
      for i in range(2)] for d in G],
]
needs_eight = False
for t in tables:
    raw = [[t[a ^ b][i][j] for b, j in states] for a, i in states]
    blocks = [[[sum(sign(d, q)*t[d][i][j] for d in G) for j in range(2)]
               for i in range(2)] for q in G]
    assert trace4(raw) == sum(map(trace4, blocks))
    assert all(hs2(b) <= hs2(blocks[0]) for b in blocks)
    projected_square = sum(Q(sum(raw[i ^ (2*d)][j] for d in G), 8)**2
                           for i in range(16) for j in range(16))
    assert projected_square == hs2(blocks[0])
    assert trace4(raw) <= 8*projected_square**2
    needs_eight |= trace4(raw) > 7*projected_square**2
assert needs_eight
for N, L, B in [(8, 12, 48), (12, 16, 96)]:
    spatial = (B//N)**3
    assert Q(spatial*(2*B//L), 2*B**4) == Q(1, L*N**3)
    assert Q(spatial, B**4) == Q(1, B*N**3)
    assert (2*B//N)**3*(2*B//L) == 16*B**4//(L*N**3)
print("Flat character decomposition, marked Hilbert-Schmidt square and tiling factors agree.")
print("Dropping the finite factor eight even to seven fails.")


def twists(z):
    return [sum(sign(a, q)*z[q] for q in G) for a in G]


def ordered(w):
    return all(w[a] >= w[a | i] for a in G for i in (1, 2, 4))


def permute(q, perm):
    return sum(((q >> i) & 1) << j for i, j in enumerate(perm))


# All possible rounded characters, without assuming additivity of the set.
allowed = set()
cubic = set()
for pattern in product((0, 1), repeat=7):
    z = (1,) + pattern
    w = twists(z)
    if min(w) < 0 or not ordered(w):
        continue
    assert twists(w) == [8*x for x in z]
    retained = tuple(q for q in G if z[q])
    allowed.add(retained)
    if all(z[q] == z[permute(q, p)] for q in G for p in permutations(range(3))):
        cubic.add(retained)
assert allowed == {tuple(q for q in G if (q | mask) == mask) for mask in G}
assert cubic == {(0,), tuple(G)}
wrong = [Q(1)] + [Q(0)]*6 + [Q(1, 2)]
assert min(twists(wrong)) > 0 and not ordered(twists(wrong))
assert all(sum(wrong[q]*(1-wrong[q]) for q in G if not (q & i)) == 0
           for i in (1, 2, 4))
print("Of 128 rounded patterns,", len(allowed), "survive the order and", len(cubic), "are cubic.")
print("An intermediate 111 charge passes all even-bit deficits and violates the twist order.")

# Rational, nonbinary deficits. The two crossed raw powers both have weight 1/4.
for h in (Q(1, 10), Q(1, 1000)):
    xs = [1, 1-h*h, 1-h*h, 1-2*h*h, h*h, 2*h*h]
    u1, u2 = [sum(x**k for x in xs)/4 for k in (1, 2)]
    deficit = sum(x*(1-x) for x in xs)
    assert deficit == 4*(u1-u2) and deficit > u1-u2
    assert sum(min(x, 1-x) for x in xs) <= 2*deficit
    for retained in G:
        # Product distribution on twists, with asymmetric, small errors.
        weights = [Q(1)]
        for i in (1, 2, 4):
            r = 1-h*h if retained & i else h*h
            weights += [r*x for x in weights]
        w = twists(weights)
        assert ordered(w) and min(w) > 0
        for q in G:
            for i in (1, 2, 4):
                if q & i:
                    assert weights[q] <= weights[i]
            assert abs(weights[q] - int((q | retained) == retained)) <= 3*h*h

# Direct Perron-normalized path calculation on eight flat states.
# The raw positive symmetric transfer has row sum 11, not one.
def power(a, k):
    r = [[int(i == j) for j in range(len(a))] for i in range(len(a))]
    for _ in range(k):
        r = matrix_product(r, a)
    return r


for r in (Q(1, 1000), Q(999, 1000), Q(3, 4)):
    T = [[11*(r*(i == j)+(1-r)/8) for j in G] for i in G]
    N = 8
    total = trace(power(T, N))
    assert total == 11**N*(1+7*r**N)
    assert sum(sum(power(T, N)[i][j] for j in G) for i in G)/8 == 11**N
    w = N//2
    short, long = power(T, w), power(T, N-w)
    periodic = sum(short[i][i]*long[i][i] for i in G)/total
    stationary = sum(short[i][i] for i in G)/(8*11**w)
    assert periodic == (1+7*r**w)*(1+7*r**(N-w))/(8*(1+7*r**N))
    assert stationary == (1+7*r**w)/8
    if r == Q(3, 4):
        assert periodic - stationary > Q(1, 10)
    else:
        assert abs(periodic - stationary) < Q(1, 100)
print("Raw denominator, projected trace and slab return checked on both alternatives.")
print("An intermediate spectrum with neutral excess zero defeats one-axis matching.")

# Log 8 > 2*128/127 via the first two terms of 6 atanh(1/3).
assert 6*(Q(1, 3)+Q(1, 81))*127 > 2*128
e = Q(2, 4**8)
for j in range(8):
    assert e == Q(1, 16**3 * 8**(2**j))
    for n, M in ((256, 8), (258, 8), (516, 16)):
        N, t = (2**j)*n, (2**j)*8*M
        assert t <= N//4 and 128*(N//4) >= 127*Q(N, 4)
    e = 16**3*e*e

# Positive-time contraction, static and invisible factors, arbitrary prior waits.
for m in (4, 8, 16, 32):
    gapped, slow = 1-Q(1, m), 1-Q(1, m*m)
    assert gapped**m < Q(1, 2) < slow**m
    for r in (gapped, slow, Q(1)):
        for wait in (0, m, 9*m*m):
            assert r**(2*wait+2*m)/r**(2*wait) == r**(2*m)
    wait = 9*m*m
    tiny = Q(1, 2**m)
    def ret(t):
        return gapped**t + tiny*slow**t
    assert ret(2*wait+2*m)/ret(2*wait) > Q(1, 2)
    assert gapped**(2*m) < Q(1, 2)
    assert 1+gapped**m > 1 and (1+gapped**m)*2 != 1+gapped**m
print("GR137 recurrence, floor loss, gapped, collapsing, static and prior-wait controls agree.")
