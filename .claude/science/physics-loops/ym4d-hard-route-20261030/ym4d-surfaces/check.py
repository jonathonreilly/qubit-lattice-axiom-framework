"""Exact arithmetic for FINISH row 2157. Run with Python 3."""

from fractions import Fraction as Q
from itertools import product
from math import prod


def epsilon(a, b):
    return b - a


def signed_pairings(slots):
    a, b, c, d = slots
    return (epsilon(a, b) * epsilon(c, d),
            -epsilon(a, c) * epsilon(b, d),
            epsilon(a, d) * epsilon(b, c))


def small_surfaces():
    slots = [signed_pairings(bits) for bits in product(range(2), repeat=4)]
    gram = [[sum(row[i] * row[j] for row in slots) for j in range(3)]
            for i in range(3)]
    assert gram == [[4, -2, -2], [-2, 4, -2], [-2, -2, 4]]
    assert all(sum(gram[i][k] * gram[k][j] for k in range(3)) == 6 * gram[i][j]
               for i in range(3) for j in range(3))
    entries = [Q(gram[0][i] * gram[i][j] * gram[j][0], 36 * 64)
               for i in range(3) for j in range(3)]
    moment = sum(entries)
    assert moment == Q(1, 16)
    assert sum(map(abs, entries)) == Q(11, 144)
    assert sum(entries[1:]) == Q(5, 144)
    assert moment - Q(1, 4) ** 2 == 0
    print("Shared link: signed 1/16, absolute 11/144,"
          " signed connected maps alone 5/144, covariance coefficient 0.")

    # Glue the two oppositely oriented uses of each cube edge. Every face
    # starts with its own four corner indices, even at the same lattice site.
    faces = []
    for axis in range(3):
        other = [i for i in range(3) if i != axis]
        for side in (0, 1):
            vertices = []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                point = [0, 0, 0]
                point[axis], point[other[0]], point[other[1]] = side, a, b
                vertices.append(tuple(point))
            if (axis + side) % 2 == 0:
                vertices.reverse()
            faces.append(vertices)
    uses = {}
    classes = [{i} for i in range(24)]
    for face, vertices in enumerate(faces):
        for j, start in enumerate(vertices):
            end = vertices[(j + 1) % 4]
            left, right = 4 * face + j, 4 * face + (j + 1) % 4
            if (end, start) in uses:
                old_left, old_right = uses.pop((end, start))
                for u, v in ((left, old_right), (right, old_left)):
                    group_u = next(g for g in classes if u in g)
                    group_v = next(g for g in classes if v in g)
                    if group_u is not group_v:
                        group_u.update(group_v)
                        classes.remove(group_v)
            else:
                assert (start, end) not in uses
                uses[(start, end)] = (left, right)
    assert not uses and len(classes) == 8
    cube = Q(2 ** len(classes), 2 ** (24 // 2))
    assert cube == Q(1, 16) and cube * 2**6 == 4
    assert cube / 2**6 == Q(1, 1024)
    print("Cube: six characters 1/16, activity 4 r_1^6, marked monomial 1/1024.")


def normalization():
    def moment(j):
        return prod(Q(2 * i - 1, 2 * i + 2) for i in range(1, j + 1))

    second = moment(1)
    fourth = moment(2)
    assert (second, fourth, moment(5)) == (Q(1, 4), Q(1, 8), Q(21, 512))
    cubic = fourth / 6 - second**2 / 2
    assert cubic == -Q(1, 96)
    print("Haar M2, M4, M10: 1/4, 1/8, 21/512."
          " Plaquette degrees 0 through 4: 0, 1/4, 0, -1/96, 0.")


def uniform_prices():
    beta, radius = Q(71, 100), Q(1, 10000)
    x, s, v = Q(9, 50), Q(3, 400), Q(7, 500)
    mass, mu = Q(1, 2000), Q(25, 26)
    c = s + mass
    high, low = beta + radius, beta - radius
    y, t, w = high / 4, high**2 / 4, low**2
    assert t < Q(19, 150) and w > Q(5039, 10000)
    top = 1 + (t / 3) / (1 - t / 8)
    bottom = (1 - radius**2 / 2) * (1 + w / 8 + w**2 / 192)
    assert top < Q(1043, 1000) and bottom > Q(4257, 4000)
    assert y < x and y * top / bottom < Q(87, 500)
    expense = 2*c + s + v - c*mu/2
    assert expense == Q(7, 208) < Q(1, 29) - Q(1, 2*29**2)
    assert Q(87, 500) * Q(30, 29) == x
    uncut_lower = beta/4 * Q(25, 24) * Q(881, 938) * Q(83, 80)
    assert uncut_lower - x == Q(24841, 144076800)
    prefactor = Q(73, 10000) / radius**2
    assert prefactor == 730000
    print("Source radius 1/10000; face price < 87/500;"
          " forest exponent 7/208; uncut excess > 24841/144076800.")
    print(f"beta {beta}, C {prefactor}, m {mass}.")


if __name__ == "__main__":
    normalization()
    small_surfaces()
    uniform_prices()
