"""LS29 finite checks. Exact rational arithmetic and binary geometry."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def mul(a, b):
    r, i, j, k = a
    s, x, y, z = b
    return (r*s-i*x-j*y-k*z, r*x+i*s+j*z-k*y,
            r*y-i*z+j*s+k*x, r*z+i*y-j*x+k*s)


def inv(a):
    r, i, j, k = a
    return (r, -i, -j, -k)


def dot(a, b):
    return sum(r*s for r, s in zip(a, b))


def seam():
    one = (Q(1), Q(0), Q(0), Q(0))
    half = tuple(Q(x, 2) for x in (1, 1, -1, 1))
    third = tuple(Q(x, 3) for x in (1, 2, 2, 0))
    points = [one, half, third, mul(third, half)]
    observed = 0
    for a, b, u, c, d, v in product(points[:3], repeat=6):
        # g_i=(a,b), g_j=(c,d). Compare the readout with the full loop.
        h, k = mul(inv(a), c), mul(inv(b), d)
        trace = mul(mul(mul(u, k), inv(v)), inv(h))[0]
        x = mul(mul(a, u), inv(b))
        y = mul(mul(c, v), inv(d))
        assert dot(x, y) == trace
        for sign in (-1, 1):
            # Gaussian mgf exponent divided by beta.
            power = sum((p+sign*q)**2 for p, q in zip(x, y))/2-2
            assert power == sign*trace-1
            observed += 1
    # l_a(Y,R) tabulated as integer numerator over sqrt(denominator).
    for fug, scale, nums in [(Q(0), 2, [2, 0]), (Q(3, 5), 5, [3, 1]),
                             (Q(1), 1, [1, 1])]:
        for y, z in product(range(2), repeat=2):
            val = Q(sum(nums[y ^ r]*nums[z ^ r] for r in range(2)), 2*scale)
            assert val == fug**(y ^ z)
    for a, b, c in product(range(2), repeat=3):
        assert (a ^ b) ^ (b ^ c) ^ (a ^ c) == 0
        assert (a ^ b ^ 1) ^ (b ^ c ^ 1) ^ (a ^ c ^ 1) == 1
    assert mul(third, half) != mul(half, third)
    print("quaternion sign readings, cube endpoints and offset control:", observed)


def fold(n):
    # Odd n has a site cut at 0. Even n has two bond seams.
    def image(v):
        x, y, z = v
        q = min(x, n-1-x) if n % 2 else min(x, n-2-x)
        return (q, y, z)

    def plus(v, i):
        w = list(v)
        w[i] = (w[i]+1) % n
        return tuple(w)

    def flux(e):
        v, w = tuple(e)
        return sum((1 << i) for i in (1, 2) if abs(v[i]-w[i]) == n-1)

    def push(v, w):
        return frozenset((image(v), image(w)))

    def check(circuit, claim):
        boundary, parity = set(), 0
        for a, b in zip(circuit, circuit[1:]):
            e = push(a, b)
            if len(e) == 2:
                boundary ^= e
                parity ^= flux(e)
        assert not boundary and parity == claim

    counts = Counter()
    vertices = list(product(range(n), repeat=3))
    for v in vertices:
        for i in range(3):
            counts[push(v, plus(v, i))] += 1
        for i, j in combinations(range(3), 2):
            a, b = plus(v, i), plus(v, j)
            check([v, a, plus(a, j), b, v], 0)
    assert max(counts.values()) == 2
    assert sum(k for e, k in counts.items() if len(e) == 1) == (n % 2)*n*n
    # Fixed seam in-plane edges, two orientations per seam.
    assert sum(len(e) == 2 and k == 1 for e, k in counts.items()) == (2-n%2)*2*n*n
    for i in range(3):
        path = [(0, 0, 0)]
        for _ in range(n):
            path.append(plus(path[-1], i))
        check(path, (1 << i) if i else 0)
    return len(vertices)*3


def fluxes():
    # Six bits, non-product probabilities on the eight incident fluxes,
    # one common tangential label within each cut record.
    planes = set(combinations(range(4), 2))
    cleared = set()
    for x in (1, 2, 3):
        sections = [set(combinations(sorted((x, y, z)), 2))
                    for y, z in combinations(set(range(4))-{x}, 2)]
        assert set.union(*sections) == planes
        cleared |= {p for p in planes if x in p}
    assert cleared == planes
    weights = [2, 1, 7, 6, 2, 4, 1, 9]
    counts = Counter()
    for a, b, c in product(range(8), repeat=3):
        u = a ^ b
        assert u == (a ^ c) ^ (b ^ c)
        counts[u] += weights[a]*weights[b]*weights[c]
    assert sum(counts.values()) == sum(weights)**3
    assert counts[0] == sum(w*w for w in weights)*sum(weights)
    assert all(counts[0] >= k for k in counts.values())
    assert prod([2]*len(cleared)) == 64
    print("covered planes, possible classes and conditional triples:",
          len(cleared), 2**len(cleared), 8**3)


if __name__ == "__main__":
    seam()
    print("folded plaquette cycles by period:", {n: fold(n) for n in range(4, 10)})
    fluxes()
