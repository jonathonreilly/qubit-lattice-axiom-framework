"""Finite controls for TL, BT, MF and PX114i. Use the same lock as check.py."""
import itertools as it
import math
from collections import Counter
from fractions import Fraction as Q

from check import memory, np, step


def tile(b):
    """Build all faces from cells. Do not choose the tree used in the proof."""
    weights = Counter()
    for x in it.product(range(b), repeat=4):
        for i, j in it.combinations(range(4), 2):
            k, l = sorted(set(range(4)) - {i, j})
            for y in (x, step(x, k), step(x, l), step(step(x, k), l)):
                weights[(y, i, j)] += 1
    assert set(weights.values()) == {1, 2, 4}
    assert sum(weights.values()) == 24 * b**4
    edges, rows = {}, []
    for (x, i, j), count in weights.items():
        row = {}
        for y, k, sign in ((x, i, 1), (step(x, i), j, 1),
                           (step(x, j), i, -1), (x, j, -1)):
            if all(t != 0 and t != b for l, t in enumerate(y) if l != k):
                row[edges.setdefault((y, k), len(edges))] = sign
        if row:
            assert count == 4
        rows.append(row)
    mat = np.zeros((len(rows), len(edges)))
    for i, row in enumerate(rows):
        for j, a in row.items():
            mat[i, j] = a
    # Integrate on the orthogonal complement of the gradient kernel instead.
    left, sigma, _ = np.linalg.svd(mat, full_matrices=False)
    rank = int((sigma > 1e-9).sum())
    assert rank == 4 * b * (b - 1)**3 - (b - 1)**4
    assert len(edges) - rank == (b - 1)**4
    # Arbitrary fixed forcing. Test the temperature quotient by eigenvalues
    # and by completion in a least-squares solve, for one real color.
    vec = np.cos(np.arange(len(rows)) / 13.)
    pin = vec - mat @ np.linalg.lstsq(mat, vec, rcond=None)[0]
    energy = np.dot(pin, pin) / 2

    def partition(u):
        return ((np.log(2 * math.pi / (u * sigma[:rank]**2))).sum() / 2
                - u * (np.dot(vec, vec) - np.linalg.norm(left[:, :rank].T @ vec)**2) / 2)

    assert abs(partition(2) - partition(4) - rank * math.log(2) / 2 - 2 * energy) < 1e-9
    print("b", b, "faces by incidence", sorted(Counter(weights.values()).items()),
          "one-color rank", rank, "temperature quotient ok")
    memory()


def edge_tilt():
    """Normalized 4-ball, f=1-|x|^2. Break the interior-tilt recipe."""
    # In u=|x|^2 the law is 2u du. At t=1, K=c/6, K'=2c/3.
    # Above this mean the rate grows linearly. Concentrate the additional
    # action in a shrinking core while retaining a bounded step profile.
    c = 4.5
    target = 5.
    expected = target - c / 6
    last = float("inf")
    for count in (16, 128, 1024, 8192):
        grid = np.arange(count + 1) / count
        mass = np.diff(grid**2)
        feature = 1 - (2. / 3.) * np.diff(grid**3) / mass
        rate = c / (1 - feature)
        base = np.dot(mass * feature, rate - c)
        assert base < 2 * c / 3 < target
        rate[0] += (target - base) / (mass[0] * feature[0])
        assert abs(np.dot(mass * feature, rate - c) - target) < 1e-9
        cost = np.dot(mass, rate - c - c * np.log(rate / c))
        assert expected < cost < last
        last = cost
        print("edge tilt", count, "cost", f"{cost:.7f}", "dual", expected)
    assert last - expected < .001


def middle_record():
    """Condition a nonhomogeneous finite chain from both ends in rationals."""
    def kernel(s, i, j):
        return Q(1 + ((s * i + 3 * j + 2 * i * j + s * s) % 11), 17)
    states = range(3)
    table = Counter()
    for path in it.product(states, repeat=6):
        a, _, x, y, _, u = path
        table[a, x, y, u] += math.prod(kernel(i, path[i], path[i+1]) for i in range(5))
    total = sum(table.values())

    def marginal(*criteria):
        return sum(v for key, v in table.items()
                   if all(w is None or w == z for w, z in zip(criteria, key)))

    left = {(a, x): marginal(a, x, None, None) / marginal(None, x, None, None)
            for a, x in it.product(states, repeat=2)}
    right = {(y, u): marginal(None, None, y, u) / marginal(None, None, None, u)
             for y, u in it.product(states, repeat=2)}

    def maximum(mat):
        return max(mat[a, b] / mat[a, c] for a, b, c in it.product(states, repeat=3))

    budget = maximum(left) * maximum(right)
    observed = 1
    for (a, x, y, u), v in table.items():
        ratio = v * total / (marginal(a, None, None, u) * marginal(None, x, y, None))
        assert ratio == (left[a, x] * marginal(None, None, None, u)
                         / marginal(a, None, None, u) * right[y, u]
                         * total / marginal(None, None, y, None))
        observed = max(ratio, observed)
    assert 1 < observed <= budget
    print("middle record", len(table), "exact identities, density bound ok")
    # PX114i's two exponents meet the MF bound at the same log and length powers.
    a, h, k = Q(17, 80), Q(80, 21), Q(20, 21)
    assert 3 + a * h == 4 - h / 20 == h
    assert Q(3, 4) + a * k == 1 - k / 20 == k
    memory()


if __name__ == "__main__":
    for size in (2, 3, 4):
        tile(size)
    edge_tilt()
    middle_record()
