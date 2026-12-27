"""Exact controls for common rotations and the Fourier argument of CN219."""
from fractions import Fraction as Q
from itertools import permutations, product


def parity(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def rotations():
    # The orientation-preserving signed permutations have the Haar second
    # moment by the row and column symmetries used in the proof.
    for p in permutations(range(3)):
        for a, b, c in product((1, -1), repeat=3):
            if a*b*c == parity(p):
                yield tuple(int(j == k)*s for k, s in zip(p, (a, b, c))
                            for j in range(3))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def check():
    group = list(rotations())
    assert len(group) == 24
    for u in [(2, -1, 3), (0, 1, 0)]:
        v = (3, 1, 2)
        for i, j in product(range(3), repeat=2):
            a = [dot(r[3*i:3*i+3], u) for r in group]
            b = [dot(r[3*j:3*j+3], v) for r in group]
            assert sum(a) == sum(b) == 0
            assert Q(dot(a, b), len(group)) == (i == j)*Q(dot(u, v), 3)
            if i == j:
                assert dot(a, b) and sum(a)*sum(b) == 0
    print("Shared-rotation covariance exact, independent replacements fail")

    # Phase for a diagonal test matrix in quaternion coordinates.
    for d in product(range(-2, 3), repeat=3):
        b = tuple([sum(d)]+[2*x-sum(d) for x in d])
        assert sum(b) == 0 and dot(b, b) == 4*dot(d, d)
        assert (max(b)-min(b))**2 >= dot(d, d)
        m = tuple(int(i == j)*d[i] for i, j in product(range(3), repeat=2))
        assert Q(sum(dot(m, r)**2 for r in group), 24) == Q(dot(d, d), 3)
    print("Quaternion phase spread and variance checked on 125 diagonal tests")

    # Same component of a uniform vector on S^2, normalized variance one.
    # Convolution of moments over independent equal columns.
    second = fourth = 0
    for n in range(1, 101):
        fourth += Q(9, 5)+6*second
        second += 1
        assert fourth/n**2 == 3-Q(6, 5*n)
    print("Fourth moment after variance scaling is 3 - 6/(5 n)")


if __name__ == "__main__":
    check()
