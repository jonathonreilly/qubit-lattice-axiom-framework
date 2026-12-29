"""SP278 finite algebra checks. No random choices or Wilson simulation."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, prod


def check_products():
    data = [(-1, -1, 0, 1, 1, 1), (1, 1, 1, -1, -1, -1)]
    for a in data:
        n = len(a)
        p = [1]  # ascending powers of x
        for v in a:
            p = [b - v * c for b, c in zip([0] + p, p + [0])]
        for k in [2, 4]:
            distinct = Q(sum(prod(S) for S in combinations(a, k)), comb(n, k))
            # Product of roots of the monic derivative.
            d = p[:]
            for _ in range(n - k):
                d = [j * d[j] for j in range(1, len(d))]
            assert Q(d[0], d[-1]) == distinct
    # Balanced signs give a negative distinct average at order two.
    assert Q(sum(x*y for x, y in combinations(data[1], 2)), 15) == -Q(1, 5)
    # Sharing a single independent centering sign adds a false term.
    assert sum((a-c)*(b-c) for a,b,c in product((-1,1), repeat=3)) == 8
    assert sum((a-c)*(b-d) for a,b,c,d in product((-1,1), repeat=4)) == 0
    # Check both derivative root bounds by nonnegative Taylor coefficients
    # beyond the proposed endpoints, using only integer sign counts.
    n = 128
    for k, R in [(2, Q(1,2)), (8, Q(1)), (18, Q(3,2))]:
        for positives in (0, 2, 19, 64, 87, 127, 128):
            mean = Q(2 * positives, n) - 1
            for direction in (-1,1):
                r = direction * mean + R
                a = [1]
                for j in range(n):
                    y = r - direction * (1 if j < positives else -1)
                    a = [b + y * c for b,c in zip([0] + a, a + [0])]
                assert min(a[n-k:]) >= 0


def check_transfer():
    def times(A, B):
        return tuple(tuple(sum(x*y for x,y in zip(row,col))
                           for col in zip(*B)) for row in A)
    T = ((3,1), (1,3))
    A, B = ((-3,1),(-1,3)), ((3,1),(-1,-3))
    n = 12
    powers = [((1,0),(0,1))]
    for _ in range(n):
        powers.append(times(powers[-1], T))
    def trace(T):
        return T[0][0] + T[1][1]
    Z = trace(powers[n])
    assert Z == 4**n + 2**n
    def raw(t):
        return trace(times(times(times(A, powers[t-1]), B), powers[n-t-1]))
    for t in range(2,n-2):
        # Independent configuration sum for signed one-link marks.
        value = 0
        for bits in product(range(2), repeat=n):
            value += prod((A if i == 0 else B if i == t else T)
                          [bits[i]][bits[(i+1)%n]] for i in range(n))
        assert raw(t) == value
        diff = abs(raw(t+1)-raw(t))
        assert Q(diff,Z) <= Q(1,t) + Q(1,n-t-1)
    assert raw(2) != raw(3)
    assert abs(raw(2) - raw(3)) > Q(1,2) + Q(1,n-3)  # omission of Z


def check_projection():
    xs = [(1,2,1), (0,-2,3), (-1,2,-2)]
    ys = [(Q(3*x+4*y,5), z) for x,y,z in xs]
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))
    strict = False
    for degree in (2,4,6):
        full = sum(dot(x,y)**degree for x,y in product(xs,repeat=2))
        compressed = sum(dot(x,y)**degree for x,y in product(ys,repeat=2))
        signs = Q(sum((s*a*c+t*b*d)**degree
                      for (a,b),(c,d) in product(ys, repeat=2)
                      for s,t in product((-1,1),repeat=2)), 4)
        even = sum(comb(degree,k)*sum(a**k*b**(degree-k)
                                      for a,b in ys)**2
                   for k in range(0,degree+1,2))
        assert full >= compressed >= signs == even
        strict |= full > compressed > signs
    assert strict
    # A single cell, four independent fields versus a reused pair.
    for k in range(2,10,2):
        cross = sum(((a-b)*(c-d))**k
                    for a,b,c,d in product((-1,1),repeat=4))
        shared = sum(((a-b)**2)**k for a,b in product((-1,1),repeat=2))
        assert Q(cross,16) == Q(4**k,4)
        assert Q(shared,4) != Q(cross,16)


if __name__ == "__main__":
    check_products()
    check_transfer()
    check_projection()
    print("SP278 distinct products, ring normalization, independent tensor signs OK")
