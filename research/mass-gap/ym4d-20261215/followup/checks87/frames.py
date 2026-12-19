"""Exact quaternion insertion and joint driver moment checks for round 87."""

import itertools
import math
import os
import resource
import sys
from collections import defaultdict
from fractions import Fraction as F
from functools import reduce

if os.getpriority(os.PRIO_PROCESS, 0) <= 0 or not __debug__:
    raise SystemExit("use positive nice and keep assertions enabled")


def watch():
    high = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    size = high if sys.platform == "darwin" else high * 1024
    if size >= 1_500_000_000:
        raise MemoryError("diagnostic budget exceeded")
    return size


def mul(p, q):
    a, b, c, d = p
    x, y, z, w = q
    return (a*x - b*y - c*z - d*w, b*x + a*y - d*z + c*w,
            c*x + d*y + a*z - b*w, d*x - c*y + b*z + a*w)


def inv(p):
    a, b, c, d = p
    return a, -b, -c, -d


def vector(p):
    return (0, *p[1:])


def rot(p, q):
    return mul(mul(p, q), inv(p))


def scale(p, s):
    return tuple(s * a for a in p)


def prod(parts):
    return reduce(mul, parts, (1, 0, 0, 0))


units = ((0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1))


def frames():
    links = [tuple(F(x, 5) for x in word) for word in
             ((3, 4, 0, 0), (0, 0, 4, 3), (4, 0, 0, -3), (3, 0, 4, 0))]
    for p in links:
        assert mul(p, inv(p)) == (1, 0, 0, 0)
    count = bad = flat = 0
    for path in itertools.permutations(links):
        for pure in (False, True):
            edges = (path if not pure else
                     tuple(mul(inv(path[i]), path[j])
                           for i, j in ((0, 1), (1, 2), (3, 2), (0, 3))))
            word = [edges[0], edges[1], inv(edges[2]), inv(edges[3])]
            loop = prod(word)
            for pos, direction in itertools.product(range(4), units):
                # Differentiate the product first, including inverse links.
                tangent = mul(direction, edges[pos])
                changed = word.copy()
                changed[pos] = tangent if pos < 2 else inv(tangent)
                derivative = prod(changed)
                sign = 1 if pos < 2 else -1
                prefix = prod(word[:pos + (pos >= 2)])
                if pure:
                    assert loop == (1, 0, 0, 0)
                    assert vector(derivative) == scale(rot(prefix, direction), sign)
                    flat += 1
                else:
                    # An independent cyclic evaluation at the link tail.
                    tail = rot(inv(prefix), vector(loop))
                    val = sign * mul(direction, tail)[0]
                    assert val == derivative[0]
                    bad += int(val != -val)
                    count += 1
            watch()
    assert bad > 100
    print("Exact face score checks", count, "global sign failures", bad)
    print("Exact noncommuting flat-frame curl checks", flat)


def different(poly, axis):
    # Coordinates 0:4 are the quaternion and 4:7 are sqrt(2) W.
    # Extend the tangent field to R^4 and add the driving translation.
    out = defaultdict(int)
    for powers, coeff in poly.items():
        for i, degree in enumerate(powers):
            if degree == 0:
                continue
            reduced = list(powers)
            reduced[i] -= 1
            if i == axis + 4:
                out[tuple(reduced)] += coeff * degree
            elif i < 4:
                for j in range(4):
                    basis = tuple(int(k == j) for k in range(4))
                    factor = mul(units[axis], basis)[i]
                    if factor:
                        raised = reduced.copy()
                        raised[j] += 1
                        out[tuple(raised)] += coeff * degree * factor
    return {k: v for k, v in out.items() if v}


def generator(poly):
    total = defaultdict(int)
    for axis in range(3):
        for k, v in different(different(poly, axis), axis).items():
            total[k] += v
    return {k: v for k, v in total.items() if v}


def driver():
    residual = defaultdict(int)
    for i in range(1, 4):
        for j, k, c in ((i, i, 1), (i + 3, i + 3, 1), (i, i + 3, -2)):
            powers = [0] * 7
            powers[j] += 1
            powers[k] += 1
            residual[tuple(powers)] += c
    # At the identity and W=0 compare with the sphere heat computation
    # 3(1-exp(-8t))/4 + 6t - 12t exp(-3t) coefficient by coefficient.
    for order in range(13):
        derivative = sum(v for k, v in residual.items() if sum(k[1:]) == 0)
        expected = (0 if order == 0 else
                    -F(3, 4)*(-8)**order + 6*int(order == 1)
                    - 12*order*(-3)**(order - 1))
        assert derivative == expected
        if order == 2:
            assert derivative == 12 * math.factorial(order)
        residual = generator(residual)
        watch()
    print("Joint driver moment coefficients exact through order 12, leading 12 t^2")


if __name__ == "__main__":
    frames()
    driver()
    print("Peak bytes", watch(), file=sys.stderr)
