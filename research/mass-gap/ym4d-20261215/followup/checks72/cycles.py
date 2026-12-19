"""Finite controls of HC72. Run with assertions enabled in this folder."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import sys

from wall import budget


q = F(107, 100)
r = F(11, 10)
b = F(21, 50)
unit = b*b/10000


def shift(point, axis, step):
    return tuple(x + step*(i == axis) for i, x in enumerate(point))


def faces(edge):
    x, i = edge
    for j in range(4):
        if j != i:
            for sign in (-1, 1):
                y = shift(x, j, min(0, sign))
                yield (edge, (shift(x, j, sign), i), (y, j), (shift(y, i, 1), j))


def family(edge):
    x, i = edge
    u = sum((a % 2) << j for j, a in enumerate(x))
    s = "0023312112133200"
    return 0 if i == int(s[u]) else 1 if i == int(s[u ^ 3]) else 2


def midpoint(edge, k):
    x, i = edge
    return 2*x[k]+(i == k)


def influence():
    maxima = []
    rows = Counter()
    for x in product((0, 1), repeat=4):
        for i in range(4):
            e = x, i
            if family(e) < 2:
                assert family((shift(x, i, 1), i)) == family(e)
                continue
            cost = Counter()
            for square in faces(e):
                assert sorted(map(family, square)) == [0, 1, 2, 2]
                a, = (u for u in square if family(u) == 1)
                for other in faces(a):
                    pair = [z for z in other if family(z) == 2]
                    assert len(pair) == 2
                    for z in pair:
                        if z != e:
                            cost[z] += 2970 if e in pair else 644
            assert sum(cost.values()) == 6*2970+60*644
            for axis in range(4):
                delta = Counter()
                for z, value in cost.items():
                    delta[midpoint(z, axis)-midpoint(e, axis)] += value
                assert sum(k*v for k, v in delta.items()) == 0
                rows[tuple(sorted(delta.items()))] += 1
                for sign in (-1, 1):
                    maxima.append(unit * sum(v*q**(sign*k) for k, v in delta.items()))
    assert sum(rows.values()) == 128 and len(rows) == 5
    assert max(maxima) < F(9999, 10000)
    # Dropping the signs would destroy this exponential supersolution.
    absolute = max(unit*sum(v*q**abs(k) for k, v in row) for row in rows)
    assert absolute > 1
    print("signed rows", sum(rows.values()), "max %.10f unsigned %.10f" %
          (float(max(maxima)), float(absolute)))


def constants():
    pi_hi, pi_lo = F(22, 7), F(314, 100)
    lip = 72*pi_hi*(b+b*b/4)
    first = 4*q**12*lip
    second = 2*q**4*lip*6*pi_hi*b
    assert first < 10000 and second < 3000
    assert 2*q**4*72*pi_lo*(b+b*b/4)*6*pi_lo*b > 2000
    n = 4096
    scale = F(961, 1000)
    tail = 2*r/(q*q-r)
    assert r/(q*q) < scale
    value = 10000*n*n*scale**(n//2)*(n+1+tail)
    assert value < F(1, 2) and scale*F(n+2, n)**3 < 1
    assert (r/q**2)**(n//2) < scale**(n//2)
    print("score and cycle constants below %.4f %.4f" %
          (float(first), float(second)), "2000 rejected")
    print("cycle row upper rounded scale %.5e" % float(value))


def seam():
    # D is distance to the deleted seam on the short circle, including wraps.
    for p in (64, 78):
        points = range(-p//2+1, p//2)
        for i, j in product(points, repeat=2):
            distance = min(abs(i-j), p-abs(i-j))
            assert abs((p//2-abs(i))-(p//2-abs(j))) <= distance
        assert max(abs(i-j) for i, j in product(points, repeat=2)) > p//2
    # An exact binary model on a ring. Its transfer and partition sum are
    # evaluated by direct multiplication and by summing gauge-equivalent signs.
    weights = (5, 3)

    def mult(A, B):
        return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)]
                for i in range(2)]

    for n in (4, 6, 8):
        for flip in (0, 1):
            predicted = (weights[0]+weights[1])**n+(-1)**flip*(weights[0]-weights[1])**n
            for j in range(n):
                marks = [flip*(i == j) for i in range(n)]
                A = [[1, 0], [0, 1]]
                for sign in marks:
                    A = mult(A, [[weights[u ^ v ^ sign] for v in range(2)]
                                 for u in range(2)])
                direct = sum(prod(weights[row[i] ^ row[(i+1) % n] ^ marks[i]]
                                  for i in range(n)) for row in product(range(2), repeat=n))
                assert direct == predicted == A[0][0]+A[1][1]
    print("seam distance and every binary marker position passed")


if __name__ == "__main__":
    budget()
    influence()
    constants()
    seam()
    print("finite cycle controls passed")
    print("peak bytes", budget(), file=sys.stderr)
