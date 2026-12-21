#!/usr/bin/env python3
"""Finite controls for UF137. Python 3 standard library. No Wilson simulation."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import exp, log


def require(condition):
    if not condition:
        raise AssertionError("UF137 diagnostic failed")


def exponents():
    s = F(5, 36)
    x, y, length = F(8, 60), F(5, 60), F(47, 60)
    t = (x + y) / (2 * x)
    require(x + y + length == 1 and x >= y and length >= x + y)
    # Concave entropy at its least affordable ratio, then a plateau.
    for hx, hy in [(8, 5), (8, 8), (0, 0)]:
        require(t * hx / 2 <= F(hx + hy, 4))
    require(F(8, 2) > F(8 + 5, 4))  # paying the full periodic price fails
    a, b = F(12016, 10000), F(11649, 10000)
    require(a**36 > (2*x)**-5 and b**36 > (4*y)**-5)
    h = (1+s)/(1-s)
    bound = a/2 * (1 + (1-t)*x*h/length) + b/4 * (1 + 2*y*h/length)
    require(bound == F(2329651, 2331200) < 1)
    require((32*s - 3)/31 == F(13, 279))
    for p, target in [(F(1, 24), F(11, 72)), (F(1, 32), F(137, 288))]:
        r = [s]
        for _ in range(5):
            r.append(min(2*r[-1] - p, 4))
        require(r[-1] - 3 == target)
    require(target - (3-s)/7 == F(15, 224))
    require(target - (3-r[4])/3 == F(13, 216))
    print("induction upper", bound, "terminal exponents", F(11, 72), target)


def fourth_arrays(D):
    """D[i,u,(c,j)] as a list of rectangular matrices."""
    rows = range(len(D[0]))
    cols = range(len(D[0][0]))
    left = sum(sum(A[r][k]*A[s][k] for A in D for k in cols)**2
               for r, s in product(rows, repeat=2))
    right = sum(sum(A[k][r]*A[k][s] for A in D for k in rows)**2
                for r, s in product(cols, repeat=2))
    crossed = sum(A[u][k]*B[v][k]*A[v][l]*B[u][l]
                  for u, v in product(rows, repeat=2)
                  for k, l in product(cols, repeat=2)
                  for A, B in product(D, repeat=2))
    return left, right, crossed


def face_test():
    # A two-letter symmetric real face. At fixed long labels the
    # short-label matrix is a positive sum of two outer products.
    bits = range(2)
    source = ((1, 2), (3, 1))
    weight = (((1, 4), (4, 2)), ((5, 1), (1, 3)))

    def face(u, c, i, j):
        return sum(weight[r][u][c] * source[r][i] * source[r][j] for r in bits)

    D = [[[face(u, c, i, j) for c, j in product(bits, repeat=2)]
          for u in bits] for i in bits]
    a, b, cross = fourth_arrays(D)

    # Assemble the four-arc transfer independently. Its positive
    # form also follows by fixing the four long labels before summing.
    def step(left, right):
        result = 0
        for chain in product(bits, repeat=4):
            term = 1
            for k in range(4):
                term *= face(chain[k-1], chain[k], left[k], right[k])
            result += term
        return result

    paired = [(i, i, j, j) for i, j in product(bits, repeat=2)]
    shifted = [(i, j, j, i) for i, j in product(bits, repeat=2)]
    direct = sum(step(l, r) for l, r in product(paired, repeat=2))
    mixed = sum(step(l, r) for l, r in product(paired, shifted))
    opposite = sum(step(l, r) for l, r in product(shifted, repeat=2))

    # One rectangle of doubled width, without the four-cycle.
    folded = sum(sum(face(u, mid, i, j)*face(mid, c, h, k)
                     for mid in bits)**2
                 for u, c, i, j, h, k in product(bits, repeat=6))
    require(a == direct == opposite == folded)
    require(b == mixed and b*b < direct*opposite and abs(cross) <= b)
    # Fourth-order quadrature on the real unit circle. Both coordinate
    # axes and both diagonals occur with weight 1/4, up to overall sign.
    fourths = []
    for left, right in ((1, 0), (0, 1), (1, 1), (1, -1)):
        normsquare = left**2 + right**2
        M = [[left*u + right*v for u, v in zip(r, s)]
             for r, s in zip(*D)]
        fourths.append(F(fourth_arrays([M])[0], normsquare**2))
    require(2*sum(fourths)/4 == F(a+b+cross, 4))
    require(2*sum(fourths)/4 != F(a+b, 4))
    print("aligned, offset, crossing", a, b, cross)


def negative_controls():
    k = 5
    # One-column slices, with mutually orthogonal rows. No positive
    # cylinder comparison on this arbitrary array.
    disjoint = [[[int(i == j)] for j in range(k)] for i in range(k)]
    a, b, _ = fourth_arrays(disjoint)
    require(a == k and b == k*k and b > a)
    # Diagonal matrix units. Both pairings agree, but the fixed basis
    # sum of squared four-norms exceeds the averaged upper.
    units = [[[int(i == j == l) for l in range(k)] for j in range(k)]
             for i in range(k)]
    a, b, _ = fourth_arrays(units)
    require(a == b == k and k*k > 3*a)
    print("caught unrestricted matching and unrotated slicing")


def threshold_test():
    # Energies in units log(2). Multiplicities are counted separately.
    # m=16, q/M=1/2, and G(q) <= log(8) by the actual trace below.
    m = 16
    positive = [2, 2, 4, 6, 8, 24, 30]
    cap = 2*(3 + 2*4)
    require(1 + sum(F(1, 2)**(i//2) for i in positive) <= 8)
    keep = [i for i in positive if i <= cap]
    dropped = sum(F(1, 2)**i for i in positive if i > cap)
    require(0 < dropped <= F(1, m*m))
    one = sum(F(1, 2)**i for i in keep)
    for copies in (1, 3, 7):
        bins = Counter(map(sum, product(keep, repeat=copies)))
        count = 0
        best = F(0)
        for z in sorted(bins):
            count += bins[z]
            best = max(best, count*F(1, 2)**z)
        exact = sum(n*F(1, 2)**z for z, n in bins.items())
        require(exact == one**copies)
        require(best <= exact <= (1+copies*cap)*best)  # log(2)<1
        if copies > 1:
            shared = sum(F(1, 2)**(copies*z) for z in keep)
            require(shared != exact)
            require((1+one)**copies > exact)
    print("retained excitation heat", one, "tail", dropped)


def slow_signals():
    # Dimensionless masses for elementary control spectra only.
    for j in (8, 32, 128):
        lm = j*log(2)
        scale = 32 + 31*lm
        massive = scale
        massless = 3.141592653589793
        hidden = scale/lm**2
        threshold = F(137, 288)*lm
        require(massive > threshold and hidden < 4*lm)
        if j >= 32:
            require(max(massless, hidden) < threshold)
        p = exp(-lm)
        wait = log((1-p)/p)/(1-lm**-2)
        require(log(p) - (wait+1)/lm**2 > log(1-p) - (wait+1))
    print("massive, massless and rare-state controls exercised")


if __name__ == "__main__":
    exponents()
    face_test()
    negative_controls()
    threshold_test()
    slow_signals()
