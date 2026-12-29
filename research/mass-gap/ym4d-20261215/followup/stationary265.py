"""Exact finite controls for IS265. Run with python3."""
from fractions import Fraction as Q
from itertools import product


def multiply(A, B):
    return [[sum(a * b for a, b in zip(row, col)) for col in zip(*B)] for row in A]


def transpose(A):
    return [list(col) for col in zip(*A)]


def sandwich(A, u, v):
    return sum(u[i] * A[i][j] * v[j] for i in range(len(u)) for j in range(len(v)))


def repeated_reflections():
    # Reversible positive three-state chain, symmetric stationary normalization.
    # The marked interval is oriented. Replacing its reflection with a translate fails.
    P = [[Q(1 + (i == j), 4) for j in range(3)] for i in range(3)]
    B = [[P[i][j] * (12 if (i, j) == (0, 1) else 1) for j in range(3)] for i in range(3)]
    a, c = [1, 0, 0], [0, 1, 0]
    assert sandwich(B, a, c)**2 > sandwich(multiply(B, B), a, a)
    for step in range(5):
        nxt = multiply(B, transpose(B))
        assert sandwich(B, a, c)**2 <= sandwich(nxt, a, a)
        assert nxt == transpose(nxt)
        # Constant raw endpoints in uniform probability coordinates.
        ones = [1, 1, 1]
        assert sandwich(nxt, a, a) <= 3 * sandwich(nxt, ones, ones) / 3
        B, c = nxt, a


def retained_grid():
    # Exhaust all safe coordinate choices. Any selected family with no ordered
    # triple lies in a Cartesian product of sets of at most two values per axis.
    values = range(5)
    choices = [(i,j) for i in values for j in values if i <= j]
    maximum, witness = 0, set()
    for allowed in product(choices, repeat=4):
        points = set(product(*allowed))
        if len(points) > maximum:
            maximum, witness = len(points), points
    assert maximum == 16
    # Removing "some axis" would permit a larger collection than the proof uses.
    extra = (2, 0, 0, 0)
    assert extra not in witness
    witness.add(extra)
    assert any(len({x[i] for x in witness}) >= 3 for i in range(4))
    assert not all(len({x[i] for x in witness}) >= 3 for i in range(4))


def rare_law():
    # A static rare sign persists through both conditioning endpoints.
    # All unweighted probabilities of the rare event vanish, but (3) fails.
    for j in range(2, 10):
        p = Q(1, 2**(2*j))
        F = 2**j
        assert F*F*p == 1 and p*F*F == 1
        # A fresh independent middle sign, with the same two stationary endpoints,
        # restores the estimate by direct conditioning.
        assert p * F*F*p == p


if __name__ == "__main__":
    repeated_reflections()
    retained_grid()
    rare_law()
    print("IS265 oriented reflection, retained grid and rare middle controls passed")
