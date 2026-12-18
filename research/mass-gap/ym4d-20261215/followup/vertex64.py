"""Exact finite controls for VE64. No sampling or continuum inference."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product


def alternating(a, b):
    return sum(a[i]*b[i+5] - a[i+5]*b[i] for i in range(5)) % 3


def star():
    # Neighbors e_0,...,e_7. Compute the same map by signed coordinates.
    counts = Counter(tuple((-x) % 3 for x in a[5:]) + a[:3]
                     for a in product(range(3), repeat=10))
    assert len(counts) == 3**8 and set(counts.values()) == {9}
    bad = Counter()
    for k, n in counts.items():
        bad[k[:7] + (k[0],)] += n
    assert len(bad) == 3**7 and set(bad.values()) == {27}
    print("F3 rank 8 and duplicate neighbor, label counts and multiplicities",
          (len(counts), 9), (len(bad), 27))


def crossing():
    # u(1)=i, u(2)=-i in the complex subgroup. Use powers of i.
    labels = [tuple(x if i == 0 else y if i == 5 else 0 for i in range(10))
              for x, y in [(1, 0), (0, 1), (1, 1)]]
    def w(a, b):
        return (0, 1, -1)[alternating(labels[a], labels[b])]

    def gate(a, b, correction):
        v = [w(a, s) + w(s, b) for s in range(3)]
        # exp(beta)=2 and exp(delta)=3/2 for the corrected test
        return [[Q(2)**((1, 0, -1, 0)[(s-t) % 4]) *
                 (correction if i == j else 1) for j, t in enumerate(v)]
                for i, s in enumerate(v)]

    def det(m):
        if len(m) == 1:
            return m[0][0]
        return sum((-1)**i * x * det([r[:i]+r[i+1:] for r in m[1:]])
                   for i, x in enumerate(m[0]))

    def mul(a, b):
        return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
                for row in a]

    def inv(m):
        # Adjugate, with transpose of cofactors.
        return [[(-1)**(i+j)*det([r[:i]+r[i+1:] for r in m[:j]+m[j+1:]])
                 / det(m) for j in range(3)] for i in range(3)]

    def tensor(a, b):
        return [[x*y for x in row for y in other] for row in a for other in b]

    k = {(a, b): gate(a, b, Q(3, 2)) for a, b in product(range(3), repeat=2)}
    assert det(gate(0, 0, 1)) == 0
    for m in k.values():
        assert all(det([r[:n] for r in m[:n]]) > 0 for n in (1, 2, 3))
    # Change a shared spin 0 -> 1 between two fixed spins. Both gates
    # change. A third gate, with its own controls, must cancel.
    left = tensor(k[0, 1], k[1, 2])
    right = tensor(k[0, 0], k[0, 2])
    moved = mul(left, tensor(inv(k[0, 0]), inv(k[0, 2])))
    unit = [[Q(i == j) for j in range(3)] for i in range(3)]
    for outer in (k[0, 1], k[2, 2]):
        assert mul(tensor(moved, unit), tensor(right, outer)) == tensor(left, outer)
    wrong = tensor(mul(k[0, 1], inv(k[0, 0])), unit)
    assert mul(wrong, right) != left
    print("Uncorrected determinant", det(gate(0, 0, 1)),
          "corrected determinants", sorted(set(str(det(m)) for m in k.values())))
    print("Two controls and two spectator choices passed, one-gate move failed as required")


def incidence():
    # Enumerate on a small periodic cube. Height zero has a shifted
    # opposite seam, so test local incidence only.
    sites = list(product(range(4), repeat=4))
    def step(x, i):
        return tuple((v + (k == i)) % 4 for k, v in enumerate(x))

    axes = list(combinations(range(4), 2))
    for i, j in axes:
        lo, hi = Counter(), Counter()
        def h(y):
            return (y[i] - y[j]) % 4
        for x in sites:
            for a, b in axes:
                face = [x, step(x, a), step(step(x, a), b), step(x, b)]
                if {h(y) for y in face} == {3, 0, 1}:
                    assert (a, b) == (i, j) and h(x) == 0
                    assert face[1][i] == face[3][j] and face[1][j] == face[3][i]
                    hi[face[1]] += 1
                    lo[face[3]] += 1
        for counts, level in [(lo, 3), (hi, 1)]:
            assert counts == Counter(y for y in sites if h(y) == level)
    print("All six swap incidences, 64 matched outer spins per side per cut")


if __name__ == "__main__":
    star()
    crossing()
    incidence()
