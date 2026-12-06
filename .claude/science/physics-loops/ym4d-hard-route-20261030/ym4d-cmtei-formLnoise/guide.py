"""Row 2270 GUIDE. Two evaluations of a mixed Wilson vertex, without sampling."""

from itertools import combinations, permutations, product
from math import cos, fsum, hypot, sin


DIM = 4
SIDE = 2
B = 64
BASE = (0, 0, 0, 1)
ZERO = (0.0, 0.0, 0.0)


def step(x, direction):
    return tuple(v + (k == direction) for k, v in enumerate(x))


def tree_link(edge):
    x, direction = edge
    return all(v == 0 for v in x[direction + 1 :])


def boundary(x, i, j):
    return (((x, i), 1), ((step(x, i), j), 1),
            ((step(x, j), i), -1), ((x, j), -1))


def plaquettes():
    for x in product(range(SIDE + 1), repeat=DIM):
        for i, j in combinations(range(DIM), 2):
            if x[i] < SIDE and x[j] < SIDE:
                yield boundary(x, i, j)


def source_profiles(faces):
    first, second, third = (e for e, _ in boundary(BASE, 0, 1)[:3])
    assert all(not tree_link(e) for e in (first, second, third))
    coarse = {third: 1 / B}
    for p in faces:
        d_third = dict(p).get(third, 0)
        for e, s in p:
            if d_third and not tree_link(e):
                coarse[e] = coarse.get(e, 0) - s * d_third / B**2
    return ({first: 1 / B}, {second: 1 / B}, coarse)


def det(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            + a[1] * (b[2] * c[0] - b[0] * c[2])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def cubic_contraction(faces, profiles, colors):
    units = [tuple(float(i == color) for i in range(3)) for color in colors]
    terms = []
    for p in faces:
        for edges in combinations(p, 3):
            for perm in permutations(range(3)):
                weight = -det(*(units[j] for j in perm))
                for (e, s), source in zip(edges, perm):
                    weight *= s * profiles[source].get(e, 0)
                terms.append(weight)
    return fsum(terms)


def multiply(a, b):
    w, x, y, z = a
    v, p, q, r = b
    return (w*v-x*p-y*q-z*r, w*p+x*v+y*r-z*q,
            w*q-x*r+y*v+z*p, w*r+x*q-y*p+z*v)


def group_action(faces, profiles, colors, signs, h):
    cost = []
    for p in faces:
        u = (1.0, 0.0, 0.0, 0.0)
        for e, orientation in p:
            v = list(ZERO)
            for field, color, sign in zip(profiles, colors, signs):
                v[color] += orientation * h * sign * field.get(e, 0)
            norm = hypot(*v)
            if norm:
                u = multiply(u, (cos(norm), *(sin(norm)*x/norm for x in v)))
        # For unit quaternions this equals 1 - Re(u), including at identity.
        cost.append(0.5 * ((u[0] - 1)**2 + sum(x*x for x in u[1:])))
    return fsum(cost)


def mixed_group_derivative(faces, profiles, colors, h):
    terms = []
    for signs in product((-1, 1), repeat=3):
        parity = signs[0] * signs[1] * signs[2]
        terms.append(-parity * group_action(faces, profiles, colors, signs, h))
    return fsum(terms) / (2*h)**3


if __name__ == "__main__":
    faces = tuple(plaquettes())
    profiles = source_profiles(faces)
    print("GUIDE only. g = beta^(-1/2); quaternion i*j = k.")
    print("colors                 Wick          Wilson h=.15          Wilson h=.075")
    for colors in ((0, 1, 2), (1, 0, 2), (0, 0, 0)):
        wick = cubic_contraction(faces, profiles, colors)
        direct = [mixed_group_derivative(faces, profiles, colors, h)
                  for h in (0.15, 0.075)]
        print(f"{colors!s:14} {wick: .12e} {direct[0]: .12e} {direct[1]: .12e}")
