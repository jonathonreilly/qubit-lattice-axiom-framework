"""Finite self-tests for MA55. No Wilson samples or extrapolation."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import isqrt


def mixed_sum(n):
    # A nonperiodic support with jumps at the high edges.
    field = [[(7*i - 3*j + 2*i*j) % 17 - 8 for j in range(n)] for i in range(n)]
    def f(i, j):
        return (i*i + j*j + i*j + 3) if i < n and j < n else 0
    direct = sum(f(i,j)*field[i][j] for i,j in product(range(n), repeat=2))
    abel = spoiled = 0
    for i,j in product(range(n),repeat=2):
        rectangle = sum(sum(row[:j+1]) for row in field[:i+1])
        delta = f(i,j)-f(i+1,j)-f(i,j+1)+f(i+1,j+1)
        abel += delta*rectangle
        spoiled += rectangle  # mixed difference without the boundary jumps
    assert direct == abel != spoiled
    print("planar sum, Abel, lost edges:",direct,abel,spoiled)


def bridge(n, d):
    # Uniform sign and starting group element. At most 2n jumps,
    # so the initial and final group elements determine the reduced word.
    raw = defaultdict(lambda: [0, 0])
    for path in product(range(d+1), repeat=2*n):
        endpoint, bit, weight = [], 1, 1
        for i, letter in enumerate(path):
            if not letter:
                weight *= d
            else:
                if endpoint and endpoint[-1] == letter:
                    endpoint.pop()
                else:
                    endpoint.append(letter)
                if i < n and letter == 1:
                    bit *= -1
        row = raw[tuple(endpoint)]
        row[0] += weight
        row[1] += weight*bit
    scale = (2*d)**(2*n)
    assert sum(z for z,_ in raw.values()) == scale
    both = sum(Q(y*y,z) for z,y in raw.values())/scale
    single = Q(d-1,d)**(2*n)
    assert single < both <= 1
    print("single, double predictor squares:",single,both)


def controls():
    # The fair sign increment has correlation 1/2. The gapless law
    # has uniform transfer density on [0,1], so C(2w)=1/(2w+1).
    def ratio(p,w):
        c = lambda k: p + (1-p)*Q(1,4**k)
        return c(w+1)/c(w)
    rare = Q(1,4**500)
    assert ratio(0,700) == Q(1,4)
    assert ratio(rare,0) < Q(26,100)
    assert ratio(rare,700) > Q(999,1000)
    assert Q(1401,1403) > Q(998,1000)
    # A fair flip on heavy walls. Jensen bound on jump count mismatch.
    m, r = 10**6, 10
    d = m**3
    error = Q(2*m*r, d) + Q(isqrt(m*r)+1,m)
    assert error < Q(4,1000)
    print("gapped, rare static, gapless at wait 700:",
          ratio(0,700),format(float(ratio(rare,700)),'.6f'),Q(1401,1403))
    print("two walls, error upper without refresh:",format(float(error),'.6g'))
    # Failure can escape to moving indices despite every fixed entry vanishing.
    for k in range(2, 33):
        a = [Q(1,k) for _ in range(k)]
        assert sum(a) == 1 and max(a) == Q(1,k)


if __name__ == "__main__":
    mixed_sum(9)
    bridge(3,4)
    controls()
