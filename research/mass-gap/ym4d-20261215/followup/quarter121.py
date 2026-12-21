"""QT121 deterministic controls, Python 3 and NumPy. No Wilson estimates."""
from itertools import product
from math import exp, pi
import numpy as np


parent = (-1, 0, 0, 1, 1, 3)
n = len(parent)
vec = np.array([[1, 2, 3], [3, -2, 1], [-3, -2, 4],
                [-1, -3, 1], [2, 4, -4], [-2, 1, -2]], dtype=float) / 9
turn = [np.eye(3)]
for j in range(1, n):
    c, s = np.cos(0.31*j), np.sin(0.31*j)
    z = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    turn.append(np.roll(np.roll(z, j % 3, axis=0), j % 3, axis=1))


def innovation_test():
    """Enumerate independent noncommuting rotations and compare the recursion."""
    group = np.array([np.diag(g) for g in product((-1, 1), repeat=3)
                      if np.prod(g) == 1])
    rho = np.array([0, .1, .3, .55, .8, .9])
    mean = vec.copy()
    for j in reversed(range(1, n)):
        mean[parent[j]] += rho[j]*turn[j] @ mean[j]
    prediction = (1-rho**2) @ np.sum(mean**2, axis=1)
    second, first, mass = 0., np.zeros(3), 0.
    for word in product(range(4), repeat=n-1):
        p, orientations = 1., [np.eye(3)]
        for j, k in enumerate(word, start=1):
            p *= (1-rho[j])/4 + rho[j]*float(k == 3)
            orientations.append(orientations[parent[j]] @ turn[j] @ group[k])
        total = sum(g @ v for g, v in zip(orientations, vec))
        mass += p
        first += p*total
        second += p*(total @ total)
    np.testing.assert_allclose(mass, 1., atol=1e-13)
    np.testing.assert_allclose(first, mean[0], atol=1e-13)
    np.testing.assert_allclose(second, prediction, atol=1e-13)
    degree = max(parent.count(j) for j in range(n))
    assert second >= (1-max(rho)**2)*np.sum(vec**2)/(2*(1+degree))
    return second


def cluster_test(delta, scale):
    """Enumerate all marked edge sets with fixed residual rotations."""
    v = vec*scale
    q = np.sum(v**2)
    dist = np.full((n, n), n)
    np.fill_diagonal(dist, 0)
    for j in range(1, n):
        dist[j, parent[j]] = dist[parent[j], j] = 1
    for k in range(n):
        dist = np.minimum(dist, dist[:, [k]]+dist[[k], :])
    a = np.linalg.norm(v, axis=1)
    pair_bound = a @ (delta**dist-np.eye(n)) @ a
    diff, fourth, upper, characteristic = 0., 0., 0., 0.
    for marks in product((0, 1), repeat=n-1):
        p = delta**sum(marks) * (1-delta)**(n-1-sum(marks))
        root, orient = [0], [np.eye(3)]
        for j, marked in enumerate(marks, start=1):
            root.append(root[parent[j]] if marked else j)
            orient.append(orient[parent[j]] @ turn[j] if marked else np.eye(3))
        components = np.zeros_like(v)
        for j, c in enumerate(root):
            components[c] += orient[j] @ v[j]
        lengths = np.linalg.norm(components, axis=1)
        diff += p*abs(sum(lengths**2)-q)
        fourth += p*sum(lengths**4)
        upper += p*sum(a[j]**4*root.count(root[j])**3 for j in range(n))
        characteristic += p*np.prod(np.sinc(lengths/pi))
    assert diff <= pair_bound+1e-12*(1+q)
    assert fourth <= upper+1e-12*(1+q*q)
    # Cosine remainder integrated on a sphere gives 1/120, exponential 1/72.
    error = abs(characteristic-exp(-q/6))
    assert error <= upper/45+(2+2/exp(1))*pair_bound/q+1e-12
    return error


def crossing_test(b=12, h=3):
    """Check last links on a dyadic b/h grid and every elementary face."""
    assert (b//h) & (b//h-1) == 0 and b % h == 0
    roots = list(product(range(0, b, h), repeat=4))
    edges = set()
    for x in roots[1:]:
        bits = [v//h for v in x]
        power = min(v & -v for v in bits if v)
        axis = max(i for i, v in enumerate(bits) if v & power)
        start = list(x)
        start[axis] -= 1
        edges.add((tuple(start), axis))
    assert len(edges) == len(roots)-1
    assert all(x[i] % h == h-1 for x, i in edges)
    removed = {r: 0 for r in roots}
    for x in product(range(b), repeat=4):
        for i in range(4):
            for j in range(i+1, 4):
                u, v = list(x), list(x)
                u[i] += 1
                v[j] += 1
                hits = edges.intersection(((x, i), (x, j), (tuple(u), j),
                                           (tuple(v), i)))
                assert len(hits) <= 1
                if hits and (i, j) == (1, 2):
                    removed[tuple(k//h*h for k in x)] += 1
    assert sum(removed.values()) <= 2*len(edges)
    return len(edges), sum(removed.values()), max(removed.values())


if __name__ == "__main__":
    print("tree second moment", float(innovation_test()))
    print("last links, omitted faces, largest cell count", crossing_test())
    print("largest characteristic error in finite examples",
          float(max(cluster_test(d, t) for d in (.001, .02, .05)
                    for t in (.0001, .5, 2, 9, 1000))))
