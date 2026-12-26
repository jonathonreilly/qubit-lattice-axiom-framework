"""Twist seam and small-displacement holonomy tests. Floating-point GUIDE only."""

from itertools import combinations, product
from math import cos, sin
import numpy as np

ONE = np.array([1.0, 0, 0, 0])
GENERATORS = np.eye(4)[1:]
PLANES = tuple(combinations(range(4), 2))


def mul(q, r):
    a, u = q[0], q[1:]
    b, v = r[0], r[1:]
    return np.r_[a * b - u @ v, a * v + b * u + np.cross(u, v)]


def conj(q):
    return np.r_[q[0], -q[1:]]


def word(a, b, c, d):
    return mul(mul(a, b), conj(mul(d, c)))


def signs(mask):
    return {p: -1 if p[0] == 0 and (mask >> (p[1] - 1)) & 1 else 1 for p in PLANES}


def solution(mask):
    if mask == 0:
        return np.tile(ONE, (4, 1))
    return np.stack([GENERATORS[0]] + [
        GENERATORS[1] if (mask >> j) & 1 else ONE for j in range(3)
    ])


def constraints(h, z):
    return np.concatenate([
        word(h[i], h[j], h[i], h[j]) - z[i, j] * ONE for i, j in PLANES
    ])


def normal_singular_values(h, z, delta=1e-5):
    columns = []
    for i, axis in product(range(4), GENERATORS):
        plus, minus = h.copy(), h.copy()
        plus[i] = mul(cos(delta) * ONE + sin(delta) * axis, h[i])
        minus[i] = mul(cos(delta) * ONE - sin(delta) * axis, h[i])
        columns.append((constraints(plus, z) - constraints(minus, z)) / (2 * delta))
    return np.linalg.svd(np.stack(columns, axis=1), compute_uv=False)


def torus_action(h, z, sides=(2, 3, 2, 3)):
    def link(x, i):
        return h[i] if x[i] + 1 == sides[i] else ONE

    def after(x, i):
        y = list(x)
        y[i] = (y[i] + 1) % sides[i]
        return y

    result = 0.0
    for x in product(*(range(n) for n in sides)):
        for i, j in PLANES:
            sign = z[i, j] if x[i] + 1 == sides[i] and x[j] + 1 == sides[j] else 1
            face = word(link(x, i), link(after(x, i), j), link(after(x, j), i), link(x, j))
            result += 1 - sign * face[0]
    return result


def shear_seams(n=3, period=3):
    # Q8 coordinates A^a B^b (-1)^s with A^2 = B^2 = -1 and BA = -AB.
    def times(q, r):
        a, b, s = q
        c, d, t = r
        return a ^ c, b ^ d, s ^ t ^ (a & c) ^ (b & d) ^ (b & c)

    def inverse(q):
        a, b, s = q
        return a, b, s ^ a ^ b ^ (a & b)

    identity = (0, 0, 0)
    tested = wrong = bad_departure = 0
    for shift in product(range(n), repeat=3):
        for mask in range(8):
            bits = [(mask >> j) & 1 for j in range(3)]

            def link(x, i):
                time, *space = x
                if i:
                    hit = space[i - 1] == n - 1 and bits[i - 1]
                    return (0, 1, 0) if hit else identity
                if time < period - 1:
                    return identity
                result = identity
                for pos, offset, active in zip(space, shift, bits):
                    if pos + offset >= n and active:
                        result = times(result, (0, 1, 0))
                return times(result, (1, 0, 0)) if mask else result

            def advance(x, i):
                y = list(x)
                if i:
                    y[i] = (y[i] + 1) % n
                else:
                    y[0] = (y[0] + 1) % period
                    if y[0] == 0:
                        y[1:] = [(v + s) % n for v, s in zip(x[1:], shift)]
                return y

            for x in product(range(period), range(n), range(n), range(n)):
                for i, j in PLANES:
                    plaquette = times(times(link(x, i), link(advance(x, i), j)),
                                      inverse(times(link(x, j), link(advance(x, j), i))))
                    seam = i == 0 and x[0] == period - 1 and bool(bits[j - 1])
                    arrival = seam and (x[j] + shift[j - 1]) % n == n - 1
                    departure = seam and x[j] == n - 1
                    wrong += plaquette != (0, 0, int(arrival))
                    bad_departure += plaquette != (0, 0, int(departure))
                    tested += 1
    print(f"shear plaquettes={tested} arrival_mismatches={wrong} "
          f"departure_mismatches={bad_departure}")


if __name__ == "__main__":
    print("mask action normal_rank least_nonzero largest_null")
    for mask in range(8):
        h, z = solution(mask), signs(mask)
        sv = normal_singular_values(h, z)
        above = sv[sv > 1e-7]
        below = sv[sv <= 1e-7]
        print(f"{mask:03b} {torus_action(h, z):.2e} {len(above)} "
              f"{min(above, default=0):.5g} {max(below, default=0):.2e}")
    shear_seams()
